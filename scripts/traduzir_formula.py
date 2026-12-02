#!/usr/bin/env python3
"""
traduzir_formula.py: converte fórmulas do Google Planilhas entre três formatos.

Formatos aceitos em --de e --para:

  ingles                  Nomes em inglês, vírgula entre argumentos, ponto decimal,
                          matriz literal {1,2;3,4}. É o formato gravado dentro de
                          arquivo .xlsx e o usado por Apps Script em planilha en_US.
  ingles-ponto-e-virgula  Nomes em inglês com a sintaxe da localidade Brasil:
                          ponto e vírgula entre argumentos, vírgula decimal,
                          matriz literal {1\\2;3\\4}. É o formato que Apps Script
                          (setFormula) e a Sheets API aceitam numa planilha Brasil.
  portugues               O que o usuário brasileiro vê e digita: nomes traduzidos
                          (SOMA, SE, PROCV, SEERRO...), ponto e vírgula entre
                          argumentos, vírgula decimal e barra invertida entre
                          colunas de matriz literal.

Regras do tradutor:
  - nada dentro de texto entre aspas duplas é alterado (inclusive a consulta de
    QUERY, que continua com ponto decimal e vírgulas);
  - nomes de abas entre aspas simples e referências (A1, $B$2, Aba!A:A, Tabela[Coluna])
    nunca são traduzidos;
  - só é traduzido um identificador seguido de "(" (função) ou os literais TRUE/FALSE;
  - a tabela de equivalência vem da seção 2 de
    references/funcoes-localidade-e-armadilhas.md (colunas Inglês e Português do Brasil).

Uso:
  python3 traduzir_formula.py --de ingles --para portugues '=IFERROR(VLOOKUP(A2,Base!A:C,3,FALSE),"")'
  python3 traduzir_formula.py --de ingles --para ingles-ponto-e-virgula '=SUM(A1:A10,0.5)'
  python3 traduzir_formula.py --de portugues --para ingles '=SEERRO(PROCV(A2;Base!A:C;3;FALSO);"")'
  python3 traduzir_formula.py --de portugues --para ingles --json '=SOMA(1;2)'

Saída: a fórmula convertida na primeira linha e, depois, os avisos (funções
desconhecidas, nomes com divergência na documentação oficial, funções que não
existem no Google Planilhas).
"""

import argparse
import json
import os
import re
import sys

FORMATOS = ("ingles", "ingles-ponto-e-virgula", "portugues")

CAMINHO_TABELA_PADRAO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "references", "funcoes-localidade-e-armadilhas.md",
)

# Sobreposições pedidas para a skill (a lista oficial em português diverge do
# artigo de ajuda de cada função nesses nomes).
SOBREPOSICOES_INGLES_PARA_PORTUGUES = {
    "SUMIFS": "SOMASES",
    "COUNTIFS": "CONT.SES",
    "AVERAGEIFS": "MÉDIASES",
    "MAP": "MAP",
}
NOMES_COM_DIVERGENCIA = {"SUMIFS", "COUNTIFS", "AVERAGEIFS"}

# Nomes alternativos aceitos na entrada em português.
APELIDOS_PORTUGUES = {
    "MAPEAR": "MAP",
    "SOMASES": "SUMIFS",
    "CONT.SES": "COUNTIFS",
    "COUNT.SES": "COUNTIFS",
    "MÉDIASES": "AVERAGEIFS",
    "ARRUMAR.ESPAÇOS": "TRIM",
}

# Funções que existem no Google Planilhas com o mesmo nome nas duas línguas e
# que não aparecem na tabela resumida (evita avisos desnecessários).
FUNCOES_SEM_TRADUCAO = {
    "ARRAY_CONSTRAIN", "XMATCH", "COUNTUNIQUEIFS", "WRAPCOLS", "RANDARRAY",
    "MMULT", "FREQUENCY", "GETPIVOTDATA", "FORMULATEXT", "DETECTLANGUAGE",
    "IMPORTFEED", "ENCODEURL", "ISURL", "CELL", "TYPE", "ERROR.TYPE",
    "ADD", "MINUS", "MULTIPLY", "DIVIDE", "CONCAT", "EQ", "GT", "GTE", "LT",
    "LTE", "NE", "POW", "UMINUS", "UPLUS", "UNARY_PERCENT", "ISBETWEEN",
    "TO_DATE", "TO_DOLLARS", "TO_PERCENT", "TO_PURE_NUMBER", "TO_TEXT",
    "CONVERT", "MARGINOFERROR", "AVERAGE.WEIGHTED", "GEMINI", "XOR",
    "ISFORMULA", "ISLOGICAL", "ISREF", "ISERR", "ISNONTEXT", "ISODD", "ISEVEN",
    "N", "T", "NA", "ERROR", "DCOUNT", "DSUM", "DGET", "STDEV", "VAR",
    "COUNTUNIQUE", "SPLIT", "JOIN", "REGEXMATCH", "REGEXEXTRACT", "REGEXREPLACE",
}

