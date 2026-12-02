#!/usr/bin/env python3
"""
kit_planilha.py: biblioteca para montar arquivos .xlsx no padrão da skill
hacker-do-google-planilhas, prontos para enviar ao Google Drive com conversão
para Planilha Google.

Regras que o kit garante (validadas por teste empírico de conversão):
  - fórmulas gravadas com nomes em INGLÊS e VÍRGULA entre argumentos
    (o Google converte sozinho para a exibição brasileira com ";" e "\\");
  - formatos numéricos em notação americana ("R$ "#,##0.00), exibidos em padrão
    brasileiro pela localidade da planilha;
  - paleta, tipografia e espaçamentos do sistema de design da skill
    (references/design-sistema-anatomia-e-antipadroes.md).

Uso como biblioteca (o arquivo precisa estar no caminho de importação):

    import sys; sys.path.insert(0, "<pasta da skill>/scripts")
    from kit_planilha import *
    livro = nova_planilha()
    aba = nova_aba(livro, "Lançamentos", "entrada")
    escrever_tabela(aba, 1, 1, ["Data", "Valor"], [[data, 10.5]],
                    formatos_por_coluna={"Valor": FORMATOS["moeda"]})
    caminho = salvar(livro, "saida.xlsx")
    conteudo = para_base64(caminho)   # para o conector do Google Drive

Uso pela linha de comando:

    python3 kit_planilha.py --demo saida.xlsx     gera a planilha demonstrativa
    python3 kit_planilha.py --help                mostra esta ajuda

Dependência: openpyxl (pip install openpyxl --break-system-packages).
"""

import argparse
import base64
import datetime
import os
import re
import sys

try:
    from openpyxl import Workbook
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.utils.cell import (coordinate_from_string, column_index_from_string,
                                     range_boundaries)
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:  # pragma: no cover
    print("Erro: a biblioteca openpyxl não está instalada. Rode: "
          "pip install openpyxl --break-system-packages", file=sys.stderr)
    raise

__all__ = [
    "PALETA", "FORMATOS", "ErroDeFormula",
    "nova_planilha", "nova_aba", "escrever_tabela", "marcar_entrada", "lista_suspensa",
    "formatacao_condicional_favoravel_desfavoravel", "cartao_indicador", "titulo_de_aba",
    "formula", "salvar", "para_base64", "pixels_para_largura", "pixels_para_altura",
    "garantir_linhas", "preparar_para_drive", "LIMITE_SEGURO_BYTES_ENVIO",
]

# ---------------------------------------------------------------------------
# Paleta e formatos (fonte: references/design-sistema-anatomia-e-antipadroes.md)
# ---------------------------------------------------------------------------

PALETA = {
    # Texto e neutros
    "texto_principal": "#1F2937",
    "texto_secundario": "#4B5563",
    "texto_terciario": "#6B7280",
    "fio_divisorio": "#D1D5DB",
    "fundo_pagina": "#FFFFFF",
    # Cabeçalhos e faixas
    "cabecalho": "#1F3A5F",
    "cabecalho_texto": "#FFFFFF",
    "cabecalho_alternativo": "#374151",
    "faixa_alternada": "#F8F9FA",
    "faixa_secao": "#E8EEF5",
    # Semântica de desempenho (segura para daltonismo)
    "favoravel": "#005A8C",
    "favoravel_fundo": "#E1EEF8",
    "desfavoravel": "#B34700",
    "desfavoravel_fundo": "#FDE7D4",
    "neutro": "#6B7280",
    "neutro_fundo": "#F3F4F6",
    # Entrada de dados
    "entrada_fundo": "#FFF2CC",
    "entrada_fonte": "#1155CC",
    "entrada_borda": "#767676",
    # Cores de aba por papel
    "aba_apresentacao": "#005A8C",
    "aba_entrada": "#BF9000",
    "aba_calculo": "#6B7280",
    "aba_controle": "#1F2937",
}

FORMATOS = {
    "moeda": '"R$ "#,##0.00;-"R$ "#,##0.00;"R$ 0,00"',
    "moeda_inteira": '"R$ "#,##0;-"R$ "#,##0;"–"',
    "moeda_condensada": '[>=1000000]"R$ "0.0,,"mi";[>=1000]"R$ "0.0,"mil";"R$ "0',
    "moeda_mil": '"R$ "#,##0.0,"mil";-"R$ "#,##0.0,"mil";"–"',
    "custo_unitario": '"R$ "#,##0.00',
    "contagem": '#,##0;-#,##0;"–"',
    "contagem_condensada": '[>=1000000]0.0,,"mi";[>=1000]0.0,"mil";0',
    "taxa": "0.0%",
    "taxa_fina": "0.00%",
    "variacao": "+0.0%;-0.0%;0.0%",
    "variacao_seta": '"▲ "0.0%;"▼ "0.0%;"● "0.0%',
    "pontos_percentuais": '+0.0" pontos";-0.0" pontos";"0 pontos"',
    "multiplicador": '0.00"x"',
    "data": "dd/mm/yyyy",
    "data_curta": "dd/mm",
    "mes_ano": "mmm/yy",
    "duracao": "[h]:mm",
}

