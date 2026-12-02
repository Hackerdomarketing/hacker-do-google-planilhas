#!/usr/bin/env python3
"""
auditar_planilha.py: audita um arquivo .xlsx (normalmente exportado de uma
Planilha Google pelo conector do Google Drive) e gera um relatório em Markdown
com os problemas por aba, ordenados por gravidade (Crítico, Alto, Médio, Baixo),
cada um com células, evidência e correção sugerida. Somente leitura: o arquivo
de entrada nunca é alterado.

Uso:
  python3 auditar_planilha.py arquivo.xlsx
  python3 auditar_planilha.py arquivo.xlsx --saida relatorio.md
  python3 auditar_planilha.py arquivo.xlsx --json            (saída em JSON)
  python3 auditar_planilha.py arquivo.xlsx --exemplos 10     (limite de exemplos)

O que é verificado:
  a) erros calculados (#REF!, #DIV/0!, #N/A, #NAME?, #VALUE!, #ERROR!, #NUM!);
  b) fórmula inconsistente na coluna (forma relativa diferente da maioria);
     b2) referência fora do padrão das colunas irmãs na mesma linha;
     b3) linha de total com fórmula diferente da usada nas linhas de dados;
  c) valor digitado por cima de fórmula (e total digitado ou fotografado);
     c4) coluna calculada com fórmula só em parte das linhas;
  d) constantes numéricas dentro de fórmulas (premissa escondida);
  e) IFERROR que devolve 0 ou "" sobre divisão ou busca (esconde erro);
  f) VLOOKUP sem o quarto argumento ou com índice de coluna alto;
  g) células mescladas dentro de área com dados;
  h) números gravados como texto (moeda, porcentagem, decimal brasileiro);
  i) funções voláteis (NOW, TODAY, RAND, RANDBETWEEN, INDIRECT, OFFSET);
  j) soma com intervalo fechado que não cobre todas as linhas de dados,
     e intervalos desalinhados na mesma linha de total;
  k) tabela larga demais (mais de 30 colunas) e padrão "uma aba por mês";
  l) linhas totalmente vazias no meio da região de dados;
  m) média de razões (AVERAGE ou MEDIAN sobre a própria coluna de taxa);
  n) fórmula avulsa (total, painel, simulador) que aponta para célula vazia;
  k2) aba com mês e ano no nome, mas datas de outro ano.

Fórmulas exportadas pelo Google no formato
IFERROR(__xludf.DUMMYFUNCTION("FORMULA"),valor) são desembrulhadas; células
"COMPUTED_VALUE" (partes espalhadas de matriz) são ignoradas.

Privacidade: o relatório nunca mostra e-mail, telefone, CPF ou CNPJ (são
mascarados) nem mais de 40 caracteres de conteúdo de célula de texto.

Dependência: openpyxl (pip install openpyxl --break-system-packages).
"""

import argparse
import collections
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import openpyxl
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.formula import ArrayFormula
except ImportError:  # pragma: no cover
    print("Erro: a biblioteca openpyxl não está instalada. Rode: "
          "pip install openpyxl --break-system-packages", file=sys.stderr)
    sys.exit(2)

from traduzir_formula import tokenizar  # noqa: E402

GRAVIDADES = ("Crítico", "Alto", "Médio", "Baixo")
PESO = {"Crítico": 12, "Alto": 6, "Médio": 2, "Baixo": 1}
TETO_POR_VERIFICACAO = {"Crítico": 36, "Alto": 18, "Médio": 8, "Baixo": 3}

ERROS = ("#REF!", "#DIV/0!", "#N/A", "#NAME?", "#VALUE!", "#ERROR!", "#NUM!", "#NULL!",
         "#SPILL!", "#CALC!")
VOLATEIS = ("NOW", "TODAY", "RAND", "RANDBETWEEN", "RANDARRAY", "INDIRECT", "OFFSET")
BUSCAS = ("VLOOKUP", "HLOOKUP", "XLOOKUP", "MATCH", "XMATCH", "INDEX", "LOOKUP", "QUERY",
          "FILTER", "IMPORTRANGE")
AGREGACOES = ("SUM", "AVERAGE", "MEDIAN", "COUNT", "COUNTA", "MAX", "MIN", "AVERAGEIF",
              "SUMIF", "COUNTIF", "AVERAGEA", "SUBTOTAL", "PRODUCT")
MEDIAS = ("AVERAGE", "AVERAGEIF", "AVERAGEIFS", "MEDIAN", "AVERAGEA")

# Argumentos (posição começando em 1) que costumam ser índices ou parâmetros técnicos.
ARGUMENTOS_DE_INDICE = {
    "VLOOKUP": {3, 4}, "HLOOKUP": {3, 4}, "INDEX": {2, 3}, "MATCH": {3}, "XMATCH": {3, 4},
    "XLOOKUP": {5, 6}, "ROUND": {2}, "ROUNDUP": {2}, "ROUNDDOWN": {2}, "TRUNC": {2},
    "MROUND": {2}, "FLOOR": {2}, "CEILING": {2}, "LEFT": {2}, "RIGHT": {2}, "MID": {2, 3},
    "CHOOSE": {1}, "OFFSET": {2, 3, 4, 5}, "QUERY": {3}, "SEQUENCE": {1, 2, 3, 4},
    "LARGE": {2}, "SMALL": {2}, "WEEKDAY": {2}, "WEEKNUM": {2}, "DATE": {1, 2, 3},
    "SUBTOTAL": {1}, "MOD": {2}, "RANK": {3}, "SORT": {2, 3, 4, 5}, "SORTN": {2, 3, 4, 5},
    "CHOOSECOLS": {2, 3, 4, 5, 6}, "CHOOSEROWS": {2, 3, 4, 5, 6}, "ARRAY_CONSTRAIN": {2, 3},
    "SPLIT": {3, 4}, "TEXT": {2}, "EDATE": {2}, "EOMONTH": {2}, "WORKDAY": {2},
    "IMPORTHTML": {3}, "ADDRESS": {1, 2, 3, 4}, "REPT": {2}, "SUBSTITUTE": {4},
    "FIND": {3}, "SEARCH": {3}, "UNIQUE": {2, 3}, "TOCOL": {2}, "TOROW": {2},
    "WRAPROWS": {2}, "WRAPCOLS": {2}, "MAKEARRAY": {1, 2}, "RANDBETWEEN": {1, 2},
    "PERCENTILE": {2}, "QUARTILE": {2}, "DATEDIF": {3}, "EPOCHTODATE": {2},
    "SPARKLINE": {2}, "IMAGE": {2, 3, 4}, "FILTER": set(), "NETWORKDAYS": set(),
    "LOG": {2}, "POWER": {2}, "TIME": {1, 2, 3},
}
NUMEROS_TOLERADOS = {0.0, 1.0, 100.0, -1.0}

RE_TOTAL = re.compile(r"^\s*(TOTAL|TOTAIS|TOTAL GERAL|SOMA|SUBTOTAL|GRAND TOTAL)\b", re.I)
RE_RESUMO = re.compile(r"^\s*(TOTAL|TOTAIS|M[ÉE]DIA|RESUMO|META|SOMA|SUBTOTAL)\b", re.I)
RE_COLUNA_TAXA = re.compile(
    r"%|\bTAXA\b|\bTX\b|\bROI\b|\bROAS\b|\bCPA\b|\bCPC\b|\bCPM\b|\bCTR\b|\bCPL\b|CUSTO POR|"
    r"CONVERS|TICKET|\bACV\b|SOBRE|\bRATE\b|POR CLIQUE|M[ÉE]DIO", re.I)
_MESES = (r"jan(?:eiro)?|fev(?:ereiro)?|mar(?:[cç]o)?|abr(?:il)?|mai(?:o)?|jun(?:ho)?|"
          r"jul(?:ho)?|ago(?:sto)?|set(?:embro)?|out(?:ubro)?|nov(?:embro)?|dez(?:embro)?|"
          r"feb|apr|may|aug|sep|oct|dec")
RE_ABA_MES = re.compile(r"(?:^|[^a-z])(" + _MESES + r")\s*[-_/ .]?\s*(\d{4}|\d{2})(?!\d)", re.I)

RE_DUMMY = re.compile(r'^=\s*IFERROR\(\s*__xludf\.DUMMYFUNCTION\(\s*"((?:[^"]|"")*)"\s*\)\s*,(.*)\)\s*$',
                      re.S | re.I)
RE_STRING = re.compile(r'"(?:[^"]|"")*"')
RE_ABA_ASPAS = re.compile(r"'(?:[^']|'')*'")
RE_REF = re.compile(
    r"(?<![A-Za-z0-9_.$])(\$?)([A-Z]{1,3})(\$?)(\d+)(?![A-Za-z0-9_(!])"   # célula
    r"|(?<=:)(\$?)([A-Z]{1,3})(?![A-Za-z0-9_(!])"                          # coluna após dois-pontos
    r"|(?<![A-Za-z0-9_.$])(\$?)([A-Z]{1,3})(?=:\$?[A-Z]{1,3}(?![A-Za-z0-9_(]))")  # coluna antes
RE_INTERVALO_VERTICAL = re.compile(
    r"(?<![A-Za-z0-9_.$!'])\$?([A-Z]{1,3})\$?(\d+):\$?([A-Z]{1,3})\$?(\d+)(?![A-Za-z0-9_(])")