# Funções do Excel que NÃO existem no Google Planilhas (lista oficial de 2026).
FUNCOES_INEXISTENTES = {
    "TEXTSPLIT", "TEXTBEFORE", "TEXTAFTER", "GROUPBY", "PIVOTBY", "TRIMRANGE",
    "PERCENTIF", "PERCENTOF", "SORTBY", "EXPAND", "REGEXTEST", "ISOMITTED",
    "VALUETOTEXT", "ARRAYTOTEXT", "AGGREGATE", "NUMBERVALUE", "STOCKHISTORY",
    "FILTERXML", "PROCX", "TAKE", "DROP",
}

# ---------------------------------------------------------------------------
# Tabela de equivalência
# ---------------------------------------------------------------------------

_cache_tabela = {}


def carregar_tabela(caminho=CAMINHO_TABELA_PADRAO):
    """Lê a seção 2 do arquivo de referência e devolve dois dicionários:
    inglês→português e português→inglês (chaves em maiúsculas)."""
    caminho = os.path.abspath(caminho)
    if caminho in _cache_tabela:
        return _cache_tabela[caminho]
    if not os.path.exists(caminho):
        raise FileNotFoundError(
            "Não encontrei a tabela de equivalência em " + caminho +
            ". Informe o caminho com --tabela.")
    ingles_para_portugues = {}
    dentro_da_secao = False
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            if linha.startswith("## 2."):
                dentro_da_secao = True
                continue
            if dentro_da_secao and linha.startswith("## ") and not linha.startswith("## 2."):
                break
            if not dentro_da_secao or not linha.startswith("|"):
                continue
            celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
            if len(celulas) < 3 or not celulas[0].isdigit():
                continue
            ingles = celulas[1].strip("` ").upper()
            portugues = celulas[2].strip("` ").upper()
            if ingles and portugues:
                ingles_para_portugues[ingles] = portugues
    if not ingles_para_portugues:
        raise ValueError("A seção 2 da tabela de equivalência veio vazia: " + caminho)
    ingles_para_portugues.update(SOBREPOSICOES_INGLES_PARA_PORTUGUES)
    portugues_para_ingles = {}
    for ingles, portugues in ingles_para_portugues.items():
        portugues_para_ingles.setdefault(portugues, ingles)
    for apelido, ingles in APELIDOS_PORTUGUES.items():
        portugues_para_ingles.setdefault(apelido, ingles)
    _cache_tabela[caminho] = (ingles_para_portugues, portugues_para_ingles)
    return _cache_tabela[caminho]


# ---------------------------------------------------------------------------
# Tokenizador
# ---------------------------------------------------------------------------

_LETRA_INICIAL = r"A-Za-z_$À-ÖØ-öø-ÿ"
_LETRA_SEGUINTE = r"A-Za-z0-9_.$À-ÖØ-öø-ÿ"
_RE_IDENTIFICADOR = re.compile("[" + _LETRA_INICIAL + "][" + _LETRA_SEGUINTE + "]*")
_RE_NUMERO_PONTO = re.compile(r"(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?")
_RE_NUMERO_VIRGULA = re.compile(r"\d+(?:,\d+)?(?:[eE][+-]?\d+)?")
_RE_ESPACO = re.compile(r"\s+")


def _usa_virgula_decimal(formato):
    return formato in ("ingles-ponto-e-virgula", "portugues")