PAPEIS = {
    "entrada": "aba_entrada",
    "calculo": "aba_calculo",
    "apresentacao": "aba_apresentacao",
    "controle": "aba_controle",
}

FONTE_PADRAO = "Arial"
TAMANHO_PADRAO = 10


def _hex(cor):
    """Converte '#1F2937' no formato que o openpyxl espera ('FF1F2937')."""
    cor = cor.lstrip("#").upper()
    if len(cor) == 6:
        cor = "FF" + cor
    return cor


def pixels_para_largura(pixels):
    """Largura de coluna em pixels do Google Planilhas para a unidade do .xlsx (caracteres)."""
    return max(1.0, round((pixels - 5) / 7.0, 2))


def pixels_para_altura(pixels):
    """Altura de linha em pixels para pontos (unidade do .xlsx)."""
    return round(pixels * 0.75, 2)


def _fonte(cor=None, negrito=False, tamanho=TAMANHO_PADRAO, italico=False):
    return Font(name=FONTE_PADRAO, size=tamanho, bold=negrito, italic=italico,
                color=_hex(cor or PALETA["texto_principal"]))


def _preenchimento(cor):
    return PatternFill(fill_type="solid", start_color=_hex(cor), end_color=_hex(cor))


def _preenchimento_condicional(cor):
    # Em formatação condicional o Excel e o Google leem a cor de fundo (bgColor).
    return PatternFill(fill_type="solid", start_color=_hex(cor), end_color=_hex(cor),
                       bgColor=_hex(cor))


def _celula(referencia):
    """'B3' -> (linha, coluna)."""
    letras, linha = coordinate_from_string(referencia)
    return linha, column_index_from_string(letras)


# ---------------------------------------------------------------------------
# Validação de fórmulas
# ---------------------------------------------------------------------------

class ErroDeFormula(ValueError):
    """Fórmula fora do padrão do .xlsx (inglês com vírgula)."""


_NOMES_PORTUGUESES_RESERVA = {
    "SOMA", "SOMASE", "SOMASES", "SE", "SEERRO", "SENÃODISP", "PROCV", "PROCH", "PROC",
    "CONT.SE", "CONT.SES", "CONT.VALORES", "CONT.NÚM", "CONTAR.VAZIO", "MÉDIA", "MÉDIASE",
    "MÉDIASES", "MÁXIMO", "MÍNIMO", "ARRED", "ARREDONDAR.PARA.CIMA", "ARREDONDAR.PARA.BAIXO",
    "ÍNDICE", "CORRESP", "INDIRETO", "DESLOC", "ESCOLHER", "LIN", "LINS", "COL", "COLS",
    "HOJE", "AGORA", "DATA", "DIA", "MÊS", "ANO", "TEXTO", "VALOR", "ESQUERDA", "DIREITA",
    "EXT.TEXTO", "NÚM.CARACT", "ARRUMAR", "MAIÚSCULA", "MINÚSCULA", "SUBSTITUIR",
    "PROCURAR", "LOCALIZAR", "CONCATENAR", "E", "OU", "NÃO", "VERDADEIRO", "FALSO",
    "SOMARPRODUTO", "TRANSPOR", "ALEATÓRIO", "ALEATÓRIOENTRE", "MED", "MAIOR", "MENOR",
    "ÉCÉL.VAZIA", "ÉNÚM", "ÉTEXTO", "ÉERROS", "É.NÃO.DISP", "FIMMÊS", "DATAM", "MAPEAR",
}


def _nomes_portugueses():
    """Nomes de função em português que não existem em inglês (vêm da tabela de
    referência quando disponível; senão, de uma lista de reserva)."""
    nomes = set(_NOMES_PORTUGUESES_RESERVA)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from traduzir_formula import carregar_tabela  # noqa: WPS433
        ingles_para_portugues, _ = carregar_tabela()
        ingleses = set(ingles_para_portugues)
        nomes |= {pt for en, pt in ingles_para_portugues.items() if pt != en}
        nomes -= ingleses
    except Exception:  # tabela ausente: usa a reserva
        pass
    return nomes


_CACHE_NOMES = []


def _argumentos_de_chamada(texto, inicio):
    """Recebe o índice logo após "(" e devolve (lista de argumentos no nível 0, índice final)."""
    args, atual, prof, i, aspas = [], [], 0, inicio, False
    while i < len(texto):
        c = texto[i]
        if aspas:
            atual.append(c)
            if c == '"':
                aspas = False
        elif c == '"':
            aspas = True
            atual.append(c)
        elif c in "({":
            prof += 1
            atual.append(c)
        elif c in ")}":
            if prof == 0:
                args.append("".join(atual).strip())
                return args, i
            prof -= 1
            atual.append(c)
        elif c == "," and prof == 0:
            args.append("".join(atual).strip())
            atual = []
        else:
            atual.append(c)
        i += 1
    args.append("".join(atual).strip())
    return args, i