# Mascaramento de dados pessoais.
RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
RE_NUMERO_LONGO = re.compile(r"\+?\(?\d[\d\s().\-/]{7,}\d")
RE_NUMERO_COMO_TEXTO = re.compile(
    r"^\s*(?:(?:-?\s*R\$\s*-?\s*\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?)"
    r"|(?:-?\d+(?:[.,]\d+)?\s*%)"
    r"|(?:-?\d{1,3}(?:\.\d{3})+,\d{1,2})"
    r"|(?:-?\d+,\d{1,4})"
    r"|(?:-?\d{1,7}\.\d{1,2}))\s*$")


def mascarar(texto, limite=40):
    """Esconde e-mail, telefone, CPF e CNPJ e corta o texto em `limite` caracteres."""
    if texto is None:
        return ""
    texto = str(texto)
    texto = RE_EMAIL.sub("[e-mail ocultado]", texto)

    def _numero(m):
        digitos = re.sub(r"\D", "", m.group())
        return "[número pessoal ocultado]" if len(digitos) >= 9 else m.group()

    texto = RE_NUMERO_LONGO.sub(_numero, texto)
    texto = texto.replace("\n", " ").replace("|", "/")
    if limite and len(texto) > limite:
        texto = texto[:limite - 1] + "…"
    return texto


def mascarar_formula(formula, limite=140):
    """Mascara dados pessoais e corta textos longos entre aspas dentro de uma fórmula."""
    def _texto(m):
        conteudo = m.group()[1:-1]
        return '"' + mascarar(conteudo, 40) + '"'
    return mascarar(RE_STRING.sub(_texto, formula), limite)


def letra(coluna):
    return get_column_letter(coluna)


def celula(linha, coluna):
    return "%s%d" % (letra(coluna), linha)


def indice_coluna(letras):
    total = 0
    for ch in letras:
        total = total * 26 + (ord(ch) - 64)
    return total


# ---------------------------------------------------------------------------
# Fórmulas: desembrulhar, forma relativa, esqueleto
# ---------------------------------------------------------------------------

def desembrulhar(formula):
    """Desfaz IFERROR(__xludf.DUMMYFUNCTION("..."),valor) do exportador do Google.
    Devolve (formula_original, eh_parte_de_matriz)."""
    m = RE_DUMMY.match(formula)
    if not m:
        return formula, False
    original = m.group(1).replace('""', '"').strip()
    if original.strip('"').upper() == "COMPUTED_VALUE":
        return None, True
    if not original.startswith("="):
        original = "=" + original
    return original, False


def _segmentos(formula):
    """Divide a fórmula em trechos (eh_protegido, texto): textos entre aspas duplas
    e nomes de aba entre aspas simples ficam protegidos."""
    partes = []
    i = 0
    padrao = re.compile(r'"(?:[^"]|"")*"|\'(?:[^\']|\'\')*\'')
    for m in padrao.finditer(formula):
        if m.start() > i:
            partes.append((False, formula[i:m.start()]))
        partes.append((True, m.group()))
        i = m.end()
    if i < len(formula):
        partes.append((False, formula[i:]))
    return partes


def analisar_referencias(formula, linha, coluna):
    """Devolve (forma_relativa, esqueleto, referencias).

    forma_relativa: fórmula com referências no estilo R1C1 relativo à célula.
    esqueleto: fórmula com cada referência trocada por "§", sem parênteses e espaços,
               em maiúsculas (serve para agrupar fórmulas "irmãs").
    referencias: lista de dicionários com linha/coluna alvo e se são absolutas.
    """
    referencias = []
    forma = []
    esqueleto = []
    for protegido, trecho in _segmentos(formula):
        if protegido:
            forma.append(trecho)
            esqueleto.append(trecho)
            continue

        def _troca(m, montar_forma=True):
            if m.group(2):
                col_abs, col_txt, lin_abs, lin_txt = m.group(1), m.group(2), m.group(3), m.group(4)
                col = indice_coluna(col_txt)
                lin = int(lin_txt)
                ref = {"tipo": "celula", "linha": lin, "coluna": col,
                       "linha_absoluta": bool(lin_abs), "coluna_absoluta": bool(col_abs)}
            else:
                col_abs = m.group(5) if m.group(6) else m.group(7)
                col_txt = m.group(6) or m.group(8)
                col = indice_coluna(col_txt)
                ref = {"tipo": "coluna", "linha": None, "coluna": col,
                       "linha_absoluta": False, "coluna_absoluta": bool(col_abs)}
            referencias.append(ref)
            parte_c = ("C%d" % col) if ref["coluna_absoluta"] else ("C[%d]" % (col - coluna))
            if ref["tipo"] == "celula":
                parte_r = ("R%d" % ref["linha"]) if ref["linha_absoluta"] else \
                    ("R[%d]" % (ref["linha"] - linha))
                return parte_r + parte_c
            return parte_c

        forma.append(RE_REF.sub(_troca, trecho))
        esqueleto.append(RE_REF.sub("§", trecho))
    esqueleto_texto = re.sub(r"[()\s]", "", "".join(esqueleto)).upper()
    return "".join(forma), esqueleto_texto, referencias


def forma_sem_parenteses(forma):
    return re.sub(r"[()\s]", "", forma).upper()


def funcoes_usadas(formula):
    sem_textos = RE_STRING.sub('""', formula)
    sem_textos = RE_ABA_ASPAS.sub("''", sem_textos)
    return [f.upper() for f in re.findall(r"([A-Za-z_][A-Za-z0-9_.]*)\s*\(", sem_textos)]


def constantes_escondidas(formula):
    """Números literais fora de texto que não são 0, 1, 100, -1 nem argumentos de índice."""
    try:
        tokens = tokenizar(formula, "ingles")
    except Exception:
        return []
    encontrados = []
    pilha = []  # [nome_da_funcao, indice_do_argumento]
    anterior_significativo = None
    nome_pendente = None
    for tipo, texto in tokens:
        if tipo == "espaco":
            continue
        if tipo == "identificador":
            nome_pendente = texto.upper()
        elif tipo == "abre":
            pilha.append([nome_pendente or "", 1])
            nome_pendente = None
        elif tipo == "fecha":
            if pilha:
                pilha.pop()
            nome_pendente = None
        elif tipo == "separador_argumento":
            if pilha:
                pilha[-1][1] += 1
        elif tipo in ("abre_matriz",):
            pilha.append(["{", 1])
        elif tipo in ("fecha_matriz",):
            if pilha:
                pilha.pop()
        elif tipo == "numero":
            try:
                valor = float(texto)
            except ValueError:
                valor = None
            negativo = anterior_significativo == ("outro", "-")
            if valor is not None:
                comparado = -valor if negativo else valor
                if comparado in NUMEROS_TOLERADOS or valor in NUMEROS_TOLERADOS:
                    pass
                elif pilha and pilha[-1][0] == "{":
                    pass
                elif pilha and pilha[-1][1] in ARGUMENTOS_DE_INDICE.get(pilha[-1][0], set()):
                    pass
                else:
                    encontrados.append(("-" if negativo else "") + texto)
            nome_pendente = None
        else:
            nome_pendente = None if tipo != "identificador" else nome_pendente
        anterior_significativo = (tipo, texto)
    return encontrados


def _argumentos_de(formula, nome_funcao):
    """Lista de listas de argumentos (texto) de cada chamada à função indicada."""
    resultado = []
    try:
        tokens = tokenizar(formula, "ingles")
    except Exception:
        return resultado
    i = 0
    while i < len(tokens):
        tipo, texto = tokens[i]
        if tipo == "identificador" and texto.upper() == nome_funcao:
            j = i + 1
            while j < len(tokens) and tokens[j][0] == "espaco":
                j += 1
            if j < len(tokens) and tokens[j][0] == "abre":
                profundidade = 0
                argumentos = [[]]
                k = j
                while k < len(tokens):
                    t, x = tokens[k]
                    if t in ("abre", "abre_matriz"):
                        profundidade += 1
                        if profundidade > 1:
                            argumentos[-1].append(x)
                    elif t in ("fecha", "fecha_matriz"):
                        profundidade -= 1
                        if profundidade == 0:
                            break
                        argumentos[-1].append(x)
                    elif t == "separador_argumento" and profundidade == 1:
                        argumentos.append([])
                    else:
                        argumentos[-1].append(x)
                    k += 1
                resultado.append(["".join(a).strip() for a in argumentos])
        i += 1
    return resultado


# ---------------------------------------------------------------------------
# Leitura da planilha
# ---------------------------------------------------------------------------

class Aba:
    """Conteúdo de uma aba já separado em fórmulas, constantes e valores calculados."""

    def __init__(self, nome, oculta):
        self.nome = nome
        self.oculta = oculta
        self.formulas = {}       # (linha, coluna) -> fórmula original (desembrulhada)
        self.constantes = {}     # (linha, coluna) -> valor digitado
        self.matriz = set()      # células que são partes espalhadas de matriz
        self.valores = {}        # (linha, coluna) -> valor calculado (só fórmulas e erros)
        self.mescladas = []
        self.max_linha = 0
        self.max_coluna = 0

    def valor(self, linha, coluna):
        chave = (linha, coluna)
        if chave in self.constantes:
            return self.constantes[chave]
        return self.valores.get(chave)

    def preenchida(self, linha, coluna):
        chave = (linha, coluna)
        return chave in self.formulas or chave in self.constantes or chave in self.matriz