def tokenizar(formula, formato):
    """Divide a fórmula em tokens (tipo, texto). Tipos: texto, aba, estrutura,
    numero, identificador, abre, fecha, abre_matriz, fecha_matriz,
    separador_argumento, separador_coluna, separador_linha, espaco, outro."""
    tokens = []
    i = 0
    n = len(formula)
    pilha = []  # "(" ou "{"
    re_numero = _RE_NUMERO_VIRGULA if _usa_virgula_decimal(formato) else _RE_NUMERO_PONTO
    while i < n:
        c = formula[i]
        if c == '"':
            j = i + 1
            while j < n:
                if formula[j] == '"':
                    if j + 1 < n and formula[j + 1] == '"':
                        j += 2
                        continue
                    break
                j += 1
            tokens.append(("texto", formula[i:j + 1]))
            i = j + 1
            continue
        if c == "'":
            j = i + 1
            while j < n:
                if formula[j] == "'":
                    if j + 1 < n and formula[j + 1] == "'":
                        j += 2
                        continue
                    break
                j += 1
            tokens.append(("aba", formula[i:j + 1]))
            i = j + 1
            continue
        if c == "[":
            profundidade = 0
            j = i
            while j < n:
                if formula[j] == "[":
                    profundidade += 1
                elif formula[j] == "]":
                    profundidade -= 1
                    if profundidade == 0:
                        break
                j += 1
            tokens.append(("estrutura", formula[i:j + 1]))
            i = j + 1
            continue
        m = _RE_ESPACO.match(formula, i)
        if m:
            tokens.append(("espaco", m.group()))
            i = m.end()
            continue
        if c.isdigit() or (c == "." and not _usa_virgula_decimal(formato)
                           and i + 1 < n and formula[i + 1].isdigit()):
            m = re_numero.match(formula, i)
            fim = m.end()
            # "1A" não é número: é parte de algo maior (raro); trata como identificador.
            if fim < n and re.match("[" + _LETRA_INICIAL + "]", formula[fim]) and \
                    not re.match(r"[eE]", formula[fim]):
                m2 = re.compile("[" + _LETRA_SEGUINTE + "]+").match(formula, i)
                tokens.append(("identificador", m2.group()))
                i = m2.end()
                continue
            tokens.append(("numero", m.group()))
            i = fim
            continue
        m = _RE_IDENTIFICADOR.match(formula, i)
        if m:
            tokens.append(("identificador", m.group()))
            i = m.end()
            continue
        topo = pilha[-1] if pilha else "("
        if c == "(":
            pilha.append("(")
            tokens.append(("abre", c))
        elif c == ")":
            if pilha:
                pilha.pop()
            tokens.append(("fecha", c))
        elif c == "{":
            pilha.append("{")
            tokens.append(("abre_matriz", c))
        elif c == "}":
            if pilha:
                pilha.pop()
            tokens.append(("fecha_matriz", c))
        elif c == ",":
            if formato == "ingles":
                tokens.append(("separador_coluna" if topo == "{" else "separador_argumento", c))
            else:
                # Vírgula solta em formato brasileiro: tratada como separador, com aviso.
                tokens.append(("separador_ambiguo", c))
        elif c == ";":
            tokens.append(("separador_linha" if topo == "{" else "separador_argumento", c))
        elif c == "\\":
            tokens.append(("separador_coluna", c))
        else:
            tokens.append(("outro", c))
        i += 1
    return tokens


def _proximo_significativo(tokens, indice):
    for k in range(indice + 1, len(tokens)):
        if tokens[k][0] != "espaco":
            return tokens[k]
    return (None, None)


def _anterior_significativo(tokens, indice):
    for k in range(indice - 1, -1, -1):
        if tokens[k][0] != "espaco":
            return tokens[k]
    return (None, None)


# ---------------------------------------------------------------------------
# Tradução
# ---------------------------------------------------------------------------