_PARECE_CELULA = re.compile(r"^(?:[A-Za-z]{1,3}[1-9][0-9]{0,6}|[Rr][0-9]+[Cc][0-9]+)$")


def _nomes_que_parecem_celula(texto):
    """Nomes de LET e parâmetros de LAMBDA que parecem referência de célula (a1, ab12, R1C1)."""
    ruins = []
    for m in re.finditer(r"\b(LET|LAMBDA)\s*\(", texto, flags=re.IGNORECASE):
        args, _ = _argumentos_de_chamada(texto, m.end())
        if m.group(1).upper() == "LET":
            nomes = args[0:-1:2]
        else:
            nomes = args[:-1]
        ruins += [n for n in nomes if _PARECE_CELULA.match(n)]
    return ruins


def formula(texto):
    """Valida uma fórmula para gravação no .xlsx e devolve o próprio texto.

    Levanta ErroDeFormula se:
      - não começar com "=";
      - usar nome de função em português (SOMA, SE, PROCV, SEERRO, CONT.SE...);
      - tiver ponto e vírgula ou barra invertida fora de aspas e fora de matriz
        literal (no .xlsx o separador é vírgula e a matriz usa {1,2;3,4});
      - usar intervalo aberto no estilo do Google ("A2:A"), que vira #NAME? ou
        valor errado silencioso depois da conversão.
    """
    if not isinstance(texto, str) or not texto.startswith("="):
        raise ErroDeFormula("A fórmula precisa começar com '=': " + repr(texto))
    if not _CACHE_NOMES:
        _CACHE_NOMES.append(_nomes_portugueses())
    nomes_pt = _CACHE_NOMES[0]
    problemas = []
    dentro_aspas = False
    dentro_aba = False
    profundidade_matriz = 0
    i = 0
    while i < len(texto):
        c = texto[i]
        if dentro_aspas:
            if c == '"':
                if i + 1 < len(texto) and texto[i + 1] == '"':
                    i += 2
                    continue
                dentro_aspas = False
        elif dentro_aba:
            if c == "'":
                dentro_aba = False
        elif c == '"':
            dentro_aspas = True
        elif c == "'":
            dentro_aba = True
        elif c == "{":
            profundidade_matriz += 1
        elif c == "}":
            profundidade_matriz = max(0, profundidade_matriz - 1)
        elif c == ";" and profundidade_matriz == 0:
            problemas.append("ponto e vírgula fora de aspas na posição %d (use vírgula)" % i)
        elif c == "\\":
            problemas.append("barra invertida fora de aspas na posição %d (no .xlsx a matriz "
                             "literal usa vírgula entre colunas: {1,2;3,4})" % i)
        i += 1
    if dentro_aspas:
        problemas.append("aspas duplas sem fechamento")
    # Nomes de função: identificador seguido de "(" fora de aspas.
    sem_textos = re.sub(r'"(?:[^"]|"")*"', '""', texto)
    sem_textos = re.sub(r"'(?:[^']|'')*'", "''", sem_textos)
    for nome in re.findall(r"([A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ0-9_.]*)\s*\(", sem_textos):
        if nome.upper() in nomes_pt:
            problemas.append("nome de função em português: %s (no .xlsx use o nome em "
                             "inglês; rode traduzir_formula.py --de portugues --para ingles)"
                             % nome)
    # Intervalo aberto no estilo do Google ("A2:A", "$B$5:$C") não existe no .xlsx:
    # teste empírico de 06/10/2026 mostrou #NAME? (ou valor errado silencioso, como
    # COUNTA(A2:A) = 1). Use intervalo fechado ("A2:A40000"), coluna inteira ("A:A")
    # ou intervalo nomeado.
    for aberto in re.findall(r"(?<![A-Za-z0-9_.])(\$?[A-Z]{1,3}\$?\d+:\$?[A-Z]{1,3})(?![A-Za-z0-9_($])",
                             sem_textos):
        problemas.append("intervalo aberto %s não funciona no .xlsx (use %s40000, a coluna "
                         "inteira ou um intervalo nomeado)" % (aberto, aberto))
    for nome in _nomes_que_parecem_celula(sem_textos):
        problemas.append("nome %s em LET ou LAMBDA parece referência de célula e quebra a "
                         "fórmula (use um nome como anoFim, valorTotal)" % nome)
    if problemas:
        raise ErroDeFormula("Fórmula fora do padrão do .xlsx: " + texto + "\n  - " +
                            "\n  - ".join(problemas))
    return texto


# ---------------------------------------------------------------------------
# Livro e abas
# ---------------------------------------------------------------------------