def ler_planilha(caminho):
    livro_formulas = openpyxl.load_workbook(caminho, data_only=False)
    livro_valores = openpyxl.load_workbook(caminho, data_only=True)
    abas = []
    for ws in livro_formulas.worksheets:
        aba = Aba(ws.title, ws.sheet_state != "visible")
        aba.mescladas = [str(r) for r in ws.merged_cells.ranges]
        for linha_celulas in ws.iter_rows():
            for c in linha_celulas:
                v = c.value
                if v is None or (isinstance(v, str) and v == ""):
                    continue
                chave = (c.row, c.column)
                if isinstance(v, ArrayFormula):
                    v = v.text or ""
                if isinstance(v, str) and v.startswith("=") and len(v) > 1:
                    original, eh_matriz = desembrulhar(v)
                    if eh_matriz:
                        aba.matriz.add(chave)
                    else:
                        aba.formulas[chave] = original
                else:
                    aba.constantes[chave] = v
                aba.max_linha = max(aba.max_linha, c.row)
                aba.max_coluna = max(aba.max_coluna, c.column)
        wv = livro_valores[ws.title]
        alvos = set(aba.formulas) | set(aba.matriz)
        for linha_celulas in wv.iter_rows():
            for c in linha_celulas:
                v = c.value
                if v is None:
                    continue
                chave = (c.row, c.column)
                if chave in alvos or (isinstance(v, str) and v in ERROS):
                    aba.valores[chave] = v
        abas.append(aba)
    return abas


# ---------------------------------------------------------------------------
# Estrutura da aba: cabeçalho, região de dados e linhas de total
# ---------------------------------------------------------------------------

class Estrutura:
    def __init__(self, aba):
        self.aba = aba
        self.linha_cabecalho = None
        self.colunas = []
        self.linhas_total = []
        self.linhas_resumo_a_partir = None
        self.primeira_dado = None
        self.ultima_dado = None
        self.coluna_chave = None
        self.cabecalhos = {}
        self._detectar()

    def _detectar(self):
        aba = self.aba
        melhor, melhor_qtd = None, 0
        for linha in range(1, min(aba.max_linha, 12) + 1):
            qtd = sum(1 for c in range(1, aba.max_coluna + 1)
                      if isinstance(aba.constantes.get((linha, c)), str))
            if qtd > melhor_qtd:
                melhor, melhor_qtd = linha, qtd
        if melhor is None or melhor_qtd < 3:
            return
        self.linha_cabecalho = melhor
        self.colunas = sorted(c for c in range(1, aba.max_coluna + 1)
                              if (melhor, c) in aba.constantes)
        for c in self.colunas:
            self.cabecalhos[c] = str(aba.constantes[(melhor, c)])
        # Coluna chave: a primeira coluna do cabeçalho.
        self.coluna_chave = self.colunas[0]
        self.primeira_dado = melhor + 1
        for linha in range(melhor + 1, aba.max_linha + 1):
            for c in range(1, min(4, aba.max_coluna) + 1):
                v = aba.constantes.get((linha, c))
                if isinstance(v, str) and RE_TOTAL.match(v):
                    self.linhas_total.append(linha)
                    break
        if self.linhas_total:
            fim = self.linhas_total[0] - 1
            self.linhas_resumo_a_partir = self.linhas_total[0]
        else:
            fim = melhor
            for linha in range(melhor + 1, aba.max_linha + 1):
                if any(aba.preenchida(linha, c) for c in self.colunas):
                    fim = linha
            # sem linha de total: resumo abaixo de linha com "MÉDIA"/"META"
            for linha in range(melhor + 1, fim + 1):
                v = aba.constantes.get((linha, self.coluna_chave))
                if isinstance(v, str) and RE_RESUMO.match(v):
                    self.linhas_resumo_a_partir = linha
                    fim = linha - 1
                    break
        self.ultima_dado = fim

    def eh_linha_de_dados(self, linha):
        return (self.primeira_dado is not None and
                self.primeira_dado <= linha <= (self.ultima_dado or 0))

    def ultima_linha_com_chave(self):
        """Última linha da região de dados com valor digitado na coluna chave."""
        ultima = None
        if self.coluna_chave is None:
            return None
        for linha in range(self.primeira_dado, (self.ultima_dado or 0) + 1):
            if (linha, self.coluna_chave) in self.aba.constantes:
                ultima = linha
        return ultima


# ---------------------------------------------------------------------------
# Achados
# ---------------------------------------------------------------------------

class Achados:
    def __init__(self, limite_exemplos):
        self.lista = []
        self.limite = limite_exemplos

    def adicionar(self, gravidade, verificacao, aba, celulas, evidencia, correcao, chave=None):
        self.lista.append({
            "gravidade": gravidade,
            "verificacao": verificacao,
            "abas": [aba] if aba else [],
            "celulas": list(celulas),
            "evidencia": evidencia,
            "correcao": correcao,
            "chave": chave,
        })

    def mesclar_entre_abas(self):
        """Achados idênticos (mesma chave) em abas diferentes viram um só."""
        por_chave = collections.OrderedDict()
        sem_chave = []
        for achado in self.lista:
            if not achado["chave"]:
                sem_chave.append(achado)
                continue
            if achado["chave"] in por_chave:
                existente = por_chave[achado["chave"]]
                existente["abas"].extend(achado["abas"])
            else:
                por_chave[achado["chave"]] = achado
        self.lista = list(por_chave.values()) + sem_chave


def _lista_celulas(celulas, limite):
    celulas = list(celulas)
    if len(celulas) <= limite:
        return ", ".join(celulas)
    return ", ".join(celulas[:limite]) + " e mais %d" % (len(celulas) - limite)


# ---------------------------------------------------------------------------
# Verificações
# ---------------------------------------------------------------------------

def verificar_erros(aba, achados, limite):
    por_tipo = collections.Counter()
    exemplos = []
    por_coluna = collections.Counter()
    for (linha, coluna), v in sorted(aba.valores.items()):
        if isinstance(v, str) and v in ERROS:
            por_tipo[v] += 1
            por_coluna[letra(coluna)] += 1
            if len(exemplos) < limite:
                exemplos.append((linha, coluna, v))
    total = sum(por_tipo.values())
    if not total:
        return
    partes = ", ".join("%s: %d" % (k, n) for k, n in por_tipo.most_common())
    colunas = ", ".join("%s (%d)" % (k, n) for k, n in por_coluna.most_common(6))
    detalhes = []
    for linha, coluna, v in exemplos[:5]:
        f = aba.formulas.get((linha, coluna))
        detalhes.append("%s = %s%s" % (celula(linha, coluna), v,
                                       (" em `" + mascarar_formula(f, 80) + "`") if f else
                                       " (valor sem fórmula)"))
    correcao = ("Abrir cada célula e corrigir a causa: #REF! referência apagada; #DIV/0! "
                "divisor vazio (usar IF(divisor=0,\"\",...)); #N/A chave não encontrada; "
                "#NAME? função inexistente ou nome em português dentro de .xlsx; #ERROR! "
                "análise da fórmula (em dados importados, texto começando com + ou = vira fórmula: "
                "gravar como texto com apóstrofo ou formatar a coluna como texto antes de colar).")
    achados.adicionar("Crítico", "a) Erros calculados", aba.nome,
                      [celula(l, c) for l, c, _ in exemplos],
                      "%d células com erro (%s). Colunas: %s. Exemplos: %s" %
                      (total, partes, colunas, "; ".join(detalhes)), correcao)


def _formas_da_aba(aba):
    cache = {}
    for (linha, coluna), f in aba.formulas.items():
        cache[(linha, coluna)] = analisar_referencias(f, linha, coluna)
    return cache


def _eh_agregacao_da_propria_coluna(formula, coluna):
    for m in RE_INTERVALO_VERTICAL.finditer(RE_STRING.sub('""', formula)):
        if indice_coluna(m.group(1)) == coluna == indice_coluna(m.group(3)):
            return True
    return False


def verificar_consistencia_coluna(aba, est, formas, achados, limite):
    """b) fórmula inconsistente e c) valor digitado por cima de fórmula."""
    por_coluna = collections.defaultdict(list)
    for (linha, coluna), (forma, _, _) in formas.items():
        if est.linha_cabecalho is not None:
            if not est.eh_linha_de_dados(linha):
                continue
        elif _eh_agregacao_da_propria_coluna(aba.formulas[(linha, coluna)], coluna):
            continue
        por_coluna[coluna].append((linha, forma))
    for coluna, itens in sorted(por_coluna.items()):
        if len(itens) < 5:
            continue
        # Painéis empilham blocos diferentes na mesma coluna, separados por linhas vazias
        # ou de título: comparar fórmulas só dentro do mesmo bloco contínuo.
        itens = sorted(itens)
        blocos, atual = [], [itens[0]]
        for anterior, item in zip(itens, itens[1:]):
            if item[0] - anterior[0] > 1:
                blocos.append(atual)
                atual = []
            atual.append(item)
        blocos.append(atual)
        for bloco in blocos:
            _inconsistencia_no_bloco(aba, est, coluna, bloco, achados, limite)
        _valor_digitado(aba, est, coluna, itens, achados, limite)


def _inconsistencia_no_bloco(aba, est, coluna, itens, achados, limite):
    if len(itens) >= 5:
        contagem = collections.Counter(forma_sem_parenteses(f) for _, f in itens)
        majoritaria, qtd = contagem.most_common(1)[0]
        if qtd < 0.6 * len(itens) or qtd == len(itens):
            pass
        else:
            desvios = [(l, f) for l, f in itens if forma_sem_parenteses(f) != majoritaria]
            exemplo_ok = next(l for l, f in itens if forma_sem_parenteses(f) == majoritaria)
            grupos = collections.OrderedDict()
            for l, f in desvios:
                grupos.setdefault(forma_sem_parenteses(f), []).append(l)
            for forma_desvio, linhas in grupos.items():
                cel = [celula(l, coluna) for l in linhas]
                ex = linhas[0]
                achados.adicionar(
                    "Crítico", "b) Fórmula inconsistente na coluna", aba.nome, cel[:limite],
                    "Coluna %s (%s): %d de %d fórmulas seguem `%s` (ex.: %s `%s`), mas %s usa `%s`."
                    % (letra(coluna), mascarar(est.cabecalhos.get(coluna, ""), 40), qtd, len(itens),
                       mascarar_formula(majoritaria, 60), celula(exemplo_ok, coluna),
                       mascarar_formula(aba.formulas[(exemplo_ok, coluna)], 60),
                       _lista_celulas(cel, 6), mascarar_formula(aba.formulas[(ex, coluna)], 70)),
                    "Conferir se a diferença é intencional. Se não for, copiar a fórmula de %s "
                    "para %s. Para evitar o problema, usar uma única ARRAYFORMULA no topo da coluna."
                    % (celula(exemplo_ok, coluna), _lista_celulas(cel, 4)),
                    chave=("b", letra(coluna), forma_desvio, len(linhas)))


