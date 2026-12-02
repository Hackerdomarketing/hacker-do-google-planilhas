#!/usr/bin/env python3
"""
modelo_painel_seletor_de_periodo.py: monta o modelo de referência da skill para
"painel com seletor de período" sobre uma base diária de funil de vendas.

O painel responde, a partir de três listas suspensas (Ano, Mês, Comparar com):
  1. indicadores do período escolhido contra a comparação escolhida
     (ano anterior, período anterior, média dos anos anteriores ou nenhum);
  2. acumulado do ano até a mesma data, contra o ano anterior até a mesma data;
  3. mês a mês do ano escolhido contra o ano anterior;
  4. dia a dia do mês escolhido, com o mesmo dia do ano anterior;
  5. histórico de todos os anos (com ano corrente comparável);
  6. grade de faturamento mês por ano (todos os anos lado a lado).

Uso:
    python3 modelo_painel_seletor_de_periodo.py saida.xlsx [--dados-ficticios]
    python3 modelo_painel_seletor_de_periodo.py --help

--dados-ficticios  preenche a aba Base com dados de demonstração gerados por fórmula
                   (determinísticos, sem função aleatória), de 01/01/2024 a 05/10/2026.
                   Sem esta opção a Base fica vazia para o usuário colar os dados dele.

Depois de gerar: enviar ao Google Drive com conversão (conector create_file com
contentMimeType do .xlsx) e conferir com read_file_content que não há #NAME?, #REF!,
#ERROR!, #N/A, #VALUE! nem #DIV/0!.

Todas as fórmulas estão em inglês com vírgula, como exige o arquivo .xlsx.
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_planilha import (FORMATOS, PALETA, formula, garantir_linhas, preparar_para_drive, lista_suspensa, marcar_entrada,  # noqa: E402
                          nova_aba, nova_planilha, pixels_para_altura, pixels_para_largura,
                          salvar, titulo_de_aba, formatacao_condicional_favoravel_desfavoravel)
from openpyxl.formatting.rule import FormulaRule  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402
from openpyxl.workbook.defined_name import DefinedName  # noqa: E402

ULTIMA_LINHA = 5000  # intervalos nomeados fechados; a grade da aba Base é criada até aqui (garantir_linhas)

COLUNAS_BASE = [
    # (cabeçalho, nome do intervalo, formato)
    ("Data", "bData", FORMATOS["data"]),
    ("Investimento", "bInv", FORMATOS["moeda"]),
    ("Impressões", "bImp", FORMATOS["contagem"]),
    ("Cliques no link", "bCli", FORMATOS["contagem"]),
    ("Visualizações da página", "bVis", FORMATOS["contagem"]),
    ("Inícios de checkout", "bChk", FORMATOS["contagem"]),
    ("Vendas", "bVen", FORMATOS["contagem"]),
    ("Faturamento", "bFat", FORMATOS["moeda"]),
    ("Ano", "bAno", "0"),
    ("Mês", "bMes", "0"),
]


def _cabecalho(celula):
    celula.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    celula.fill = PatternFill("solid", fgColor=PALETA["cabecalho"].lstrip("#"))
    celula.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)


def _titulo_secao(aba, ref, texto):
    c = aba[ref]
    c.value = formula(texto) if str(texto).startswith("=") else texto
    c.font = Font(name="Arial", size=12, bold=True, color=PALETA["texto_principal"].lstrip("#"))
    c.fill = PatternFill("solid", fgColor=PALETA["faixa_secao"].lstrip("#"))


def montar_base(livro, ficticios):
    base = nova_aba(livro, "Base", "entrada")
    for i, (cab, _, fmt) in enumerate(COLUNAS_BASE, start=1):
        c = base.cell(row=1, column=i, value=cab)
        _cabecalho(c)
        base.column_dimensions[c.column_letter].width = pixels_para_largura(120)
        # Formato só na linha 2 (âncora); a coluna de datas recebe formato em todas as linhas
        base.cell(row=2, column=i).number_format = fmt
    base.freeze_panes = "B2"
    base.row_dimensions[1].height = pixels_para_altura(32)
    # Colunas auxiliares Ano e Mês: uma fórmula de matriz no cabeçalho (cresce sozinha)
    base["I1"] = formula('={"Ano";ARRAYFORMULA(IF(A2:A5000="","",YEAR(A2:A5000)))}')
    base["J1"] = formula('={"Mês";ARRAYFORMULA(IF(A2:A5000="","",MONTH(A2:A5000)))}')
    for ref in ("I1", "J1"):
        _cabecalho(base[ref])
    if ficticios:
        n = "(A2:A1010-DATE(2024,1,1))"
        base["A2"] = formula("=ARRAYFORMULA(DATE(2024,1,1)+SEQUENCE(1009)-1)")
        base["B2"] = formula(f"=ARRAYFORMULA(ROUND(800+300*SIN({n}/58)+{n}*0.6+80*SIN({n}*12.9898)))")
        base["C2"] = formula(f"=ARRAYFORMULA(ROUND(B2:B1010*(42+4*SIN({n}*78.233))))")
        base["D2"] = formula(f"=ARRAYFORMULA(ROUND(C2:C1010*(0.0135+0.0025*SIN({n}*37.719))))")
        base["E2"] = formula(f"=ARRAYFORMULA(ROUND(D2:D1010*(0.84+0.06*SIN({n}*11.137))))")
        base["F2"] = formula(f"=ARRAYFORMULA(ROUND(E2:E1010*(0.09+0.02*SIN({n}*5.311))))")
        base["G2"] = formula(f"=ARRAYFORMULA(ROUND(F2:F1010*(0.32+0.07*SIN({n}*3.733))))")
        base["H2"] = formula("=ARRAYFORMULA(G2:G1010*197)")
    marcar_entrada(base, "A2:H2")
    garantir_linhas(base, ULTIMA_LINHA)
    # Intervalos nomeados
    for i, (_, nome, _) in enumerate(COLUNAS_BASE, start=1):
        letra = base.cell(row=1, column=i).column_letter
        livro.defined_names[nome] = DefinedName(
            nome, attr_text=f"Base!${letra}$2:${letra}${ULTIMA_LINHA}")
    return base


def montar_listas(livro):
    li = nova_aba(livro, "Listas", "controle")
    for ref, texto in (("A1", "Anos"), ("B1", "Meses"), ("D1", "Comparar com")):
        li[ref] = texto
        _cabecalho(li[ref])
    li["A2"] = formula('=SORT(UNIQUE(FILTER(bAno,bAno<>"")),1,FALSE)')
    meses = ["Ano inteiro", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho",
             "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
    for i, m in enumerate(meses, start=2):
        li[f"B{i}"] = m
    for i, c in enumerate(["Ano anterior", "Período anterior", "Média dos anos anteriores",
                           "Nenhum"], start=2):
        li[f"D{i}"] = c
    for col in "ABD":
        li.column_dimensions[col].width = pixels_para_largura(200)
    return li


METRICAS = [
    # (linha relativa, rótulo, sentido, formato, tipo, fórmula do período usando {c} = coluna)
    ("Investimento", "neutro", FORMATOS["moeda"], "soma", "bInv"),
    ("Impressões", "maior é melhor", FORMATOS["contagem"], "soma", "bImp"),
    ("Cliques no link", "maior é melhor", FORMATOS["contagem"], "soma", "bCli"),
    ("Visualizações da página", "maior é melhor", FORMATOS["contagem"], "soma", "bVis"),
    ("Inícios de checkout", "maior é melhor", FORMATOS["contagem"], "soma", "bChk"),
    ("Vendas", "maior é melhor", FORMATOS["contagem"], "soma", "bVen"),
    ("Faturamento", "maior é melhor", FORMATOS["moeda"], "soma", "bFat"),
    ("Lucro depois dos anúncios", "maior é melhor", FORMATOS["moeda"], "lucro", None),
    ("Custo por mil impressões", "menor é melhor", FORMATOS["custo_unitario"], "razao", ("Investimento", "Impressões", 1000)),
    ("Taxa de cliques no link", "maior é melhor", FORMATOS["taxa_fina"], "razao", ("Cliques no link", "Impressões", 1)),
    ("Custo por clique", "menor é melhor", FORMATOS["custo_unitario"], "razao", ("Investimento", "Cliques no link", 1)),
    ("Taxa de carregamento da página", "maior é melhor", FORMATOS["taxa"], "razao", ("Visualizações da página", "Cliques no link", 1)),
    ("Conversão da página", "maior é melhor", FORMATOS["taxa_fina"], "razao", ("Inícios de checkout", "Visualizações da página", 1)),
    ("Conversão do checkout", "maior é melhor", FORMATOS["taxa"], "razao", ("Vendas", "Inícios de checkout", 1)),
    ("Custo por venda", "menor é melhor", FORMATOS["custo_unitario"], "razao", ("Investimento", "Vendas", 1)),
    ("Retorno sobre o investimento em anúncios", "maior é melhor", FORMATOS["multiplicador"], "razao", ("Faturamento", "Investimento", 1)),
    ("Ticket médio", "maior é melhor", FORMATOS["custo_unitario"], "razao", ("Faturamento", "Vendas", 1)),
]

COMO_LER = {
    "Investimento": "Quanto foi gasto em anúncios no período.",
    "Impressões": "Quantas vezes os anúncios apareceram.",
    "Cliques no link": "Quantas pessoas clicaram para ir à página.",
    "Visualizações da página": "Quantas pessoas a página realmente carregou.",
    "Inícios de checkout": "Quantas pessoas abriram a página de pagamento.",
    "Vendas": "Compras aprovadas do produto principal.",
    "Faturamento": "Valor bruto vendido.",
    "Lucro depois dos anúncios": "Faturamento menos investimento em anúncios.",
    "Custo por mil impressões": "Quanto custou aparecer mil vezes.",
    "Taxa de cliques no link": "De cada 100 pessoas que viram o anúncio, quantas clicaram.",
    "Custo por clique": "Quanto custou cada clique no link.",
    "Taxa de carregamento da página": "De cada 100 cliques, quantos viram a página carregada.",
    "Conversão da página": "De cada 100 que viram a página, quantos foram ao pagamento.",
    "Conversão do checkout": "De cada 100 que abriram o pagamento, quantos compraram.",
    "Custo por venda": "Quanto de anúncio foi gasto para cada venda.",
    "Retorno sobre o investimento em anúncios": "Para cada R$ 1 em anúncios, quantos reais voltaram em faturamento.",
    "Ticket médio": "Valor médio de cada venda.",
}


def montar_painel(livro):
    p = nova_aba(livro, "Painel", "apresentacao")
    titulo_de_aba(p, "Painel do funil por período",
                  "Escolha o ano, o mês e a comparação nas células amarelas: tudo abaixo se atualiza.")
    # Seletores
    rotulos = [("A3", "Ano"), ("A4", "Mês"), ("A5", "Comparar com")]
    for ref, t in rotulos:
        p[ref] = t
        p[ref].font = Font(name="Arial", size=10, bold=True, color=PALETA["texto_principal"].lstrip("#"))
    p["B3"] = 2026
    p["B4"] = "Ano inteiro"
    p["B5"] = "Ano anterior"
    marcar_entrada(p, "B3:B5")
    lista_suspensa(p, "B3", "Listas!$A$2:$A$30", ajuda="Escolha o ano.")
    lista_suspensa(p, "B4", "Listas!$B$2:$B$14", ajuda="Escolha um mês ou Ano inteiro.")
    lista_suspensa(p, "B5", "Listas!$D$2:$D$5", ajuda="Escolha com o que comparar.")
    # Mensagens de estado
    p["D3"] = formula('="Período: "&TEXT($L$3,"dd/mm/yyyy")&" a "&TEXT($L$6,"dd/mm/yyyy")')
    p["D4"] = formula('="Comparação: "&$L$12')
    p["D5"] = formula('=IF($L$6<$L$3,"Sem dados neste período: escolha outro ano ou mês","Dados até "&TEXT($L$5,"dd/mm/yyyy"))')
    for ref in ("D3", "D4", "D5"):
        p[ref].font = Font(name="Arial", size=10, color=PALETA["texto_secundario"].lstrip("#"))
    # Auxiliares (colunas K e L, agrupadas e recolhidas)
    aux = [
        ("Número do mês", '=IF($B$4="Ano inteiro",0,MATCH($B$4,Listas!$B$3:$B$14,0))'),
        ("Início", "=IF($L$2=0,DATE($B$3,1,1),DATE($B$3,$L$2,1))"),
        ("Fim natural", "=IF($L$2=0,DATE($B$3,12,31),EOMONTH($L$3,0))"),
        ("Última data com dados", "=MAX(bData)"),
        ("Fim efetivo", "=MIN($L$4,$L$5)"),
        ("Deslocamento em meses", '=SWITCH($B$5,"Ano anterior",12,"Período anterior",IF($L$2=0,12,1),0)'),
        ("Início da comparação", '=IF($L$7=0,"",EDATE($L$3,-$L$7))'),
        ("Fim da comparação", '=IF($L$7=0,"",IF($L$6=EOMONTH($L$6,0),EOMONTH($L$6,-$L$7),EDATE($L$6,-$L$7)))'),
        ("Primeira data com dados", "=MIN(bData)"),
        ("Anos anteriores com a janela inteira", "=MAX(0,$B$3-YEAR($L$10)-IF(DATE(YEAR($L$10),MONTH($L$3),1)<$L$10,1,0))"),
        ("Texto da comparação", '=IF($B$5="Média dos anos anteriores","média de "&$L$11&" anos anteriores",IF($L$7=0,"sem comparação",TEXT($L$8,"dd/mm/yyyy")&" a "&TEXT($L$9,"dd/mm/yyyy")))'),
        ("Corte do acumulado", "=MIN(DATE($B$3,12,31),$L$5)"),
        ("Corte equivalente no ano anterior", "=IF($L$13=EOMONTH($L$13,0),EOMONTH($L$13,-12),EDATE($L$13,-12))"),
    ]
    p["K1"] = "Auxiliares (não editar)"
    for i, (r, f) in enumerate(aux, start=2):
        p[f"K{i}"] = r
        p[f"L{i}"] = formula(f)
    for ref in ("L3", "L4", "L5", "L6", "L8", "L9", "L10", "L13", "L14"):
        p[ref].number_format = FORMATOS["data"]
    p.column_dimensions.group("K", "L", hidden=True, outline_level=1)

    # Bloco 1: indicadores do período
    _titulo_secao(p, "A8", '="Indicadores de "&IF($L$2=0,"todo o ano de "&$B$3,$B$4&" de "&$B$3)')
    cab = ["Indicador", "Período escolhido", '="Comparação ("&$B$5&")"', "Variação", "Sentido", "Como ler"]
    for j, t in enumerate(cab, start=1):
        c = p.cell(row=9, column=j, value=formula(t) if t.startswith("=") else t)
        _cabecalho(c)
    p.row_dimensions[9].height = pixels_para_altura(30)
    linha_de = {}
    lin = 10
    for rot, sentido, fmt, tipo, arg in METRICAS:
        linha_de[rot] = lin
        lin += 1
    for rot, sentido, fmt, tipo, arg in METRICAS:
        r = linha_de[rot]
        p[f"A{r}"] = rot
        if tipo == "soma":
            p[f"B{r}"] = formula(f'=SUMIFS({arg},bData,">="&$L$3,bData,"<="&$L$6)')
            p[f"C{r}"] = formula(
                f'=LET(col,{arg},IF($B$5="Nenhum","",IF($B$5="Média dos anos anteriores",'
                f'IF($L$11=0,"",AVERAGE(MAP(SEQUENCE($L$11),LAMBDA(i,SUMIFS(col,bData,">="&EDATE($L$3,-12*i),'
                f'bData,"<="&IF($L$6=EOMONTH($L$6,0),EOMONTH($L$6,-12*i),EDATE($L$6,-12*i))))))),'
                f'SUMIFS(col,bData,">="&$L$8,bData,"<="&$L$9))))')
        elif tipo == "lucro":
            rf, ri = linha_de["Faturamento"], linha_de["Investimento"]
            for col in "BC":
                p[f"{col}{r}"] = formula(f'=IF(OR({col}{rf}="",{col}{ri}=""),"",{col}{rf}-{col}{ri})')
        else:
            num, den, mult = arg
            rn, rd = linha_de[num], linha_de[den]
            fator = f"*{mult}" if mult != 1 else ""
            for col in "BC":
                p[f"{col}{r}"] = formula(
                    f'=IF(OR({col}{rd}="",{col}{rd}=0,{col}{rn}=""),"",{col}{rn}/{col}{rd}{fator})')
        # Variação: taxas em pontos percentuais seriam outra coluna; aqui variação relativa
        p[f"D{r}"] = formula(f'=IF(OR(B{r}="",C{r}=""),"",IF(C{r}=0,IF(B{r}=0,0,"novo"),(B{r}-C{r})/ABS(C{r})))')
        p[f"E{r}"] = sentido
        p[f"F{r}"] = COMO_LER[rot]
        for col in "BC":
            p[f"{col}{r}"].number_format = fmt
        p[f"D{r}"].number_format = FORMATOS["variacao_seta"]
        p[f"E{r}"].font = Font(name="Arial", size=9, color=PALETA["texto_terciario"].lstrip("#"))
        p[f"F{r}"].font = Font(name="Arial", size=9, color=PALETA["texto_secundario"].lstrip("#"))
    ult1 = lin - 1
    formatacao_condicional_favoravel_desfavoravel(
        p, f"D10:D{ult1}",
        '=AND(ISNUMBER($D10),OR(AND($E10="maior é melhor",$D10>0),AND($E10="menor é melhor",$D10<0)))',
        '=AND(ISNUMBER($D10),OR(AND($E10="maior é melhor",$D10<0),AND($E10="menor é melhor",$D10>0)))')

    # Bloco 2: acumulado do ano até a mesma data
    b2 = ult1 + 2
    _titulo_secao(p, f"A{b2}", '="Acumulado do ano até "&TEXT($L$13,"dd/mm")&": "&$B$3&" contra "&($B$3-1)')
    for j, t in enumerate(["Indicador", "=$B$3", "=$B$3-1", "Variação"], start=1):
        c = p.cell(row=b2 + 1, column=j, value=formula(t) if t.startswith("=") else t)
        _cabecalho(c)
    acum = [("Investimento", "bInv", FORMATOS["moeda"]), ("Vendas", "bVen", FORMATOS["contagem"]),
            ("Faturamento", "bFat", FORMATOS["moeda"])]
    for k, (rot, nome, fmt) in enumerate(acum):
        r = b2 + 2 + k
        p[f"A{r}"] = rot
        p[f"B{r}"] = formula(f'=SUMIFS({nome},bData,">="&DATE($B$3,1,1),bData,"<="&$L$13)')
        p[f"C{r}"] = formula(f'=SUMIFS({nome},bData,">="&DATE($B$3-1,1,1),bData,"<="&$L$14)')
        p[f"D{r}"] = formula(f'=IF(C{r}=0,IF(B{r}=0,0,"novo"),(B{r}-C{r})/ABS(C{r}))')
        for col in "BC":
            p[f"{col}{r}"].number_format = fmt
        p[f"D{r}"].number_format = FORMATOS["variacao_seta"]
    r = b2 + 5
    ri, rf = b2 + 2, b2 + 4
    p[f"A{r}"] = "Retorno sobre o investimento em anúncios"
    for col in "BC":
        p[f"{col}{r}"] = formula(f'=IF({col}{ri}=0,"",{col}{rf}/{col}{ri})')
        p[f"{col}{r}"].number_format = FORMATOS["multiplicador"]
    p[f"D{r}"] = formula(f'=IF(OR(B{r}="",C{r}=""),"",IF(C{r}=0,"",(B{r}-C{r})/ABS(C{r})))')
    p[f"D{r}"].number_format = FORMATOS["variacao_seta"]
    formatacao_condicional_favoravel_desfavoravel(p, f"D{b2+2}:D{b2+5}",
                                                  f"=AND(ISNUMBER($D{b2+2}),$D{b2+2}>0,$A{b2+2}<>\"Investimento\")",
                                                  f"=AND(ISNUMBER($D{b2+2}),$D{b2+2}<0,$A{b2+2}<>\"Investimento\")")

    # Bloco 3: mês a mês do ano escolhido contra o ano anterior
    b3 = b2 + 8
    _titulo_secao(p, f"A{b3}", '="Mês a mês: "&$B$3&" contra "&($B$3-1)')
    p[f"A{b3+1}"] = formula(
        '=LET(a,$B$3,corte,$L$13,corteAnt,$L$14,m,SEQUENCE(12),'
        'fat,MAP(m,LAMBDA(i,IF(DATE(a,i,1)>corte,"",SUMIFS(bFat,bAno,a,bMes,i,bData,"<="&corte)))),'
        'inv,MAP(m,LAMBDA(i,IF(DATE(a,i,1)>corte,"",SUMIFS(bInv,bAno,a,bMes,i,bData,"<="&corte)))),'
        'ven,MAP(m,LAMBDA(i,IF(DATE(a,i,1)>corte,"",SUMIFS(bVen,bAno,a,bMes,i,bData,"<="&corte)))),'
        'fatAnt,MAP(m,LAMBDA(i,SUMIFS(bFat,bAno,a-1,bMes,i))),'
        'invAnt,MAP(m,LAMBDA(i,SUMIFS(bInv,bAno,a-1,bMes,i))),'
        'baseAnt,MAP(m,LAMBDA(i,SUMIFS(bFat,bAno,a-1,bMes,i,bData,"<="&corteAnt))),'
        'var,MAP(fat,baseAnt,LAMBDA(f,b,IF(f="","",IF(b=0,IF(f=0,0,"novo"),(f-b)/ABS(b))))),'
        'roas,MAP(fat,inv,LAMBDA(f,v,IF(OR(f="",v=0),"",f/v))),'
        'roasAnt,MAP(fatAnt,invAnt,LAMBDA(f,v,IF(v=0,"",f/v))),'
        'tFat,SUMIFS(bFat,bData,">="&DATE(a,1,1),bData,"<="&corte),'
        'tFatAnt,SUMIFS(bFat,bData,">="&DATE(a-1,1,1),bData,"<="&corteAnt),'
        'tInv,SUMIFS(bInv,bData,">="&DATE(a,1,1),bData,"<="&corte),'
        'tInvAnt,SUMIFS(bInv,bData,">="&DATE(a-1,1,1),bData,"<="&corteAnt),'
        'tVen,SUMIFS(bVen,bData,">="&DATE(a,1,1),bData,"<="&corte),'
        'VSTACK(HSTACK("Mês","Faturamento "&a,"Faturamento "&(a-1),"Variação","Vendas "&a,'
        '"Retorno "&a,"Retorno "&(a-1)),'
        'HSTACK(Listas!B3:B14,fat,fatAnt,var,ven,roas,roasAnt),'
        'HSTACK("Total até "&TEXT(corte,"dd/mm"),tFat,tFatAnt,IF(tFatAnt=0,"",(tFat-tFatAnt)/ABS(tFatAnt)),'
        'tVen,IF(tInv=0,"",tFat/tInv),IF(tInvAnt=0,"",tFatAnt/tInvAnt))))')
    for linha in range(b3 + 2, b3 + 15):
        for col, fmt in (("B", "moeda"), ("C", "moeda"), ("D", "variacao_seta"), ("E", "contagem"),
                         ("F", "multiplicador"), ("G", "multiplicador")):
            p[f"{col}{linha}"].number_format = FORMATOS[fmt]
    p[f"A{b3+1}"].font = Font(name="Arial", size=10, bold=True, color=PALETA["texto_principal"].lstrip("#"))
    formatacao_condicional_favoravel_desfavoravel(
        p, f"D{b3+2}:D{b3+14}", f"=AND(ISNUMBER($D{b3+2}),$D{b3+2}>0)", f"=AND(ISNUMBER($D{b3+2}),$D{b3+2}<0)")
    # Destaque do mês escolhido
    p.conditional_formatting.add(f"A{b3+2}:G{b3+13}", FormulaRule(
        formula=[f"ROW()-{b3+1}=$L$2"], font=Font(bold=True),
        fill=PatternFill("solid", bgColor=PALETA["faixa_secao"].lstrip("#"))))

    # Bloco 4: dia a dia do mês escolhido
    b4 = b3 + 17
    _titulo_secao(p, f"A{b4}", '=IF($L$2=0,"Dia a dia: escolha um mês no seletor","Dia a dia: "&$B$4&" de "&$B$3)')
    p[f"A{b4+1}"] = formula(
        '=IF($L$2=0,"Escolha um mês no seletor para ver os dias.",'
        'LET(d,SEQUENCE($L$4-$L$3+1,1,$L$3),ult,$L$5,'
        'inv,MAP(d,LAMBDA(x,IF(x>ult,"",SUMIFS(bInv,bData,x)))),'
        'ven,MAP(d,LAMBDA(x,IF(x>ult,"",SUMIFS(bVen,bData,x)))),'
        'fat,MAP(d,LAMBDA(x,IF(x>ult,"",SUMIFS(bFat,bData,x)))),'
        'roas,MAP(inv,fat,LAMBDA(i,f,IF(OR(i="",i=0),"",f/i))),'
        'ant,MAP(d,LAMBDA(x,IF(AND(MONTH(x)=2,DAY(x)=29),"",SUMIFS(bFat,bData,EDATE(x,-12))))),'
        'var,MAP(fat,ant,LAMBDA(f,a,IF(OR(f="",a=""),"",IF(a=0,IF(f=0,0,"novo"),(f-a)/ABS(a))))),'
        'VSTACK(HSTACK("Data","Dia","Investimento","Vendas","Faturamento","Retorno",'
        '"Faturamento um ano antes","Variação"),'
        'HSTACK(d,MAP(d,LAMBDA(x,TEXT(x,"ddd"))),inv,ven,fat,roas,ant,var))))')
    for linha in range(b4 + 2, b4 + 34):
        for col, fmt in (("A", "data_curta"), ("C", "moeda"), ("D", "contagem"), ("E", "moeda"),
                         ("F", "multiplicador"), ("G", "moeda"), ("H", "variacao_seta")):
            p[f"{col}{linha}"].number_format = FORMATOS[fmt]
    formatacao_condicional_favoravel_desfavoravel(
        p, f"H{b4+2}:H{b4+33}", f"=AND(ISNUMBER($H{b4+2}),$H{b4+2}>0)", f"=AND(ISNUMBER($H{b4+2}),$H{b4+2}<0)")
    p.conditional_formatting.add(f"A{b4+2}:H{b4+33}", FormulaRule(
        formula=[f"AND(ISNUMBER($A{b4+2}),WEEKDAY($A{b4+2},2)>5)"],
        fill=PatternFill("solid", bgColor=PALETA["faixa_alternada"].lstrip("#"))))
    # Recolher o dia a dia por agrupamento de linhas (abre com o sinal +)
    p.row_dimensions.group(b4 + 1, b4 + 33, hidden=False, outline_level=1)

    # Bloco 5: histórico de todos os anos
    b5 = b4 + 36
    _titulo_secao(p, f"A{b5}", "Histórico de todos os anos")
    p[f"A{b5+1}"] = formula(
        '=LET(pri,MIN(bData),ult,MAX(bData),anoIni,YEAR(pri),anoFim,YEAR(ult),'
        'anos,SEQUENCE(anoFim-anoIni+1,1,anoFim,-1),'
        'inv,MAP(anos,LAMBDA(a,SUMIFS(bInv,bAno,a))),'
        'ven,MAP(anos,LAMBDA(a,SUMIFS(bVen,bAno,a))),'
        'fat,MAP(anos,LAMBDA(a,SUMIFS(bFat,bAno,a))),'
        'roas,MAP(inv,fat,LAMBDA(i,f,IF(i=0,"",f/i))),'
        'var,MAP(anos,fat,LAMBDA(a,f,IF(a=anoIni,"",LET(p,IF(a=anoFim,'
        'SUMIFS(bFat,bData,">="&DATE(a-1,1,1),bData,"<="&IF(ult=EOMONTH(ult,0),EOMONTH(ult,-12),EDATE(ult,-12))),'
        'SUMIFS(bFat,bAno,a-1)),IF(p=0,IF(f=0,0,"novo"),(f-p)/ABS(p)))))),'
        'sit,MAP(anos,LAMBDA(a,IF(a=anoFim,"parcial até "&TEXT(ult,"dd/mm"),'
        'IF(AND(a=anoIni,pri>DATE(anoIni,1,1)),"parcial desde "&TEXT(pri,"dd/mm"),"completo")))),'
        'VSTACK(HSTACK("Ano","Investimento","Vendas","Faturamento","Retorno","Variação do faturamento","Situação"),'
        'HSTACK(anos,inv,ven,fat,roas,var,sit)))')
    for linha in range(b5 + 2, b5 + 22):
        for col, fmt in (("B", "moeda"), ("C", "contagem"), ("D", "moeda"), ("E", "multiplicador"),
                         ("F", "variacao_seta")):
            p[f"{col}{linha}"].number_format = FORMATOS[fmt]
    formatacao_condicional_favoravel_desfavoravel(
        p, f"F{b5+2}:F{b5+21}", f"=AND(ISNUMBER($F{b5+2}),$F{b5+2}>0)", f"=AND(ISNUMBER($F{b5+2}),$F{b5+2}<0)")

    # Bloco 6: grade mês por ano
    b6 = b5 + 12
    _titulo_secao(p, f"A{b6}", "Faturamento por mês: todos os anos lado a lado")
    p[f"A{b6+1}"] = formula(
        '=LET(anoIni,YEAR(MIN(bData)),anoFim,YEAR(MAX(bData)),n,anoFim-anoIni+1,'
        'VSTACK(HSTACK("Mês",SEQUENCE(1,n,anoIni)),'
        'HSTACK(Listas!B3:B14,MAKEARRAY(12,n,LAMBDA(r,c,IF(DATE(anoIni+c-1,r,1)>MAX(bData),"",'
        'SUMIFS(bFat,bAno,anoIni+c-1,bMes,r))))),'
        'HSTACK("Total",MAKEARRAY(1,n,LAMBDA(r,c,SUMIFS(bFat,bAno,anoIni+c-1))))))')
    for linha in range(b6 + 2, b6 + 15):
        for k in range(2, 12):
            p.cell(row=linha, column=k).number_format = FORMATOS["moeda_condensada"]

    # Larguras, congelamento
    larguras = {"A": 260, "B": 150, "C": 170, "D": 110, "E": 120, "F": 330, "G": 170, "H": 110}
    for col, px in larguras.items():
        p.column_dimensions[col].width = pixels_para_largura(px)
    p.freeze_panes = "A7"
    p._linha_historico = b5
    return p


def montar_verificacoes(livro, painel):
    """Aba de controle: conta células com erro e confere totais entre blocos."""
    v = nova_aba(livro, "Verificações", "controle")
    titulo_de_aba(v, "Verificações", "Se algum teste der FALSO, os números do painel não são confiáveis.")
    for j, t in enumerate(["Teste", "Esperado", "Obtido", "Passou"], start=1):
        _cabecalho(v.cell(row=4, column=j, value=t))
    h = painel._linha_historico
    testes = [
        ("Células com erro na aba Painel", "0", "=SUMPRODUCT(--ISERROR(Painel!A1:L200))"),
        ("Células com erro na aba Base", "0", "=SUMPRODUCT(--ISERROR(Base!A1:J5000))"),
        ("Células com erro na aba Listas", "0", "=SUMPRODUCT(--ISERROR(Listas!A1:D60))"),
        ("Faturamento do histórico anual = faturamento total da Base", "0",
         f"=ROUND(SUM(Painel!D{h+2}:D{h+10})-SUM(bFat),2)"),
        ("Datas repetidas na Base", "0", '=COUNTA(bData)-COUNTUNIQUE(bData)'),
    ]
    for i, (nome, esperado, obtido) in enumerate(testes, start=5):
        v[f"A{i}"] = nome
        v[f"B{i}"] = int(esperado)
        v[f"C{i}"] = formula(obtido)
        v[f"D{i}"] = formula(f"=C{i}=B{i}")
    v["A12"] = "Células com erro (aba Painel)"
    v["B12"] = formula('=LET(lista,TEXTJOIN(", ",TRUE,ARRAYFORMULA(IF(ISERROR(Painel!A1:L200),'
                       'ADDRESS(ROW(Painel!A1:L200),COLUMN(Painel!A1:L200),4)&" (erro "&ERROR.TYPE(Painel!A1:L200)&")",""))),'
                       'IF(lista="","nenhuma",lista))')
    v["A11"] = "Situação geral"
    v["A11"].font = Font(name="Arial", size=10, bold=True)
    v["B11"] = formula('=IF(COUNTIF(D5:D9,FALSE)=0,"Tudo certo","Atenção: "&COUNTIF(D5:D9,FALSE)&" teste(s) falharam")')
    v.column_dimensions["A"].width = pixels_para_largura(420)
    for col in "BCD":
        v.column_dimensions[col].width = pixels_para_largura(110)
    formatacao_condicional_favoravel_desfavoravel(v, "D5:D9", "=$D5=TRUE", "=$D5=FALSE")
    return v


def montar_inicio(livro):
    ini = nova_aba(livro, "Início", "controle")
    titulo_de_aba(ini, "Painel do funil por período", "Para que serve e como usar.")
    linhas = [
        ("Para que serve", "Ver qualquer período (dia, mês, ano) e comparar com o ano anterior, o período anterior ou a média dos anos anteriores."),
        ("Como usar", "Na aba Painel, mude as três células amarelas (Ano, Mês, Comparar com). Tudo se recalcula."),
        ("De onde vêm os números", "Aba Base: uma linha por dia. Cole seus dados a partir da linha 2 (Data, Investimento, Impressões, Cliques no link, Visualizações da página, Inícios de checkout, Vendas, Faturamento). Não digite nas colunas Ano e Mês: são calculadas."),
        ("Dados de demonstração", "Se a Base veio preenchida por fórmulas, são dados fictícios. Apague as fórmulas das células A2 a H2 antes de colar os seus."),
        ("Legenda de cores", "Amarelo com borda = você preenche. Azul = favorável. Laranja = desfavorável. Seta ▲ subiu, ▼ caiu."),
        ("Regra das taxas", "Toda taxa de um período é razão de somas (total de vendas ÷ total de cliques), nunca média das taxas diárias."),
        ("Dados até", "=\"Última data na Base: \"&TEXT(MAX(bData),\"dd/mm/yyyy\")"),
        ("Verificação", "=Verificações!B11"),
    ]
    for i, (a, b) in enumerate(linhas, start=4):
        ini[f"A{i}"] = a
        ini[f"A{i}"].font = Font(name="Arial", size=10, bold=True)
        ini[f"B{i}"] = formula(b) if b.startswith("=") else b
        ini[f"B{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    ini.column_dimensions["A"].width = pixels_para_largura(200)
    ini.column_dimensions["B"].width = pixels_para_largura(700)
    return ini


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("saida", help="Caminho do .xlsx a gerar.")
    ap.add_argument("--dados-ficticios", action="store_true",
                    help="Preenche a Base com dados de demonstração gerados por fórmula.")
    a = ap.parse_args(argv)
    livro = nova_planilha()
    montar_inicio(livro)
    painel = montar_painel(livro)
    montar_base(livro, a.dados_ficticios)
    montar_listas(livro)
    montar_verificacoes(livro, painel)
    caminho = salvar(livro, a.saida)
    enxuto, tamanho, _, cabe = preparar_para_drive(caminho)
    print(f"Gerado: {caminho} ({os.path.getsize(caminho)} bytes)")
    print(f"Versão enxuta para o conector do Drive: {enxuto} ({tamanho} bytes); "
          + ("cabe no envio direto." if cabe else "grande demais para envio direto: entregar para importar."))


if __name__ == "__main__":
    main()