def nova_planilha():
    """Cria um livro vazio com fonte padrão Arial 10 e cor de texto principal."""
    livro = Workbook()
    livro.remove(livro.active)
    try:
        estilo_normal = livro._named_styles["Normal"]
        estilo_normal.font = Font(name=FONTE_PADRAO, size=TAMANHO_PADRAO,
                                  color=_hex(PALETA["texto_principal"]))
    except Exception:
        pass
    return livro


def nova_aba(livro, nome, papel):
    """Cria uma aba com a cor do papel ("entrada", "calculo", "apresentacao",
    "controle"). Abas de apresentação ficam sem linhas de grade."""
    if papel not in PAPEIS:
        raise ValueError("Papel desconhecido: %r. Use um destes: %s" %
                         (papel, ", ".join(PAPEIS)))
    if len(nome) > 100:
        raise ValueError("O nome da aba passa de 100 caracteres.")
    aba = livro.create_sheet(title=nome)
    aba.sheet_properties.tabColor = _hex(PALETA[PAPEIS[papel]])
    if papel == "apresentacao":
        aba.sheet_view.showGridLines = False
    aba.sheet_format.defaultRowHeight = pixels_para_altura(21)
    return aba


def titulo_de_aba(aba, titulo, pergunta_que_responde):
    """Linha 1: título da aba (16, negrito). Linha 2: a pergunta que a aba responde."""
    celula_titulo = aba.cell(row=1, column=1, value=titulo)
    celula_titulo.font = _fonte(negrito=True, tamanho=16)
    celula_titulo.alignment = Alignment(horizontal="left", vertical="center")
    aba.row_dimensions[1].height = pixels_para_altura(32)
    celula_pergunta = aba.cell(row=2, column=1, value=pergunta_que_responde)
    celula_pergunta.font = _fonte(cor=PALETA["texto_secundario"], tamanho=10)
    celula_pergunta.alignment = Alignment(horizontal="left", vertical="center")
    aba.row_dimensions[2].height = pixels_para_altura(22)
    return aba


def _eh_numerico(valor, formato):
    if isinstance(valor, bool):
        return False
    if isinstance(valor, (int, float, datetime.date, datetime.datetime)):
        return True
    if isinstance(valor, str) and valor.startswith("="):
        return bool(formato)  # fórmula com formato numérico declarado
    return False


def escrever_tabela(aba, linha, coluna, cabecalhos, linhas, formatos_por_coluna=None,
                    larguras=None, zebra="condicional", congelar=True, linhas_vazias_extras=0):
    """Escreve uma tabela com cabeçalho no padrão da skill.

    aba                 aba do openpyxl
    linha, coluna       canto superior esquerdo (números, começando em 1)
    cabecalhos          lista de textos
    linhas              lista de listas (valores ou fórmulas em inglês com vírgula)
    formatos_por_coluna dicionário {nome_do_cabecalho ou índice começando em 0: código de formato}
    larguras            dicionário {nome_do_cabecalho ou índice: largura em pixels}
    zebra               "condicional" (regra =MOD(ROW(),2)=0), "preenchimento" ou None
    congelar            congela as linhas até o cabeçalho
    linhas_vazias_extras  linhas a mais que recebem formato (área de digitação futura)

    Devolve o intervalo de dados (sem cabeçalho) no formato "A2:D20".
    """
    formatos_por_coluna = formatos_por_coluna or {}
    larguras = larguras or {}

    def _por_coluna(dicionario, indice):
        nome = cabecalhos[indice]
        if nome in dicionario:
            return dicionario[nome]
        return dicionario.get(indice)

    # Cabeçalho
    for indice, texto in enumerate(cabecalhos):
        celula = aba.cell(row=linha, column=coluna + indice, value=texto)
        celula.font = _fonte(cor=PALETA["cabecalho_texto"], negrito=True)
        celula.fill = _preenchimento(PALETA["cabecalho"])
        formato = _por_coluna(formatos_por_coluna, indice)
        numerica = bool(formato) and formato not in ("@",)
        celula.alignment = Alignment(horizontal="right" if numerica else "left",
                                     vertical="center", wrap_text=True)
    aba.row_dimensions[linha].height = pixels_para_altura(30)

    # Dados
    total_linhas = len(linhas) + linhas_vazias_extras
    for deslocamento, registro in enumerate(linhas, start=1):
        for indice, valor in enumerate(registro):
            if isinstance(valor, str) and valor.startswith("="):
                formula(valor)
            celula = aba.cell(row=linha + deslocamento, column=coluna + indice, value=valor)
            formato = _por_coluna(formatos_por_coluna, indice) if indice < len(cabecalhos) else None
            if formato:
                celula.number_format = formato
            celula.font = _fonte()
            numerica = _eh_numerico(valor, formato)
            celula.alignment = Alignment(horizontal="right" if numerica else "left",
                                         vertical="center")
    for deslocamento in range(len(linhas) + 1, total_linhas + 1):
        for indice in range(len(cabecalhos)):
            celula = aba.cell(row=linha + deslocamento, column=coluna + indice)
            formato = _por_coluna(formatos_por_coluna, indice)
            if formato:
                celula.number_format = formato
                celula.alignment = Alignment(horizontal="right", vertical="center")

    # Larguras
    for indice in range(len(cabecalhos)):
        largura = _por_coluna(larguras, indice)
        if largura:
            aba.column_dimensions[get_column_letter(coluna + indice)].width = \
                pixels_para_largura(largura)

    primeira = get_column_letter(coluna)
    ultima = get_column_letter(coluna + len(cabecalhos) - 1)
    intervalo_dados = "%s%d:%s%d" % (primeira, linha + 1, ultima, linha + max(total_linhas, 1))

    # Zebra
    if zebra == "condicional" and total_linhas > 0:
        aba.conditional_formatting.add(
            intervalo_dados,
            FormulaRule(formula=["MOD(ROW(),2)=0"],
                        fill=_preenchimento_condicional(PALETA["faixa_alternada"])))
    elif zebra == "preenchimento":
        for deslocamento in range(1, total_linhas + 1):
            if (linha + deslocamento) % 2 == 0:
                for indice in range(len(cabecalhos)):
                    aba.cell(row=linha + deslocamento, column=coluna + indice).fill = \
                        _preenchimento(PALETA["faixa_alternada"])

    if congelar:
        aba.freeze_panes = aba.cell(row=linha + 1, column=1)
    return intervalo_dados