def _valor_digitado(aba, est, coluna, itens, achados, limite):
        # c) valor digitado no meio de coluna de fórmulas (só colunas da tabela; painéis
        # laterais de simulação têm entradas legítimas misturadas com fórmulas)
        if est.linha_cabecalho is not None and coluna not in est.colunas:
            return
        linhas_formula = [l for l, _ in itens]
        if est.linha_cabecalho is not None:
            inicio, fim = est.primeira_dado, est.ultima_dado
        else:
            inicio, fim = min(linhas_formula), max(linhas_formula)
        constantes = [(l, aba.constantes[(l, coluna)]) for l in range(inicio, fim + 1)
                      if (l, coluna) in aba.constantes
                      and isinstance(aba.constantes[(l, coluna)], (int, float))
                      and not isinstance(aba.constantes[(l, coluna)], bool)
                      and min(linhas_formula) <= l <= max(linhas_formula) + 1]
        total = len(itens) + len(constantes)
        if constantes and len(itens) >= 0.7 * total and len(constantes) <= 0.3 * total:
            vizinha = linhas_formula[0]
            cel = [celula(l, coluna) for l, _ in constantes]
            valores = ", ".join("%s = %s" % (celula(l, coluna), _numero(v))
                                for l, v in constantes[:6])
            achados.adicionar(
                "Crítico", "c) Valor digitado por cima de fórmula", aba.nome, cel[:limite],
                "Coluna %s (%s) tem fórmula em %d linhas, mas valor fixo em %s. A célula vizinha "
                "%s usa `%s`." % (letra(coluna), mascarar(est.cabecalhos.get(coluna, ""), 40),
                                  len(itens), valores, celula(vizinha, coluna),
                                  mascarar_formula(aba.formulas[(vizinha, coluna)], 70)),
                "Restaurar a fórmula nessas células (copiar de %s) e proteger a coluna "
                "(Dados > Proteger páginas e intervalos) ou trocá-la por ARRAYFORMULA no topo. "
                "Se o valor diferente for real (por exemplo, outro preço), levá-lo para uma "
                "coluna de entrada própria." % celula(vizinha, coluna),
                chave=("c", letra(coluna), tuple(cel), tuple(v for _, v in constantes)))


def _numero(v):
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.strftime("%d/%m/%Y")
    return mascarar(v, 40)


def verificar_irmas(aba, est, formas, achados, limite):
    """b2) referência fora do padrão das colunas irmãs na mesma linha."""
    if est.linha_cabecalho is None:
        return
    linhas = sorted({l for (l, _) in formas if est.eh_linha_de_dados(l) or l in est.linhas_total})
    desvios = collections.defaultdict(list)  # (coluna, zona, descricao) -> linhas
    for linha in linhas:
        familias = collections.defaultdict(list)
        for (l, c), (forma, esqueleto, refs) in formas.items():
            if l != linha or not refs:
                continue
            assinatura = tuple(r["coluna_absoluta"] for r in refs)
            familias[(esqueleto, assinatura)].append((c, refs))
        for (_, assinatura), membros in familias.items():
            if len(membros) < 4:
                continue
            posicoes_relativas = [k for k, absoluta in enumerate(assinatura) if not absoluta]
            if not posicoes_relativas:
                continue
            p0 = posicoes_relativas[0]
            desloc0 = collections.Counter(r[p0]["coluna"] - c for c, r in membros)
            d_maj, qtd_maj = desloc0.most_common(1)[0]
            subfamilia = [(c, r) for c, r in membros if r[p0]["coluna"] - c == d_maj]
            zona = "total" if linha in est.linhas_total else "dados"
            # Primeira posição: desvio de deslocamento numa família forte.
            if qtd_maj >= 0.75 * len(membros) and len(membros) >= 5:
                for c, r in membros:
                    if r[p0]["coluna"] - c != d_maj:
                        esperado = c + d_maj
                        desvios[(c, zona, p0, letra(r[p0]["coluna"]), letra(esperado))].append(linha)
            if len(subfamilia) < 4:
                continue
            for k in posicoes_relativas[1:]:
                alvos = collections.Counter(r[k]["coluna"] for c, r in subfamilia)
                alvo_maj, qtd_alvo = alvos.most_common(1)[0]
                if qtd_alvo >= 0.6 * len(subfamilia) and qtd_alvo < len(subfamilia):
                    for c, r in subfamilia:
                        if r[k]["coluna"] != alvo_maj:
                            # A coluna-base do grupo usada em outra posição: é outra métrica.
                            if any(r[j]["coluna"] == alvo_maj for j in range(len(r)) if j != k):
                                continue
                            desvios[(c, zona, k, letra(r[k]["coluna"]), letra(alvo_maj))].append(linha)
                    continue
                if len(subfamilia) >= 5:
                    desl = collections.Counter(r[k]["coluna"] - c for c, r in subfamilia)
                    d2, q2 = desl.most_common(1)[0]
                    if q2 >= 0.75 * len(subfamilia) and q2 < len(subfamilia):
                        for c, r in subfamilia:
                            if r[k]["coluna"] - c != d2:
                                desvios[(c, zona, k, letra(r[k]["coluna"]),
                                         letra(c + d2))].append(linha)
    for (coluna, zona, _, usada, esperada), linhas_desvio in sorted(desvios.items()):
        primeira = linhas_desvio[0]
        f = aba.formulas.get((primeira, coluna), "")
        onde = ("na linha de total" if zona == "total" else "em %d linhas de dados" % len(linhas_desvio))
        cel = [celula(l, coluna) for l in linhas_desvio]
        achados.adicionar(
            "Alto", "b2) Referência fora do padrão das colunas vizinhas", aba.nome, cel[:limite],
            "Coluna %s (%s) %s: `%s` usa a coluna %s, enquanto as colunas irmãs com a mesma "
            "estrutura apontariam para a coluna %s." % (
                letra(coluna), mascarar(est.cabecalhos.get(coluna, ""), 40), onde,
                mascarar_formula(f, 70), usada, esperada),
            "Conferir pelo cabeçalho qual coluna é a certa. Se for erro, trocar %s por %s em "
            "toda a coluna %s (provável cópia de fórmula com referência errada)." % (
                usada, esperada, letra(coluna)),
            chave=("b2", letra(coluna), zona, usada, esperada))


def verificar_total_contra_dados(aba, est, formas, achados, limite):
    """b3) linha de total com fórmula de razão diferente da usada nas linhas de dados."""
    if est.linha_cabecalho is None or not est.linhas_total:
        return
    for linha_total in est.linhas_total:
        for coluna in est.colunas:
            chave = (linha_total, coluna)
            if chave not in formas:
                continue
            f_total = aba.formulas[chave]
            if any(fn in AGREGACOES for fn in funcoes_usadas(f_total)) and \
                    _eh_agregacao_da_propria_coluna(f_total, coluna):
                continue
            forma_t, esq_t, refs_t = formas[chave]
            dados = [formas[(l, coluna)] for l in range(est.primeira_dado, est.ultima_dado + 1)
                     if (l, coluna) in formas]
            if len(dados) < 5:
                continue
            contagem = collections.Counter(forma_sem_parenteses(f) for f, _, _ in dados)
            forma_maj, qtd = contagem.most_common(1)[0]
            if qtd < 0.6 * len(dados):
                continue
            modelo = next(d for d in dados if forma_sem_parenteses(d[0]) == forma_maj)
            if modelo[1] != esq_t or forma_sem_parenteses(forma_t) == forma_maj:
                continue
            diferencas = []
            for rt, rd in zip(refs_t, modelo[2]):
                if rt["coluna"] - coluna != rd["coluna"] - coluna or \
                        rt["coluna_absoluta"] != rd["coluna_absoluta"]:
                    diferencas.append((letra(rt["coluna"]), letra(rd["coluna"])))
            if not diferencas:
                continue
            exemplo = next(l for l in range(est.primeira_dado, est.ultima_dado + 1)
                           if (l, coluna) in formas and
                           forma_sem_parenteses(formas[(l, coluna)][0]) == forma_maj)
            achados.adicionar(
                "Alto", "b3) Total calculado diferente das linhas", aba.nome,
                [celula(linha_total, coluna)],
                "Coluna %s (%s): o total `%s` usa %s, mas as linhas de dados (ex.: %s `%s`) "
                "usam %s na mesma posição." % (
                    letra(coluna), mascarar(est.cabecalhos.get(coluna, ""), 40),
                    mascarar_formula(f_total, 70), ", ".join(a for a, _ in diferencas),
                    celula(exemplo, coluna), mascarar_formula(aba.formulas[(exemplo, coluna)], 60),
                    ", ".join(b for _, b in diferencas)),
                "Reescrever o total com a mesma lógica das linhas, aplicada aos totais das "
                "colunas certas (trocar %s por %s)." % (
                    ", ".join(a for a, _ in diferencas), ", ".join(b for _, b in diferencas)),
                chave=("b3", letra(coluna), tuple(diferencas)))