def traduzir(formula, de, para, caminho_tabela=CAMINHO_TABELA_PADRAO):
    """Converte a fórmula do formato `de` para o formato `para`.
    Devolve (formula_convertida, lista_de_avisos)."""
    if de not in FORMATOS or para not in FORMATOS:
        raise ValueError("Formato inválido. Use um destes: " + ", ".join(FORMATOS))
    ingles_para_portugues, portugues_para_ingles = carregar_tabela(caminho_tabela)
    tokens = tokenizar(formula, de)
    avisos = []
    vistos = set()

    def avisar(chave, texto):
        if chave not in vistos:
            vistos.add(chave)
            avisos.append(texto)

    saida = []
    destino_virgula_decimal = _usa_virgula_decimal(para)
    for indice, (tipo, texto) in enumerate(tokens):
        if tipo == "identificador":
            seguinte = _proximo_significativo(tokens, indice)
            anterior = _anterior_significativo(tokens, indice)
            eh_funcao = seguinte[0] == "abre"
            parte_de_referencia = seguinte[1] in ("!", ":") or anterior[1] in ("!", ":")
            nome = texto.upper()
            if parte_de_referencia:
                saida.append(texto)
                continue
            if not eh_funcao and nome not in ("TRUE", "FALSE", "VERDADEIRO", "FALSO"):
                saida.append(texto)
                continue
            # Passo 1: levar o nome ao inglês canônico.
            if de == "portugues":
                if nome in portugues_para_ingles:
                    canonico = portugues_para_ingles[nome]
                elif nome in ingles_para_portugues or nome in FUNCOES_SEM_TRADUCAO:
                    canonico = nome
                else:
                    canonico = nome
                    if eh_funcao and nome not in FUNCOES_INEXISTENTES:
                        avisar("desconhecida:" + nome,
                               "Função desconhecida em português: " + texto +
                               ". Mantida como está; confira o nome na lista oficial.")
            else:
                canonico = nome
                if nome in portugues_para_ingles and nome not in ingles_para_portugues \
                        and nome not in FUNCOES_SEM_TRADUCAO:
                    avisar("ptnoen:" + nome,
                           "O nome " + texto + " está em português, mas a origem foi declarada "
                           "como inglês. Num arquivo .xlsx ele vira #NAME?. Use --de portugues.")
            if canonico in FUNCOES_INEXISTENTES and eh_funcao:
                avisar("inexistente:" + canonico,
                       "A função " + canonico + " não existe no Google Planilhas "
                       "(é do Excel ou tem situação indeterminada). Substitua antes de usar.")
            # Passo 2: levar ao nome do destino.
            if para == "portugues":
                if canonico in ingles_para_portugues:
                    final = ingles_para_portugues[canonico]
                else:
                    final = canonico
                    if eh_funcao and canonico not in FUNCOES_SEM_TRADUCAO \
                            and canonico not in FUNCOES_INEXISTENTES \
                            and canonico not in portugues_para_ingles:
                        avisar("semtraducao:" + canonico,
                               "A função " + canonico + " não está na tabela de equivalência; "
                               "mantida em inglês. Confira se ela tem nome traduzido.")
                if canonico in NOMES_COM_DIVERGENCIA:
                    avisar("divergencia:" + canonico,
                           canonico + " foi traduzida como " + final + ": nome com divergência "
                           "na documentação oficial; se der erro, use o nome em inglês (" +
                           canonico + ").")
            else:
                final = canonico
            # Preserva a caixa original quando nada mudou.
            saida.append(texto if final == nome else final)
            continue
        if tipo == "numero":
            if texto[0] in ".,":
                texto = "0" + texto
            if destino_virgula_decimal:
                saida.append(texto.replace(".", ","))
            else:
                saida.append(texto.replace(",", "."))
            continue
        if tipo == "separador_argumento":
            saida.append(";" if para != "ingles" else ",")
            continue
        if tipo == "separador_coluna":
            saida.append("\\" if para != "ingles" else ",")
            continue
        if tipo == "separador_linha":
            saida.append(";")
            continue
        if tipo == "separador_ambiguo":
            avisar("ambiguo",
                   "Encontrei vírgula fora de número e de texto numa fórmula em formato "
                   "brasileiro; tratei como separador de argumentos. Confira o resultado.")
            saida.append(";" if para != "ingles" else ",")
            continue
        saida.append(texto)
    resultado = "".join(saida)
    return resultado, avisos


def main(argv=None):
    analisador = argparse.ArgumentParser(
        description="Converte fórmulas do Google Planilhas entre inglês com vírgula, "
                    "inglês com ponto e vírgula e português do Brasil.",
        epilog="Exemplo: python3 traduzir_formula.py --de ingles --para portugues "
               "'=IFERROR(VLOOKUP(A2,Base!A:C,3,FALSE),\"\")'",
    )
    analisador.add_argument("formula", help="A fórmula a converter (entre aspas simples no terminal).")
    analisador.add_argument("--de", required=True, choices=FORMATOS, help="Formato de origem.")
    analisador.add_argument("--para", required=True, choices=FORMATOS, help="Formato de destino.")
    analisador.add_argument("--tabela", default=CAMINHO_TABELA_PADRAO,
                            help="Caminho do arquivo de referência com a tabela de equivalência.")
    analisador.add_argument("--json", action="store_true", help="Saída em JSON.")
    argumentos = analisador.parse_args(argv)
    try:
        resultado, avisos = traduzir(argumentos.formula, argumentos.de, argumentos.para,
                                     argumentos.tabela)
    except (FileNotFoundError, ValueError) as erro:
        print("Erro: " + str(erro), file=sys.stderr)
        return 2
    if argumentos.json:
        print(json.dumps({"formula": resultado, "avisos": avisos}, ensure_ascii=False, indent=2))
    else:
        print(resultado)
        for aviso in avisos:
            print("Aviso: " + aviso)
    return 0


if __name__ == "__main__":
    sys.exit(main())