def marcar_entrada(aba, intervalo):
    """Aplica o estilo de célula de entrada: fundo #FFF2CC, fonte #1155CC, borda #767676."""
    lado = Side(style="thin", color=_hex(PALETA["entrada_borda"]))
    borda = Border(left=lado, right=lado, top=lado, bottom=lado)
    for linha_celulas in aba[intervalo] if ":" in intervalo else [[aba[intervalo]]]:
        for celula in linha_celulas:
            celula.fill = _preenchimento(PALETA["entrada_fundo"])
            celula.font = Font(name=FONTE_PADRAO, size=TAMANHO_PADRAO,
                               color=_hex(PALETA["entrada_fonte"]),
                               bold=celula.font.bold if celula.font else False)
            celula.border = borda
    return intervalo


def lista_suspensa(aba, intervalo, itens_ou_intervalo_de_origem, rejeitar_invalido=True,
                   ajuda="Escolha um item da lista."):
    """Cria lista suspensa.

    itens_ou_intervalo_de_origem: lista de textos (sem vírgulas, até 255 caracteres no total)
    ou um intervalo de origem como "'Premissas'!$A$2:$A$20" (com ou sem "=").
    rejeitar_invalido: True bloqueia valores fora da lista; False só mostra aviso.
    ajuda: texto mostrado quando a célula é selecionada.
    """
    if isinstance(itens_ou_intervalo_de_origem, (list, tuple)):
        for item in itens_ou_intervalo_de_origem:
            if "," in str(item) or '"' in str(item):
                raise ValueError("Item de lista não pode conter vírgula nem aspas: %r. "
                                 "Use um intervalo de origem." % item)
        origem = '"' + ",".join(str(i) for i in itens_ou_intervalo_de_origem) + '"'
        if len(origem) > 257:
            raise ValueError("Lista longa demais para validação direta (mais de 255 "
                             "caracteres). Use um intervalo de origem.")
    else:
        origem = str(itens_ou_intervalo_de_origem)
        if origem.startswith("="):
            origem = origem[1:]
    validacao = DataValidation(type="list", formula1=origem, allow_blank=True,
                               showDropDown=False)
    validacao.showErrorMessage = True
    validacao.errorStyle = "stop" if rejeitar_invalido else "warning"
    validacao.errorTitle = "Valor fora da lista"
    validacao.error = "Escolha um dos itens da lista suspensa."
    validacao.showInputMessage = bool(ajuda)
    if ajuda:
        validacao.promptTitle = "Como preencher"
        validacao.prompt = ajuda[:255]
    aba.add_data_validation(validacao)
    validacao.add(intervalo)
    return validacao


def formatacao_condicional_favoravel_desfavoravel(aba, intervalo, formula_favoravel,
                                                  formula_desfavoravel):
    """Duas regras de formatação condicional com as cores da paleta.

    As fórmulas são relativas à primeira célula do intervalo, em inglês com vírgula,
    por exemplo: "=B3>=0" e "=B3<0". Lembre: formatação condicional não pode
    referenciar outra aba diretamente (use INDIRECT).
    """
    for texto in (formula_favoravel, formula_desfavoravel):
        formula(texto if texto.startswith("=") else "=" + texto)
    aba.conditional_formatting.add(intervalo, FormulaRule(
        formula=[formula_favoravel.lstrip("=")],
        font=Font(color=_hex(PALETA["favoravel"])),
        fill=_preenchimento_condicional(PALETA["favoravel_fundo"])))
    aba.conditional_formatting.add(intervalo, FormulaRule(
        formula=[formula_desfavoravel.lstrip("=")],
        font=Font(color=_hex(PALETA["desfavoravel"])),
        fill=_preenchimento_condicional(PALETA["desfavoravel_fundo"])))
    return intervalo