def verificar_formula_parcial(aba, est, formas, achados, limite):
    """c4) coluna calculada com fórmula só em parte das linhas de dados."""
    if est.linha_cabecalho is None or est.coluna_chave is None:
        return
    linhas_chave = [l for l in range(est.primeira_dado, (est.ultima_dado or 0) + 1)
                    if (l, est.coluna_chave) in aba.constantes]
    if len(linhas_chave) < 5:
        return
    grupos = collections.OrderedDict()  # linhas faltando -> [(coluna, dados)]
    for coluna in est.colunas:
        if coluna == est.coluna_chave:
            continue
        com_formula = []
        for l in linhas_chave:
            if (l, coluna) not in formas:
                continue
            refs = formas[(l, coluna)][2]
            if any(r["tipo"] == "celula" and r["linha"] == l and not r["linha_absoluta"]
                   for r in refs):
                com_formula.append(l)
        if not com_formula:
            continue
        faltando = [l for l in linhas_chave if (l, coluna) not in aba.formulas]
        if not faltando:
            continue
        fixas = [l for l in faltando if isinstance(aba.constantes.get((l, coluna)), (int, float))
                 and not isinstance(aba.constantes.get((l, coluna)), bool)]
        vazias = [l for l in faltando if (l, coluna) not in aba.constantes]
        outras = len(faltando) - len(fixas) - len(vazias)
        if outras > 0.2 * len(faltando):
            continue  # coluna de texto ou mista: não é coluna calculada
        proporcao = len(com_formula) / float(len(linhas_chave))
        if proporcao >= 0.7 and fixas and len(fixas) <= 0.3 * len(linhas_chave):
            continue  # já coberto pela verificação c)
        grupos.setdefault(tuple(faltando), []).append((coluna, com_formula, fixas, vazias))
    for faltando, membros in grupos.items():
        if len(membros) >= 2:
            colunas_txt = ", ".join(letra(c) for c, *_ in membros)
            coluna, com_formula, fixas, vazias = membros[0]
            linhas_txt = _lista_celulas(["linha %d" % l for l in faltando], 6)
            achados.adicionar(
                "Alto", "c4) Fórmula só em parte das linhas", aba.nome,
                [celula(l, c) for l in faltando for c, *_ in membros][:limite],
                "As colunas calculadas %s têm fórmula nas demais linhas com %s preenchida, mas "
                "não em %s (ex.: %s `%s` e %s vazia ou fixa)." % (
                    colunas_txt, letra(est.coluna_chave), linhas_txt, celula(com_formula[0], coluna),
                    mascarar_formula(aba.formulas[(com_formula[0], coluna)], 50),
                    celula(faltando[0], coluna)),
                "Copiar as fórmulas da linha de cima para %s; sem isso essas linhas ficam fora "
                "dos cálculos (por exemplo, um dia inteiro sem custo e sem taxa)." % linhas_txt,
                chave=("c4g", colunas_txt, faltando[:3]))
            continue
        coluna, com_formula, fixas, vazias = membros[0]
        faltando = list(faltando)
        modelo = com_formula[0]
        cel_faltando = [celula(l, coluna) for l in faltando]
        partes = []
        if fixas:
            partes.append("valor fixo em %d (ex.: %s = %s)" % (
                len(fixas), celula(fixas[0], coluna), _numero(aba.constantes[(fixas[0], coluna)])))
        if vazias:
            partes.append("vazia em %d (ex.: %s)" % (len(vazias), celula(vazias[0], coluna)))
        achados.adicionar(
            "Alto", "c4) Fórmula só em parte das linhas", aba.nome, cel_faltando[:limite],
            "Coluna %s (%s): fórmula em %d de %d linhas com %s preenchida (ex.: %s `%s`); "
            "nas demais, %s." % (
                letra(coluna), mascarar(est.cabecalhos.get(coluna, ""), 40), len(com_formula),
                len(linhas_chave), letra(est.coluna_chave), celula(modelo, coluna),
                mascarar_formula(aba.formulas[(modelo, coluna)], 60), "; ".join(partes)),
            "Copiar a fórmula de %s para todas as linhas da coluna (ou usar uma única "
            "ARRAYFORMULA no topo) e proteger a coluna, para quem preenche saber que ela é "
            "calculada." % celula(modelo, coluna),
            chave=("c4", letra(coluna), len(com_formula), tuple(faltando[:3])))


def verificar_linha_total(aba, est, achados, limite):
    """c2) total digitado no meio de totais com fórmula, e total inteiro fotografado."""
    for linha_total in est.linhas_total:
        numericos = [c for c in est.colunas if c != est.coluna_chave and
                     isinstance(aba.constantes.get((linha_total, c)), (int, float)) and
                     not isinstance(aba.constantes.get((linha_total, c)), bool)]
        formulas = [c for c in est.colunas if (linha_total, c) in aba.formulas]
        if formulas and numericos and len(formulas) >= 0.7 * (len(formulas) + len(numericos)):
            cel = [celula(linha_total, c) for c in numericos]
            achados.adicionar(
                "Alto", "c2) Total digitado em vez de calculado", aba.nome, cel[:limite],
                "Na linha de total (linha %d), %s tem valor fixo (%s) enquanto %d outros totais "
                "são fórmulas." % (linha_total, _lista_celulas(cel, 6),
                                   ", ".join(_numero(aba.constantes[(linha_total, c)])
                                             for c in numericos[:6]), len(formulas)),
                "Trocar o valor fixo pela fórmula de soma da coluna, igual às vizinhas "
                "(ex.: =SUM(%s%d:%s%d))." % (letra(numericos[0]), est.primeira_dado,
                                             letra(numericos[0]), est.ultima_dado),
                chave=("c2", tuple(cel)))
        elif not formulas and len(numericos) >= 5:
            achados.adicionar(
                "Médio", "c3) Linha de total com valores fixos", aba.nome,
                ["linha %d" % linha_total],
                "A linha de total (linha %d) tem %d números fixos e nenhuma fórmula: é uma "
                "fotografia gravada por script ou colada como valor." % (linha_total, len(numericos)),
                "Se a aba precisa refletir mudanças nos dados, calcular os totais com fórmula "
                "(SUM e razões de somas). Se é arquivo morto, dizer isso no nome ou no topo da aba.",
                chave=("c3", linha_total))


def verificar_constantes(aba, est, achados, limite):
    """d) constantes numéricas dentro de fórmulas."""
    por_coluna = collections.OrderedDict()
    for (linha, coluna), f in sorted(aba.formulas.items(), key=lambda x: (x[0][1], x[0][0])):
        numeros = constantes_escondidas(f)
        if numeros:
            por_coluna.setdefault(coluna, []).append((linha, numeros))
    if not por_coluna:
        return
    itens = []
    celulas = []
    for coluna, lista in por_coluna.items():
        linha, numeros = lista[0]
        celulas.append(celula(linha, coluna))
        itens.append("%s `%s` (número %s%s)" % (
            celula(linha, coluna), mascarar_formula(aba.formulas[(linha, coluna)], 60),
            ", ".join(sorted(set(numeros))[:3]),
            "; mesma coluna em %d células" % len(lista) if len(lista) > 1 else ""))
    achados.adicionar(
        "Médio", "d) Premissa escondida dentro de fórmula", aba.nome, celulas[:limite],
        "%d colunas com números fixos dentro de fórmulas. Exemplos: %s" % (
            len(por_coluna), "; ".join(itens[:min(limite, 6)])),
        "Levar cada número para uma célula de premissa rotulada (aba Premissas ou bloco de "
        "entrada, em amarelo) e referenciar essa célula na fórmula.",
        chave=("d", tuple(itens[:6])))


def verificar_iferror(aba, achados, limite):
    """e) IFERROR que devolve 0 ou "" envolvendo divisão ou busca."""
    por_coluna = collections.OrderedDict()
    for (linha, coluna), f in sorted(aba.formulas.items(), key=lambda x: (x[0][1], x[0][0])):
        if "IFERROR" not in f.upper():
            continue
        for argumentos in _argumentos_de(f, "IFERROR"):
            if len(argumentos) < 2:
                valor_erro = '""'
            else:
                valor_erro = argumentos[1].replace(" ", "")
            if valor_erro not in ("0", '""', "0.0"):
                continue
            primeiro = RE_STRING.sub('""', argumentos[0])
            tem_divisao = "/" in primeiro
            tem_busca = any(b + "(" in primeiro.upper().replace(" ", "") for b in BUSCAS)
            if tem_divisao or tem_busca:
                por_coluna.setdefault(coluna, []).append((linha, valor_erro,
                                                           "divisão" if tem_divisao else "busca"))
                break
    if not por_coluna:
        return
    total = sum(len(v) for v in por_coluna.values())
    exemplos = []
    for coluna, lista in list(por_coluna.items())[:6]:
        linha, valor_erro, tipo = lista[0]
        exemplos.append("%s `%s`" % (celula(linha, coluna),
                                     mascarar_formula(aba.formulas[(linha, coluna)], 50)))
    zeros = sum(1 for v in por_coluna.values() for _, ve, _ in v if ve.startswith("0"))
    gravidade = "Médio"
    achados.adicionar(
        gravidade, "e) IFERROR escondendo erro", aba.nome,
        [celula(l[0][0], c) for c, l in list(por_coluna.items())[:limite]],
        "%d fórmulas em %d colunas devolvem %s quando dá erro numa divisão ou busca "
        "(%d devolvem zero). Exemplos: %s" % (
            total, len(por_coluna), '0 ou ""', zeros, "; ".join(exemplos)),
        "Tratar só o caso esperado: IF(divisor=0,\"\",numerador/divisor) para divisão e "
        "IFNA(busca,\"não encontrado\") para busca. Devolver zero esconde referência quebrada "
        "e puxa médias para baixo.",
        chave=("e", total, len(por_coluna)))


