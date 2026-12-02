#!/usr/bin/env python3
"""
testes_traduzir_formula.py: casos de teste do tradutor de fórmulas.

Uso:
  python3 testes_traduzir_formula.py          executa todos os casos e imprime OK ou FALHOU
  python3 testes_traduzir_formula.py --help   mostra esta ajuda

Sai com código 0 quando todos os casos passam e 1 quando algum falha.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from traduzir_formula import traduzir  # noqa: E402

# (descrição, de, para, entrada, saída esperada, trecho esperado em algum aviso ou None)
CASOS = [
    ("Busca com SEERRO e FALSE",
     "ingles", "portugues",
     '=IFERROR(VLOOKUP(A2,Base!A:C,3,FALSE),"")',
     '=SEERRO(PROCV(A2;Base!A:C;3;FALSO);"")', None),
    ("Volta do português para o inglês",
     "portugues", "ingles",
     '=SEERRO(PROCV(A2;Base!A:C;3;FALSO);"")',
     '=IFERROR(VLOOKUP(A2,Base!A:C,3,FALSE),"")', None),
    ("Inglês com ponto e vírgula mantém nomes e troca separador e decimal",
     "ingles", "ingles-ponto-e-virgula",
     '=IF(A1="","",ROUND(B1*0.5,2))',
     '=IF(A1="";"";ROUND(B1*0,5;2))', None),
    ("QUERY: consulta com vírgulas e decimal não muda",
     "ingles", "portugues",
     '=QUERY(Dados!A1:C,"select A, sum(C) where C > 0.5 group by A label sum(C) \'Total\'",1)',
     '=QUERY(Dados!A1:C;"select A, sum(C) where C > 0.5 group by A label sum(C) \'Total\'";1)', None),
    ("Matriz literal 2 por 2",
     "ingles", "portugues",
     '={1,2;3,4}', '={1\\2;3\\4}', None),
    ("Matriz literal de volta ao inglês",
     "portugues", "ingles",
     '={"Mês"\\"Receita";"Jan"\\1500,5}', '={"Mês","Receita";"Jan",1500.5}', None),
    ("Texto com SE( dentro de aspas não é traduzido",
     "ingles", "portugues",
     '=IF(A1>0,"SE(isso, aquilo)",SUM(B1:B3))',
     '=SE(A1>0;"SE(isso, aquilo)";SOMA(B1:B3))', None),
    ("Aspas dobradas dentro do texto",
     "ingles", "portugues",
     '=IF(A1="","Diga ""SUM(1,2)"" aqui",1.25)',
     '=SE(A1="";"Diga ""SUM(1,2)"" aqui";1,25)', None),
    ("Aninhamento profundo com E e OU",
     "ingles", "portugues",
     '=IF(AND(A1>0,OR(B1="x",NOT(C1))),SUMIF(D:D,">0",E:E),AVERAGE(F1:F9))',
     '=SE(E(A1>0;OU(B1="x";NÃO(C1)));SOMASE(D:D;">0";E:E);MÉDIA(F1:F9))', None),
    ("Nome de aba entre aspas simples com nome de função",
     "ingles", "portugues",
     "=SUM('SUM (2026)'!B2:B10)",
     "=SOMA('SUM (2026)'!B2:B10)", None),
    ("Intervalo nomeado igual a nome de função não é traduzido",
     "ingles", "portugues",
     '=SUM(Receita)+IF(TRUE,Lucro,0)',
     '=SOMA(Receita)+SE(VERDADEIRO;Lucro;0)', None),
    ("Referências absolutas e coluna aberta",
     "ingles", "portugues",
     '=COUNTIF($B$2:$B,"Pago")/COUNTA($B$2:$B)',
     '=CONT.SE($B$2:$B;"Pago")/CONT.VALORES($B$2:$B)', None),
    ("SUMIFS com aviso de divergência",
     "ingles", "portugues",
     '=SUMIFS(C:C,A:A,">="&E1,B:B,"Pago")',
     '=SOMASES(C:C;A:A;">="&E1;B:B;"Pago")', "divergência"),
    ("MAP permanece MAP com LAMBDA",
     "ingles", "portugues",
     '=MAP(A2:A10,LAMBDA(x,x*0.3))',
     '=MAP(A2:A10;LAMBDA(x;x*0,3))', None),
    ("Português para inglês com ponto e vírgula",
     "portugues", "ingles-ponto-e-virgula",
     '=SOMA(A1:A10;0,5)+CONT.SES(A:A;"x")',
     '=SUM(A1:A10;0,5)+COUNTIFS(A:A;"x")', None),
    ("ARRAYFORMULA com SE e intervalo aberto",
     "ingles", "portugues",
     '=ARRAYFORMULA(IF(A2:A="","",B2:B*C2:C))',
     '=ARRAYFORMULA(SE(A2:A="";"";B2:B*C2:C))', None),
    ("Função inexistente gera aviso",
     "ingles", "portugues",
     '=TEXTSPLIT(A1,",")',
     '=TEXTSPLIT(A1;",")', "não existe"),
    ("Nome em português declarado como inglês gera aviso",
     "ingles", "ingles-ponto-e-virgula",
     '=SOMA(1,2)',
     '=SOMA(1;2)', "português"),
    ("Referência estruturada de tabela",
     "ingles", "portugues",
     '=SUM(Vendas[Valor])/COUNTA(Vendas[Valor])',
     '=SOMA(Vendas[Valor])/CONT.VALORES(Vendas[Valor])', None),
    ("Erro literal e SPARKLINE com opções em matriz",
     "ingles", "portugues",
     '=IFNA(SPARKLINE(B2:B9,{"charttype","column";"color","#005A8C"}),#N/A)',
     '=SENÃODISP(SPARKLINE(B2:B9;{"charttype"\\"column";"color"\\"#005A8C"});#N/A)', None),
    ("Ida e volta preserva a fórmula",
     "portugues", "ingles",
     '=SE(É.NÃO.DISP(CORRESP(A2;B:B;0));"novo";ÍNDICE(C:C;CORRESP(A2;B:B;0)))',
     '=IF(ISNA(MATCH(A2,B:B,0)),"novo",INDEX(C:C,MATCH(A2,B:B,0)))', None),
    ("Número com expoente e decimal começando em ponto",
     "ingles", "portugues",
     '=A1*1.5E-3+.25',
     '=A1*1,5E-3+0,25', None),
]


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    falhas = 0
    for numero, (descricao, de, para, entrada, esperado, aviso_esperado) in enumerate(CASOS, 1):
        obtido, avisos = traduzir(entrada, de, para)
        ok = obtido == esperado
        if aviso_esperado is not None:
            ok = ok and any(aviso_esperado in a for a in avisos)
        print(("OK      " if ok else "FALHOU  ") + "%02d %s" % (numero, descricao))
        if not ok:
            falhas += 1
            print("        entrada : " + entrada)
            print("        esperado: " + esperado)
            print("        obtido  : " + obtido)
            if avisos:
                print("        avisos  : " + " | ".join(avisos))
    print()
    print("%d de %d casos passaram." % (len(CASOS) - falhas, len(CASOS)))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