def cartao_indicador(aba, celula_superior_esquerda, rotulo, formula_valor, formato,
                     formula_comparacao=None, largura_pixels=200):
    """Cartão de indicador em três linhas da mesma coluna:
    rótulo (cinza, 10) / valor (24, negrito) / comparação (variação com seta, colorida).

    formula_comparacao deve devolver uma variação decimal (0,12 = +12%); positiva fica
    azul (favorável) e negativa fica laranja (desfavorável). Para indicadores em que
    "menor é melhor" (custo), passe a comparação com o sinal invertido.
    """
    linha, coluna = _celula(celula_superior_esquerda)
    celula_rotulo = aba.cell(row=linha, column=coluna, value=rotulo)
    celula_rotulo.font = _fonte(cor=PALETA["texto_secundario"], tamanho=10)
    celula_rotulo.alignment = Alignment(horizontal="left", vertical="bottom")

    celula_valor = aba.cell(row=linha + 1, column=coluna, value=formula(formula_valor)
                            if isinstance(formula_valor, str) and formula_valor.startswith("=")
                            else formula_valor)
    celula_valor.font = _fonte(negrito=True, tamanho=24)
    celula_valor.number_format = formato
    celula_valor.alignment = Alignment(horizontal="left", vertical="center")
    aba.row_dimensions[linha + 1].height = pixels_para_altura(46)

    if formula_comparacao:
        celula_comparacao = aba.cell(row=linha + 2, column=coluna,
                                     value=formula(formula_comparacao))
        celula_comparacao.number_format = FORMATOS["variacao_seta"]
        celula_comparacao.font = _fonte(cor=PALETA["neutro"], tamanho=10)
        celula_comparacao.alignment = Alignment(horizontal="left", vertical="top")
        referencia = celula_comparacao.coordinate
        aba.conditional_formatting.add(referencia, FormulaRule(
            formula=["AND(ISNUMBER(%s),%s>0)" % (referencia, referencia)],
            font=Font(color=_hex(PALETA["favoravel"]))))
        aba.conditional_formatting.add(referencia, FormulaRule(
            formula=["AND(ISNUMBER(%s),%s<0)" % (referencia, referencia)],
            font=Font(color=_hex(PALETA["desfavoravel"]))))
    if largura_pixels:
        aba.column_dimensions[get_column_letter(coluna)].width = \
            pixels_para_largura(largura_pixels)
    return celula_valor.coordinate


def salvar(livro, caminho):
    """Salva o livro e devolve o caminho absoluto."""
    caminho = os.path.abspath(caminho)
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    livro.save(caminho)
    return caminho


def para_base64(caminho):
    """Devolve o conteúdo do arquivo em base64 (texto), para o conector do Google Drive."""
    with open(caminho, "rb") as arquivo:
        return base64.b64encode(arquivo.read()).decode("ascii")



def garantir_linhas(aba, total_de_linhas, coluna=1):
    """Garante que a aba convertida no Google tenha pelo menos `total_de_linhas` linhas.

    Teste empírico (06/10/2026): na conversão do .xlsx, o Google cria a grade com o
    maior entre 1.000 linhas e a última linha usada; intervalos nomeados que passam da
    grade são CORTADOS (um nome definido até a linha 40.000 virou 999 linhas). Grave uma
    célula vazia formatada na última linha que qualquer intervalo nomeado ou fórmula usa.
    """
    celula = aba.cell(row=total_de_linhas, column=coluna)
    celula.number_format = celula.number_format or "General"
    celula.font = _fonte()
    return celula.coordinate


LIMITE_SEGURO_BYTES_ENVIO = 9000


def preparar_para_drive(caminho, caminho_saida=None):
    """Enxuga o .xlsx para envio pelo conector do Google Drive e devolve
    (caminho_enxuto, tamanho_em_bytes, base64, cabe_no_envio_direto).

    Remove tema e propriedades do documento (o Google não precisa deles) e recomprime.
    O conector exige o conteúdo em base64 dentro da chamada: transcrever textos longos
    é sujeito a erro. Teste de 06/10/2026: 8 mil caracteres enviados sem erro; 19 mil
    caracteres falharam duas vezes por erro de transcrição e uma por bloqueio. Acima de
    LIMITE_SEGURO_BYTES_ENVIO, entregue o arquivo ao usuário para importar
    (Arquivo > Importar no Google Planilhas) ou use o script construtor.
    """
    import io
    import zipfile
    origem = zipfile.ZipFile(caminho)
    memoria = io.BytesIO()
    destino = zipfile.ZipFile(memoria, "w", zipfile.ZIP_DEFLATED, compresslevel=9)
    for nome in origem.namelist():
        if "theme" in nome or "docProps" in nome:
            continue
        dados = origem.read(nome)
        if nome == "[Content_Types].xml":
            dados = re.sub(rb"<Override[^>]*(theme|docProps)[^>]*/>", b"", dados)
        elif nome == "xl/_rels/workbook.xml.rels":
            dados = re.sub(rb"<Relationship[^>]*theme[^>]*/>", b"", dados)
        elif nome == "_rels/.rels":
            dados = re.sub(rb"<Relationship[^>]*docProps[^>]*/>", b"", dados)
        destino.writestr(nome, dados)
    destino.close()
    conteudo = memoria.getvalue()
    caminho_saida = caminho_saida or caminho.replace(".xlsx", "_enxuto.xlsx")
    with open(caminho_saida, "wb") as arquivo:
        arquivo.write(conteudo)
    texto = base64.b64encode(conteudo).decode("ascii")
    return caminho_saida, len(conteudo), texto, len(conteudo) <= LIMITE_SEGURO_BYTES_ENVIO