def verificar_vlookup(aba, achados, limite):
    """f) VLOOKUP sem quarto argumento ou com índice de coluna alto."""
    sem_quarto, indice_alto = [], []
    for (linha, coluna), f in sorted(aba.formulas.items()):
        if "LOOKUP" not in f.upper():
            continue
        for nome in ("VLOOKUP", "HLOOKUP"):
            for argumentos in _argumentos_de(f, nome):
                if len(argumentos) == 3:
                    sem_quarto.append((linha, coluna))
                if len(argumentos) >= 3 and re.fullmatch(r"\d+", argumentos[2]) \
                        and int(argumentos[2]) >= 5:
                    indice_alto.append((linha, coluna, argumentos[2]))
    if sem_quarto:
        cel = [celula(l, c) for l, c in sem_quarto]
        l, c = sem_quarto[0]
        achados.adicionar(
            "Alto", "f) Busca sem correspondência exata", aba.nome, cel[:limite],
            "%d buscas sem o quarto argumento (padrão é correspondência aproximada): ex. %s `%s`."
            % (len(cel), cel[0], mascarar_formula(aba.formulas[(l, c)], 70)),
            "Acrescentar FALSE como quarto argumento ou trocar por XLOOKUP.",
            chave=("f1", len(cel)))
    if indice_alto:
        cel = [celula(l, c) for l, c, _ in indice_alto]
        l, c, n = indice_alto[0]
        achados.adicionar(
            "Médio", "f) Busca frágil por número de coluna", aba.nome, cel[:limite],
            "%d buscas usam índice de coluna fixo alto (ex.: %s `%s`, coluna %s). Inserir ou "
            "remover uma coluna na origem muda o resultado sem aviso." % (
                len(cel), cel[0], mascarar_formula(aba.formulas[(l, c)], 70), n),
            "Trocar por XLOOKUP(chave, coluna_chave, coluna_resultado) ou INDEX/MATCH "
            "com MATCH sobre o cabeçalho.",
            chave=("f2", len(cel)))