# ---------------------------------------------------------------------------
# Demonstração
# ---------------------------------------------------------------------------

def gerar_demo(caminho):
    """Gera uma planilha demonstrativa pequena com Início, Lançamentos, Premissas e Painel."""
    livro = nova_planilha()

    # Início (controle)
    inicio = nova_aba(livro, "Início", "controle")
    inicio.sheet_view.showGridLines = False
    titulo_de_aba(inicio, "Controle de receitas: demonstração",
                  "Para que serve: registrar receitas por categoria e ver o total do mês.")
    itens = [
        ("Lançamentos", "Você preenche: uma linha por receita (células amarelas)."),
        ("Premissas", "Você preenche: meta do mês e lista de categorias."),
        ("Painel", "Leitura: indicadores do mês e receita por categoria."),
    ]
    inicio.cell(row=4, column=1, value="Abas").font = _fonte(negrito=True)
    for deslocamento, (nome, descricao) in enumerate(itens, start=5):
        celula = inicio.cell(row=deslocamento, column=1, value=nome)
        celula.hyperlink = "#'%s'!A1" % nome
        celula.font = Font(name=FONTE_PADRAO, size=10, underline="single",
                           color=_hex(PALETA["entrada_fonte"]))
        inicio.cell(row=deslocamento, column=2, value=descricao).font = _fonte()
    inicio.cell(row=9, column=1, value="Legenda").font = _fonte(negrito=True)
    legenda = inicio.cell(row=10, column=1, value="Amarelo com borda")
    marcar_entrada(inicio, "A10")
    inicio.cell(row=10, column=2, value="você preenche").font = _fonte()
    inicio.cell(row=11, column=1, value="▲ azul").font = _fonte(cor=PALETA["favoravel"])
    inicio.cell(row=11, column=2, value="favorável").font = _fonte()
    inicio.cell(row=12, column=1, value="▼ laranja").font = _fonte(cor=PALETA["desfavoravel"])
    inicio.cell(row=12, column=2, value="desfavorável").font = _fonte()
    inicio.cell(row=14, column=1, value="Dados até").font = _fonte(cor=PALETA["texto_secundario"])
    dados_ate = inicio.cell(row=14, column=2,
                            value=formula("=IF(COUNT('Lançamentos'!A2:A5000)=0,\"sem dados\","
                                          "MAX('Lançamentos'!A2:A5000))"))
    dados_ate.number_format = FORMATOS["data"]
    dados_ate.alignment = Alignment(horizontal="left")
    inicio.column_dimensions["A"].width = pixels_para_largura(200)
    inicio.column_dimensions["B"].width = pixels_para_largura(420)
    del legenda

    # Premissas (entrada)
    premissas = nova_aba(livro, "Premissas", "entrada")
    escrever_tabela(premissas, 1, 1, ["Categoria"],
                    [["Curso"], ["Mentoria"], ["Consultoria"], ["Evento"], ["Outros"]],
                    larguras={0: 200}, zebra=None)
    marcar_entrada(premissas, "A2:A6")
    premissas.cell(row=1, column=3, value="Premissa").font = _fonte(cor=PALETA["cabecalho_texto"],
                                                                     negrito=True)
    premissas.cell(row=1, column=3).fill = _preenchimento(PALETA["cabecalho"])
    premissas.cell(row=1, column=4, value="Valor").font = _fonte(cor=PALETA["cabecalho_texto"],
                                                                  negrito=True)
    premissas.cell(row=1, column=4).fill = _preenchimento(PALETA["cabecalho"])
    premissas.cell(row=1, column=4).alignment = Alignment(horizontal="right")
    premissas.cell(row=2, column=3, value="Meta de receita do mês").font = _fonte()
    meta = premissas.cell(row=2, column=4, value=20000)
    meta.number_format = FORMATOS["moeda"]
    marcar_entrada(premissas, "D2")
    premissas.column_dimensions["C"].width = pixels_para_largura(200)
    premissas.column_dimensions["D"].width = pixels_para_largura(110)

    # Lançamentos (entrada)
    lancamentos = nova_aba(livro, "Lançamentos", "entrada")
    hoje = datetime.date(2026, 10, 1)
    exemplos = [
        [hoje, "Curso", "Turma de outubro", 4970.00],
        [hoje + datetime.timedelta(days=1), "Mentoria", "Mentoria individual", 8000.00],
        [hoje + datetime.timedelta(days=2), "Curso", "Turma de outubro", 2485.50],
        [hoje + datetime.timedelta(days=3), "Evento", "Ingressos do encontro", 1940.00],
        [hoje + datetime.timedelta(days=4), "Consultoria", "Diagnóstico de funil", 1500.00],
    ]
    escrever_tabela(lancamentos, 1, 1, ["Data", "Categoria", "Descrição", "Valor"], exemplos,
                    formatos_por_coluna={"Data": FORMATOS["data"], "Valor": FORMATOS["moeda"]},
                    larguras={"Data": 100, "Categoria": 140, "Descrição": 260, "Valor": 110},
                    linhas_vazias_extras=45)
    marcar_entrada(lancamentos, "A2:D51")
    lista_suspensa(lancamentos, "B2:B51", "'Premissas'!$A$2:$A$6", rejeitar_invalido=True,
                   ajuda="Escolha a categoria. Para incluir uma nova, edite a aba Premissas.")
    validacao_valor = DataValidation(type="decimal", operator="greaterThanOrEqual",
                                     formula1="0", allow_blank=True)
    validacao_valor.showErrorMessage = True
    validacao_valor.error = "Digite um valor numérico maior ou igual a zero."
    lancamentos.add_data_validation(validacao_valor)
    validacao_valor.add("D2:D51")

    # Painel (apresentação)
    painel = nova_aba(livro, "Painel", "apresentacao")
    titulo_de_aba(painel, "Painel de receitas",
                  "Estamos perto da meta do mês e de onde vem a receita?")
    painel.column_dimensions["A"].width = pixels_para_largura(20)
    painel.column_dimensions["C"].width = pixels_para_largura(20)
    painel.column_dimensions["E"].width = pixels_para_largura(20)
    cartao_indicador(painel, "B4", "Receita do mês", "=SUM('Lançamentos'!D2:D5000)",
                     FORMATOS["moeda_condensada"],
                     "=IF(Premissas!D2=0,\"\",SUM('Lançamentos'!D2:D5000)/Premissas!D2-1)")
    cartao_indicador(painel, "D4", "Lançamentos", "=COUNT('Lançamentos'!D2:D5000)",
                     FORMATOS["contagem"])
    cartao_indicador(painel, "F4", "Ticket médio",
                     "=IF(COUNT('Lançamentos'!D2:D5000)=0,\"\","
                     "SUM('Lançamentos'!D2:D5000)/COUNT('Lançamentos'!D2:D5000))",
                     FORMATOS["custo_unitario"])
    painel.cell(row=7, column=2, value="Comparação da receita: contra a meta da aba Premissas."
                ).font = _fonte(cor=PALETA["texto_terciario"], tamanho=9)
    secao = painel.cell(row=9, column=2, value="Receita por categoria")
    secao.font = _fonte(negrito=True, tamanho=11)
    for coluna in range(2, 5):
        painel.cell(row=9, column=coluna).fill = _preenchimento(PALETA["faixa_secao"])
    consulta = ("=QUERY('Lançamentos'!A1:D5000,\"select B, sum(D) where B is not null "
                "group by B order by sum(D) desc label B 'Categoria', sum(D) 'Receita'\",1)")
    painel.cell(row=10, column=2, value=formula(consulta))
    for linha in range(11, 18):
        painel.cell(row=linha, column=3).number_format = FORMATOS["moeda"]
    painel.cell(row=10, column=2).font = _fonte(negrito=True)

    livro.active = 0
    return salvar(livro, caminho)


def main(argv=None):
    analisador = argparse.ArgumentParser(
        description="Kit para montar .xlsx no padrão da skill hacker-do-google-planilhas "
                    "(fórmulas em inglês com vírgula, paleta e formatos validados).",
        epilog="Exemplo: python3 kit_planilha.py --demo saida.xlsx",
    )
    analisador.add_argument("--demo", metavar="SAIDA.xlsx",
                            help="Gera a planilha demonstrativa no caminho informado.")
    analisador.add_argument("--validar-formula", metavar="FORMULA",
                            help="Valida uma fórmula para gravação no .xlsx.")
    argumentos = analisador.parse_args(argv)
    if argumentos.validar_formula:
        try:
            formula(argumentos.validar_formula)
            print("Fórmula válida para gravação no .xlsx.")
            return 0
        except ErroDeFormula as erro:
            print(str(erro))
            return 1
    if argumentos.demo:
        caminho = gerar_demo(argumentos.demo)
        tamanho = os.path.getsize(caminho)
        print("Planilha demonstrativa gerada: " + caminho)
        print("Tamanho: %d bytes (%.1f kilobytes)" % (tamanho, tamanho / 1024.0))
        return 0
    analisador.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