def verificar_mescladas(aba, est, achados, limite):
    """g) células mescladas dentro de área com dados."""
    if not aba.mescladas:
        return
    problemas = []
    for intervalo in aba.mescladas:
        m = re.match(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", intervalo)
        if not m:
            continue
        c1, l1, c2, l2 = indice_coluna(m.group(1)), int(m.group(2)), indice_coluna(m.group(3)), int(m.group(4))
        if l1 <= 2 and (est.linha_cabecalho is None or l1 < est.linha_cabecalho):
            continue  # título no topo
        acima = any(aba.preenchida(l1 - 1, c) for c in range(c1, c2 + 1)) if l1 > 1 else False
        abaixo = any(aba.preenchida(l2 + 1, c) for c in range(c1, c2 + 1))
        dentro_tabela = est.linha_cabecalho is not None and \
            est.linha_cabecalho <= l1 <= (est.ultima_dado or 0) + 1 and \
            any(c in est.colunas for c in range(c1, c2 + 1))
        if (acima and abaixo) or dentro_tabela:
            problemas.append(intervalo)
    if problemas:
        achados.adicionar(
            "Baixo", "g) Células mescladas na área de dados", aba.nome, problemas[:limite],
            "%d intervalos mesclados entre dados: %s." % (len(problemas), _lista_celulas(problemas, 8)),
            "Desfazer a mesclagem e usar 'Centralizar na seleção' ou uma linha de título "
            "acima da tabela; mesclas quebram ordenação, filtros e fórmulas de matriz.",
            chave=("g", tuple(problemas)))


def verificar_numeros_como_texto(aba, achados, limite):
    """h) números gravados como texto."""
    por_coluna = collections.OrderedDict()
    for (linha, coluna), v in sorted(aba.constantes.items(), key=lambda x: (x[0][1], x[0][0])):
        if isinstance(v, str) and RE_NUMERO_COMO_TEXTO.match(v):
            por_coluna.setdefault(coluna, []).append((linha, v))
    if not por_coluna:
        return
    total = sum(len(v) for v in por_coluna.values())
    exemplos = []
    for coluna, lista in list(por_coluna.items())[:8]:
        exemplos.append("coluna %s: %d (ex.: %s \"%s\")" % (
            letra(coluna), len(lista), celula(lista[0][0], coluna), mascarar(lista[0][1], 40)))
    achados.adicionar(
        "Alto", "h) Números gravados como texto", aba.nome,
        [celula(l[0][0], c) for c, l in list(por_coluna.items())[:limite]],
        "%d células com número em formato de texto. %s" % (total, "; ".join(exemplos)),
        "Gravar o número puro e aplicar formato de moeda ou porcentagem (Formatar > Número). "
        "Para converter o que já existe: VALUE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2,\"R$\",\"\"),"
        "\".\",\"\"),\",\",\".\")) numa coluna auxiliar, ou Dados > Limpeza de dados. Texto não "
        "entra em SUM, médias nem gráficos.",
        chave=("h", total))


def verificar_volateis(aba, achados, limite):
    """i) funções voláteis."""
    contagem = collections.Counter()
    exemplos = {}
    for (linha, coluna), f in sorted(aba.formulas.items()):
        for nome in funcoes_usadas(f):
            if nome in VOLATEIS:
                contagem[nome] += 1
                exemplos.setdefault(nome, celula(linha, coluna))
    if contagem:
        achados.adicionar(
            "Baixo", "i) Funções voláteis", aba.nome, list(exemplos.values())[:limite],
            "Uso: %s (primeira ocorrência: %s)." % (
                ", ".join("%s %d" % (k, n) for k, n in contagem.most_common()),
                ", ".join("%s em %s" % (k, v) for k, v in exemplos.items())),
            "Recalculam a cada edição (NOW, RAND) ou dia (TODAY); INDIRECT e OFFSET quebram o "
            "rastreio de dependências. Use TODAY numa única célula de controle referenciada pelo "
            "resto, e INDEX no lugar de OFFSET/INDIRECT quando possível.",
            chave=("i", tuple(sorted(contagem.items()))))


def verificar_intervalos_de_soma(aba, est, achados, limite):
    """j) soma ou média com intervalo fechado que não cobre todas as linhas de dados,
    e intervalos desalinhados na mesma linha de total."""
    if est.linha_cabecalho is None:
        return
    ultima_chave = est.ultima_linha_com_chave() or est.ultima_dado
    por_linha = collections.defaultdict(list)  # linha -> [(coluna, inicio, fim, funcao)]
    for (linha, coluna), f in aba.formulas.items():
        if est.eh_linha_de_dados(linha) and not est.linhas_total:
            continue
        if linha <= (est.ultima_dado or 0):
            continue
        sem_textos = RE_STRING.sub('""', f)
        for m in RE_INTERVALO_VERTICAL.finditer(sem_textos):
            c1, l1, c2, l2 = indice_coluna(m.group(1)), int(m.group(2)), indice_coluna(m.group(3)), int(m.group(4))
            if c1 != c2 or l2 - l1 < 3:
                continue
            antes = sem_textos[:m.start()].upper()
            funcao = re.findall(r"([A-Z_.]+)\s*\($", antes.rstrip())
            nome = funcao[-1] if funcao else ""
            if nome not in AGREGACOES and nome not in MEDIAS:
                continue
            por_linha[linha].append((coluna, c1, l1, l2, nome))
    for linha, itens in sorted(por_linha.items()):
        curtos, tardios = [], []
        for coluna, c_alvo, l1, l2, nome in itens:
            # última linha com número digitado ou calculado diferente de zero na coluna alvo
            ultima_valor = None
            for l in range(est.primeira_dado, (est.ultima_dado or 0) + 1):
                v = aba.valor(l, c_alvo)
                if isinstance(v, (int, float)) and not isinstance(v, bool) and v != 0 and \
                        ((l, c_alvo) in aba.constantes or (l, c_alvo) in aba.formulas):
                    ultima_valor = l
            esperado_fim = max(x for x in (ultima_chave, ultima_valor) if x is not None) \
                if (ultima_chave or ultima_valor) else None
            if esperado_fim and l2 < esperado_fim:
                curtos.append((coluna, c_alvo, l1, l2, nome, esperado_fim))
            if l1 > est.primeira_dado + 1 and l1 <= (est.ultima_dado or 0):
                tardios.append((coluna, c_alvo, l1, l2, nome))
        if curtos:
            cel = [celula(linha, c) for c, *_ in curtos]
            c, c_alvo, l1, l2, nome, fim = curtos[0]
            achados.adicionar(
                "Crítico", "j) Intervalo de soma não cobre todas as linhas", aba.nome, cel[:limite],
                "Linha %d: %d fórmulas de agregação terminam antes da última linha de dados (ex.: "
                "%s `%s` termina na linha %d, mas há dados até a linha %d%s)." % (
                    linha, len(curtos), cel[0], mascarar_formula(aba.formulas[(linha, c)], 50),
                    l2, fim, (", %s%d" % (letra(est.coluna_chave), fim)) if fim == ultima_chave else ""),
                "Estender os intervalos até a última linha de dados (%d) ou, melhor, usar intervalo "
                "aberto ou de Tabela que cresce sozinho (ex.: SUM(%s%d:%s) com a linha de total "
                "acima dos dados ou em outra aba)." % (fim, letra(c_alvo), est.primeira_dado, letra(c_alvo)),
                chave=("j1", tuple(cel), l2, fim))
        if tardios:
            cel = [celula(linha, c) for c, *_ in tardios]
            c, c_alvo, l1, l2, nome = tardios[0]
            achados.adicionar(
                "Crítico", "j) Intervalo começa depois do início dos dados", aba.nome, cel[:limite],
                "Linha %d: %d fórmulas começam na linha %d, mas os dados começam na linha %d "
                "(ex.: %s `%s`)." % (linha, len(tardios), l1, est.primeira_dado, cel[0],
                                     mascarar_formula(aba.formulas[(linha, c)], 50)),
                "Começar o intervalo na primeira linha de dados (%d)." % est.primeira_dado,
                chave=("j2", tuple(cel), l1))
        # Desalinhamento entre somas da mesma linha
        if len(itens) >= 4:
            fins = collections.Counter(l2 for _, _, _, l2, _ in itens)
            fim_maj, qtd = fins.most_common(1)[0]
            if qtd < len(itens) and qtd >= 0.6 * len(itens):
                diferentes = [(c, l2) for c, _, _, l2, _ in itens if l2 != fim_maj]
                cel = [celula(linha, c) for c, _ in sorted(diferentes)]
                achados.adicionar(
                    "Alto", "j) Intervalos desalinhados na mesma linha de total", aba.nome,
                    cel[:limite],
                    "Linha %d: %d agregações terminam na linha %d, mas %s terminam em %s." % (
                        linha, qtd, fim_maj, _lista_celulas(cel, 8),
                        ", ".join(sorted({str(l2) for _, l2 in diferentes}))),
                    "Padronizar todos os intervalos da linha de total para o mesmo início e fim.",
                    chave=("j3", tuple(cel), fim_maj))


def verificar_vazias(aba, est, achados, limite):
    """l) linhas totalmente vazias no meio da região de dados."""
    if est.linha_cabecalho is None or not est.ultima_dado:
        return
    preenchidas = [l for l in range(est.primeira_dado, est.ultima_dado + 1)
                   if any(aba.preenchida(l, c) for c in est.colunas)]
    if len(preenchidas) < 3:
        return
    vazias = [l for l in range(preenchidas[0], preenchidas[-1] + 1)
              if not any(aba.preenchida(l, c) for c in est.colunas)]
    if vazias:
        lista = ["linha %d" % l for l in vazias]
        achados.adicionar(
            "Baixo", "l) Linhas vazias no meio dos dados", aba.nome, lista[:limite],
            "%d linhas totalmente vazias entre a linha %d e a linha %d: %s." % (
                len(vazias), preenchidas[0], preenchidas[-1], _lista_celulas(lista, 8)),
            "Remover as linhas vazias; elas quebram filtros, tabelas dinâmicas e a detecção "
            "automática de intervalo.",
            chave=("l", tuple(vazias)))


def verificar_media_de_razoes(aba, est, formas, achados, limite):
    """m) média de razões na linha de total ou de resumo."""
    if est.linha_cabecalho is None:
        return
    inicio_resumo = est.linhas_resumo_a_partir or ((est.ultima_dado or 0) + 1)
    encontrados = []
    for (linha, coluna), f in sorted(aba.formulas.items()):
        if linha < inicio_resumo:
            continue
        nomes = funcoes_usadas(f)
        if not any(n in MEDIAS for n in nomes):
            continue
        if not _eh_agregacao_da_propria_coluna(f, coluna):
            continue
        cabecalho = est.cabecalhos.get(coluna, "")
        dados = [aba.formulas[(l, coluna)] for l in range(est.primeira_dado, (est.ultima_dado or 0) + 1)
                 if (l, coluna) in aba.formulas]
        coluna_de_razao = bool(dados) and \
            sum(1 for d in dados if "/" in RE_STRING.sub('""', d)) >= 0.6 * len(dados)
        if coluna_de_razao or RE_COLUNA_TAXA.search(cabecalho):
            encontrados.append((linha, coluna, cabecalho))
    if encontrados:
        cel = [celula(l, c) for l, c, _ in encontrados]
        exemplos = "; ".join("%s (%s) `%s`" % (celula(l, c), mascarar(h, 30),
                                                mascarar_formula(aba.formulas[(l, c)], 45))
                             for l, c, h in encontrados[:6])
        achados.adicionar(
            "Alto", "m) Média de razões", aba.nome, cel[:limite],
            "%d indicadores de taxa ou custo unitário calculados como média (ou mediana) dos "
            "valores diários: %s." % (len(encontrados), exemplos),
            "Calcular a razão dos totais (ex.: retorno = (receita total − investimento total) ÷ "
            "investimento total; custo por aquisição = investimento total ÷ vendas totais). Média "
            "de razões dá o mesmo peso a um dia com 1 venda e a um dia com 100.",
            chave=("m", tuple(cel)))


def verificar_referencia_vazia(aba, est, formas, achados, limite):
    """n) fórmula avulsa (não repetida na coluna) que aponta para célula vazia da mesma aba."""
    encontrados = []
    # Fórmulas "de modelo" (mesma forma relativa repetida na coluna) esperam dados que
    # ainda vão ser digitados; só as fórmulas avulsas (totais, painéis, simuladores) contam.
    repeticoes = collections.Counter((c, forma_sem_parenteses(f)) for (l, c), (f, _, _) in formas.items())
    for (linha, coluna), (forma, _, refs) in sorted(formas.items(), key=lambda x: (x[0][1], x[0][0])):
        if repeticoes[(coluna, forma_sem_parenteses(forma))] >= 5:
            continue
        formula_texto = aba.formulas[(linha, coluna)]
        sem_textos = RE_STRING.sub('""', formula_texto)
        if "!" in sem_textos:
            # referências a outras abas não são resolvidas aqui; ignora as que têm prefixo
            pass
        vazias = []
        for m in re.finditer(r"(?<![A-Za-z0-9_.$!:'])\$?([A-Z]{1,3})\$?(\d+)(?![A-Za-z0-9_(!:])",
                             RE_ABA_ASPAS.sub("''", sem_textos)):
            alvo = (int(m.group(2)), indice_coluna(m.group(1)))
            if alvo == (linha, coluna):
                continue
            if alvo[0] == linha and est.linha_cabecalho is not None and est.eh_linha_de_dados(linha):
                continue  # linha de dados ainda não preenchida
            if not aba.preenchida(*alvo):
                vazias.append(celula(*alvo))
        if vazias:
            encontrados.append((linha, coluna, vazias))
    if not encontrados:
        return
    exemplos = "; ".join("%s `%s` (vazia: %s)" % (
        celula(l, c), mascarar_formula(aba.formulas[(l, c)], 50), ", ".join(sorted(set(v))[:3]))
        for l, c, v in encontrados[:6])
    achados.adicionar(
        "Alto", "n) Fórmula aponta para célula vazia", aba.nome,
        [celula(l, c) for l, c, _ in encontrados][:limite],
        "%d fórmulas avulsas (totais, painéis, simuladores) usam células vazias (provável referência "
        "deslocada ou rótulo esperado no lugar errado): %s." % (len(encontrados), exemplos),
        "Conferir cada referência pelo rótulo da célula e apontar para o valor certo; se a "
        "célula deveria ser uma entrada, preenchê-la e marcá-la como entrada.",
        chave=("n", tuple(celula(l, c) for l, c, _ in encontrados[:10])))


def verificar_mes_da_aba(aba, est, achados, limite):
    """k2) aba com mês e ano no nome mas datas de outro período."""
    m = RE_ABA_MES.search(aba.nome)
    if not m or est.linha_cabecalho is None or est.coluna_chave is None:
        return
    ano_nome = int(m.group(2))
    if ano_nome < 100:
        ano_nome += 2000
    datas = [aba.constantes[(l, est.coluna_chave)]
             for l in range(est.primeira_dado, (est.ultima_dado or 0) + 1)
             if isinstance(aba.constantes.get((l, est.coluna_chave)), (datetime.date, datetime.datetime))]
    if len(datas) < 5:
        return
    anos = collections.Counter(d.year for d in datas)
    ano_maj, qtd = anos.most_common(1)[0]
    if ano_maj != ano_nome and qtd >= 0.6 * len(datas):
        achados.adicionar(
            "Alto", "k2) Datas não batem com o nome da aba", aba.nome,
            [celula(est.primeira_dado, est.coluna_chave)],
            "O nome da aba indica %d, mas %d de %d datas da coluna %s são de %d (ex.: %s = %s)." % (
                ano_nome, qtd, len(datas), letra(est.coluna_chave), ano_maj,
                celula(est.primeira_dado, est.coluna_chave), _numero(datas[0])),
            "Corrigir as datas ou o nome da aba; com uma aba por mês, a data errada some de "
            "qualquer consolidação por período.",
            chave=("k2", aba.nome))


def verificar_estrutura_livro(abas, estruturas, achados, limite):
    """k) tabela larga demais e padrão uma aba por mês."""
    largas = []
    for aba in abas:
        colunas_usadas = {c for (_, c) in list(aba.constantes) + list(aba.formulas)}
        if len(colunas_usadas) > 30:
            largas.append("%s (%d colunas)" % (aba.nome, len(colunas_usadas)))
    if largas:
        achados.adicionar(
            "Médio", "k) Tabela larga demais", None, [],
            "%d abas com mais de 30 colunas usadas: %s." % (len(largas), _lista_celulas(largas, 8)),
            "Separar entradas (aba de lançamentos em formato longo: data, métrica, valor) de "
            "cálculos e apresentação; mais de 30 colunas impede leitura sem rolagem e esconde erros.")
    mensais = [a.nome for a in abas if RE_ABA_MES.search(a.nome)]
    if len(mensais) >= 2:
        achados.adicionar(
            "Médio", "k) Uma aba por mês", None, [],
            "%d abas com mês e ano no nome: %s." % (len(mensais), _lista_celulas(mensais, 10)),
            "Manter uma única aba de lançamentos com a coluna de data e filtrar o mês no painel "
            "(QUERY, FILTER ou tabela dinâmica). Cada cópia mensal replica os erros de fórmula e "
            "obriga a corrigir dez vezes.")


# ---------------------------------------------------------------------------
# Relatório
# ---------------------------------------------------------------------------

def calcular_nota(achados):
    por_verificacao = collections.defaultdict(lambda: collections.Counter())
    for a in achados:
        por_verificacao[a["verificacao"].split(")")[0]][a["gravidade"]] += 1
    penalidade = 0
    for _, contagem in por_verificacao.items():
        for gravidade, qtd in contagem.items():
            penalidade += min(TETO_POR_VERIFICACAO[gravidade], PESO[gravidade] * qtd)
    return max(0, 100 - penalidade)


def auditar(caminho, limite_exemplos=15, limite_por_verificacao=15):
    abas = ler_planilha(caminho)
    estruturas = {}
    achados = Achados(limite_exemplos)
    for aba in abas:
        est = Estrutura(aba)
        estruturas[aba.nome] = est
        formas = _formas_da_aba(aba)
        inicio = len(achados.lista)
        verificar_erros(aba, achados, limite_exemplos)
        verificar_consistencia_coluna(aba, est, formas, achados, limite_exemplos)
        verificar_irmas(aba, est, formas, achados, limite_exemplos)
        verificar_total_contra_dados(aba, est, formas, achados, limite_exemplos)
        verificar_formula_parcial(aba, est, formas, achados, limite_exemplos)
        verificar_linha_total(aba, est, achados, limite_exemplos)
        verificar_constantes(aba, est, achados, limite_exemplos)
        verificar_iferror(aba, achados, limite_exemplos)
        verificar_vlookup(aba, achados, limite_exemplos)
        verificar_mescladas(aba, est, achados, limite_exemplos)
        verificar_numeros_como_texto(aba, achados, limite_exemplos)
        verificar_volateis(aba, achados, limite_exemplos)
        verificar_intervalos_de_soma(aba, est, achados, limite_exemplos)
        verificar_vazias(aba, est, achados, limite_exemplos)
        verificar_media_de_razoes(aba, est, formas, achados, limite_exemplos)
        verificar_referencia_vazia(aba, est, formas, achados, limite_exemplos)
        verificar_mes_da_aba(aba, est, achados, limite_exemplos)
        # limite de achados por verificação por aba
        novos = achados.lista[inicio:]
        contagem = collections.Counter()
        mantidos = []
        for a in novos:
            contagem[a["verificacao"]] += 1
            if contagem[a["verificacao"]] <= limite_por_verificacao:
                mantidos.append(a)
        omitidos = len(novos) - len(mantidos)
        achados.lista[inicio:] = mantidos
        if omitidos:
            achados.adicionar("Baixo", "Limite de exemplos", aba.nome, [],
                              "%d achados adicionais omitidos nesta aba (limite de %d por "
                              "verificação)." % (omitidos, limite_por_verificacao),
                              "Rodar de novo com --exemplos maior para ver todos.")
    verificar_estrutura_livro(abas, estruturas, achados, limite_exemplos)
    achados.mesclar_entre_abas()
    ordem = {g: i for i, g in enumerate(GRAVIDADES)}
    ordem_abas = {a.nome: i for i, a in enumerate(abas)}
    lista = sorted(achados.lista, key=lambda a: (
        ordem[a["gravidade"]], ordem_abas.get(a["abas"][0], -1) if a["abas"] else -1,
        a["verificacao"]))
    nota = calcular_nota([a for a in lista if a["verificacao"] != "Limite de exemplos"])
    contagem = collections.Counter(a["gravidade"] for a in lista
                                   if a["verificacao"] != "Limite de exemplos")
    resumo_abas = []
    for aba in abas:
        est = estruturas[aba.nome]
        resumo_abas.append({
            "aba": aba.nome, "oculta": aba.oculta, "formulas": len(aba.formulas),
            "linhas": aba.max_linha, "colunas": aba.max_coluna,
            "cabecalho": est.linha_cabecalho,
            "dados": [est.primeira_dado, est.ultima_dado] if est.linha_cabecalho else None,
            "linhas_de_total": est.linhas_total,
        })
    for a in lista:
        a.pop("chave", None)
    return {
        "arquivo": os.path.basename(caminho),
        "nota": nota,
        "contagem": {g: contagem.get(g, 0) for g in GRAVIDADES},
        "abas": resumo_abas,
        "achados": lista,
    }


def _locais(achado, limite=12):
    if not achado["abas"]:
        return "planilha inteira"
    abas = achado["abas"]
    celulas = achado["celulas"]
    if len(abas) == 1:
        return "**%s**: %s" % (abas[0], _lista_celulas(celulas, limite) if celulas else "aba inteira")
    return "**%d abas** (%s): %s" % (len(abas), _lista_celulas(abas, 6),
                                     _lista_celulas(celulas, limite) if celulas else "aba inteira")


def gerar_markdown(resultado):
    linhas = []
    linhas.append("# Auditoria da planilha: %s" % resultado["arquivo"])
    linhas.append("")
    c = resultado["contagem"]
    linhas.append("**Nota: %d de 100.** Crítico: %d. Alto: %d. Médio: %d. Baixo: %d." % (
        resultado["nota"], c["Crítico"], c["Alto"], c["Médio"], c["Baixo"]))
    linhas.append("")
    linhas.append("Nota calculada a partir de 100, descontando por achado (Crítico 12, Alto 6, "
                  "Médio 2, Baixo 1, com teto por tipo de verificação). Achados repetidos em "
                  "várias abas aparecem uma vez, com a lista de abas. Valores de texto pessoais "
                  "foram mascarados.")
    linhas.append("")
    linhas.append("## Abas lidas")
    linhas.append("")
    linhas.append("| Aba | Fórmulas | Linhas × colunas | Cabeçalho | Região de dados | Total |")
    linhas.append("|---|---|---|---|---|---|")
    for a in resultado["abas"]:
        linhas.append("| %s%s | %d | %d × %d | %s | %s | %s |" % (
            mascarar(a["aba"], 60), " (oculta)" if a["oculta"] else "", a["formulas"],
            a["linhas"], a["colunas"], a["cabecalho"] or "–",
            ("%d a %d" % tuple(a["dados"])) if a["dados"] else "–",
            ", ".join(str(x) for x in a["linhas_de_total"]) or "–"))
    linhas.append("")
    for gravidade in GRAVIDADES:
        do_nivel = [x for x in resultado["achados"] if x["gravidade"] == gravidade]
        if not do_nivel:
            continue
        linhas.append("## %s (%d)" % (gravidade, len(do_nivel)))
        linhas.append("")
        for n, achado in enumerate(do_nivel, 1):
            linhas.append("### %s.%d %s" % (gravidade[0], n, achado["verificacao"]))
            linhas.append("")
            linhas.append("- **Onde:** " + _locais(achado))
            linhas.append("- **Evidência:** " + achado["evidencia"])
            linhas.append("- **Correção sugerida:** " + achado["correcao"])
            linhas.append("")
    if not resultado["achados"]:
        linhas.append("Nenhum problema encontrado pelas verificações automáticas.")
    return "\n".join(linhas) + "\n"


def main(argv=None):
    analisador = argparse.ArgumentParser(
        description="Audita um .xlsx (exportado do Google Planilhas) e gera relatório em "
                    "Markdown com problemas por gravidade. Somente leitura.",
        epilog="Exemplo: python3 auditar_planilha.py planilha.xlsx --saida relatorio.md",
    )
    analisador.add_argument("arquivo", help="Caminho do arquivo .xlsx.")
    analisador.add_argument("--saida", help="Grava o relatório neste caminho em vez de imprimir.")
    analisador.add_argument("--json", action="store_true", help="Saída em JSON em vez de Markdown.")
    analisador.add_argument("--exemplos", type=int, default=15,
                            help="Limite de células de exemplo e de achados por verificação por "
                                 "aba (padrão 15).")
    argumentos = analisador.parse_args(argv)
    if not os.path.exists(argumentos.arquivo):
        print("Erro: arquivo não encontrado: " + argumentos.arquivo, file=sys.stderr)
        return 2
    resultado = auditar(argumentos.arquivo, argumentos.exemplos, argumentos.exemplos)
    if argumentos.json:
        texto = json.dumps(resultado, ensure_ascii=False, indent=2, default=str)
    else:
        texto = gerar_markdown(resultado)
    if argumentos.saida:
        pasta = os.path.dirname(os.path.abspath(argumentos.saida))
        os.makedirs(pasta, exist_ok=True)
        with open(argumentos.saida, "w", encoding="utf-8") as arquivo:
            arquivo.write(texto)
        print("Relatório gravado em %s (nota %d de 100; Crítico %d, Alto %d, Médio %d, Baixo %d)."
              % (os.path.abspath(argumentos.saida), resultado["nota"],
                 resultado["contagem"]["Crítico"], resultado["contagem"]["Alto"],
                 resultado["contagem"]["Médio"], resultado["contagem"]["Baixo"]))
    else:
        print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
