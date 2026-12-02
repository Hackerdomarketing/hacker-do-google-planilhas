<a name="english"></a>
<p align="center"><img src="docs/banner-en.jpg" alt="Banner: a lone figure in a long black coat faces a towering wall of glowing spreadsheet cells, some burning red with errors, under the title HACKER DO GOOGLE PLANILHAS and the line EVERY NUMBER. UNDER CONTROL." width="100%"></p>

# Hacker do Google Planilhas

**A Claude Code skill that builds, audits and redesigns Google Sheets: formulas in Portuguese and English, dashboards with period selectors, Apps Script and sales-funnel metrics.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude%20Code-skill-black.svg)](https://claude.com/claude-code)
[![Formula translator tests](https://img.shields.io/badge/translator%20tests-22%2F22-blue.svg)](scripts/testes_traduzir_formula.py)

[Leia em português (Brasil)](#pt-br)

Most spreadsheets lie quietly. The month's conversion rate is the *average* of the daily rates, so a day with 1 sale weighs as much as a day with 100. An `IFERROR(...,0)` turns a broken reference into "0%". Someone typed `470` over a revenue formula in March, and nobody noticed. Nothing shows up red: the number is just wrong, and you make money decisions with it.

<p align="center"><img src="docs/antes-e-depois-en.jpg" alt="Comparison under the question WHAT WAS YOUR REAL CONVERSION RATE THIS MONTH? Left, WITHOUT THE SKILL: the total row shows 18.4% from =AVERAGE(D2:D29), captioned IT “LOOKS” RIGHT. Right, WITH HACKER DO GOOGLE PLANILHAS: 1 AUDIT EVERY FORMULA, 2 FLAG THE AVERAGE OF RATES, 3 RATIO OF TOTALS; the same total becomes 14.2% from =SUM(C2:C29)/SUM(B2:B29), captioned THE REAL NUMBER. 5 OF 5 PLANTED ERRORS FOUND IN THE SAMPLE SHEET" width="720"></p>
<p align="center"><em>Same sheet, same 40,812 visits and 5,795 sales: averaging the daily rates says 18.4%, the ratio of totals says 14.2%. Illustrative numbers.</em></p>

This skill gives Claude the rules a senior spreadsheet consultant uses, plus the tools to check its own work. Here is the auditor on a sample funnel sheet with the usual mistakes:

<p align="center"><img src="docs/ilustracao-auditor-en.jpg" alt="Illustration: a red laser beam scans a spreadsheet on a monitor in a dark room, framing a typed 470 among formula results and the formula =AVERAGE(F2:F29), while a gloved hand rests on the desk" width="720"></p>
<p align="center"><em>Illustration. The real auditor output is right below.</em></p>

```text
$ python3 scripts/auditar_planilha.py exemplos/planilha-de-funil-com-erros.xlsx --saida relatorio.md
Relatório gravado em relatorio.md (nota 76 de 100; Crítico 1, Alto 1, Médio 3, Baixo 0).
```

| Severity | What it found | Fix it suggests |
|---|---|---|
| Critical | `G10 = 470` typed over the revenue formula `=E2*47` | Restore the formula and protect the column |
| High | `F30 =AVERAGE(F2:F29)`: monthly rate as an average of daily rates | Ratio of totals: total sales ÷ total checkouts |
| Medium | One tab per month (`JAN2026`, `FEV2026`) | One long data tab and a month filter on the dashboard |
| Medium | Price `47` hidden inside the formula | Move it to a labeled assumptions cell |
| Medium | 56 formulas with `IFERROR(...,0)` hiding errors | `IF(divisor=0,"",a/b)` and `IFNA` for lookups |

*Real output. The sample file and the full report are in [`exemplos/`](exemplos/). The report is in Portuguese.*

## Install

You need [Claude Code](https://claude.com/claude-code), git and Python 3. The scripts that build and audit `.xlsx` files also need `openpyxl`.

```bash
git clone https://github.com/Hackerdomarketing/hacker-do-google-planilhas.git ~/.claude/skills/hacker-do-google-planilhas
python3 -m pip install openpyxl
```

Check that it worked:

```bash
python3 ~/.claude/skills/hacker-do-google-planilhas/scripts/testes_traduzir_formula.py
```

The last line should read `22 de 22 casos passaram.` ("22 of 22 cases passed"). In a new Claude Code session, type `/hacker-do-google-planilhas` and the skill appears in the list.

> The skill's instructions and reference files are written in Brazilian Portuguese, and its defaults target sheets with Brazilian locale (semicolons, comma decimals, R$). You can talk to Claude in any language.

## First use

Open Claude Code and ask in plain words. The skill picks the mode by itself:

| You say | Mode | What you get |
|---|---|---|
| *"Build me a sheet to track my store's inventory."* | **A. Create from scratch** | An `.xlsx` ready to import into Google Sheets (or uploaded straight to Drive, if the connector is on), with input cells marked and a Checks tab |
| *"Audit my funnel KPI sheet and tell me what's wrong."* | **B. Redesign / audit** | Score from 0 to 100, problems by severity, cell, current formula → correct formula |
| *"Give me the monthly conversion rate formula."* | **C. Formula** | The formula in Portuguese **and** English, with semicolons, plus where to paste it and why |
| *"Email me every Monday with last week's sales."* | **D. Apps Script** | A ready-to-paste script, with triggers and secrets stored safely |
| *"I want to pick year and month in a dropdown and compare with last year."* | **E. Interactive dashboard** | Period selector, same period last year, year-to-date vs. same date last year, history of all years |
| *"Where is my funnel leaking?"* | **F. Sales funnel** | Bottleneck tree, multiplicative revenue breakdown, "what if" simulator, sample-size warning |
| *"Make it easier to read."* | **G. Interface** | Hierarchy, color-blind-safe status colors (blue / orange with ▲ ● ▼), summary cards |
| *"My sheet is slow."* | **H. Features and performance** | Limits, closed ranges, Google Tables, pivot tables, Gemini |

Real requests mix modes ("redesign my funnel sheet with a year filter" = B + E + F + G). The skill combines them.

## Why it gets formulas right

**Two languages, one formula.** In Google Sheets the function language belongs to each *user*, not the sheet. So the skill delivers both versions, generated by its own translator:

```text
$ python3 scripts/traduzir_formula.py --de ingles --para portugues '=IF(OR(F3="",F3=0),"",G3/F3)'
=SE(OU(F3="";F3=0);"";G3/F3)
```

**It knows what doesn't exist in Google Sheets.** `PROCX`, `TEXTSPLIT`, `GROUPBY`, `PIVOTBY` and others are Excel-only. The skill uses the Google replacements instead.

**It knows the traps found by testing on a live sheet** (October 6, 2026). An open range like `A2:A` inside an `.xlsx` turns into `#NAME?` after conversion. A `LET` variable called `a1` is read as a cell. `FILTER`'s third argument is a condition in Google, not "if empty".

**Every claim has a confidence level.** Reference files tag facts as `[Absoluta]` (official source), `[Forte]` (3+ sources agree), `[Fraca]`, `[Popular]` (repeated without validation) or `[Indeterminado]` (needs a live test). Market benchmarks come with source, date and sample size, and the skill prefers your own history over them.

## What's in the project

| Path | What it does |
|---|---|
| `SKILL.md` | The skill: mode router, rules, step-by-step process, output format, checklist |
| `scripts/kit_planilha.py` | Library that builds `.xlsx` files in the skill's design system (palette, input cells, dropdowns, conditional formats, KPI cards, formula validator). `--demo out.xlsx` builds a sample |
| `scripts/modelo_painel_seletor_de_periodo.py` | Ready dashboard: year, month and comparison selectors, YTD, month by month, day by day, year history, month × year grid, Checks tab. `out.xlsx --dados-ficticios` |
| `scripts/auditar_planilha.py` | Audits an exported `.xlsx` and writes a Markdown report. Masks emails, phones, CPF and CNPJ |
| `scripts/traduzir_formula.py` | Translates formulas between English with commas (`.xlsx`), English with semicolons (Apps Script) and Portuguese |
| `scripts/testes_traduzir_formula.py` | 22 tests for the translator |
| `assets/script-construtor-modelo.gs` | Idempotent Apps Script builder template |
| `references/` | 8 study files: locale and function traps, interface rules, design system and anti-patterns, period filters, funnel metrics, Apps Script, creation routes, limits and Gemini |
| `evals/evals.json` | Test prompts with pass criteria |
| `exemplos/` | The sample sheet with mistakes and its audit report |
| `docs/` | README images (English and Portuguese) |

**What the skill creates while you use it:** `.xlsx` files (to import, or uploaded to Google Drive if the connector is on), audit reports in Markdown, and Apps Script code for you to paste. When you ask for a small fix, it changes only that and points out the rest.

**Optional, private file:** if you create `references/padroes-das-planilhas-do-usuario.md` describing your own sheets (layout, metrics, recurring mistakes), the skill reads it in redesign mode. That file is in `.gitignore` so it never gets published by accident.

## Limits

- Pure Excel files that will stay in Excel: use an Excel skill instead.
- The auditor catches structural errors (typed values, average of ratios, hidden constants, fragile lookups, text numbers). It doesn't catch a formula that is consistently wrong in every row: Claude reviews the key formulas by hand.
- Market benchmarks for Brazilian info-products are mostly unvalidated, and the skill says so.

## Author

**Hackers Do Marketing**

## License

[MIT](LICENSE)

---

<a name="pt-br"></a>
<p align="center"><img src="docs/banner-pt.jpg" alt="Banner: uma figura solitária de sobretudo preto diante de uma parede gigante de células de planilha iluminadas, algumas queimando em vermelho com erros, sob o título HACKER DO GOOGLE PLANILHAS e a frase CADA NÚMERO. SOB CONTROLE." width="100%"></p>

# Hacker do Google Planilhas

**Uma skill do Claude Code que cria, audita e redesenha planilhas do Google: fórmulas em português e inglês, painéis com seletor de período, Apps Script e métricas de funil de vendas.**

[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)
[![Skill do Claude Code](https://img.shields.io/badge/Claude%20Code-skill-black.svg)](https://claude.com/claude-code)
[![Testes do tradutor de fórmulas](https://img.shields.io/badge/testes%20do%20tradutor-22%2F22-blue.svg)](scripts/testes_traduzir_formula.py)

[Read in English](#english)

A maioria das planilhas mente em silêncio. A taxa de conversão do mês é a *média* das taxas diárias, então um dia com 1 venda pesa o mesmo que um dia com 100. Um `SEERRO(...;0)` transforma uma referência quebrada em "0%". Alguém digitou `470` por cima da fórmula de receita em março e ninguém percebeu. Nada fica vermelho: o número só está errado, e você decide dinheiro com ele.

<p align="center"><img src="docs/antes-e-depois-pt.jpg" alt="Comparação sob a pergunta QUAL FOI SUA TAXA DE CONVERSÃO REAL ESTE MÊS? À esquerda, SEM A SKILL: o total mostra 18,4% vindo de =MÉDIA(D2:D29), com a legenda PARECE “CERTO”. À direita, COM O HACKER DO GOOGLE PLANILHAS: 1 AUDITA CADA FÓRMULA, 2 APONTA A MÉDIA DE TAXAS, 3 RAZÃO DOS TOTAIS; o mesmo total vira 14,2% vindo de =SOMA(C2:C29)/SOMA(B2:B29), com a legenda O NÚMERO REAL. 5 DE 5 ERROS PLANTADOS ACHADOS NA PLANILHA DE EXEMPLO" width="720"></p>
<p align="center"><em>Mesma planilha, mesmas 40.812 visitas e 5.795 vendas: a média das taxas diárias diz 18,4%, a razão dos totais diz 14,2%. Números ilustrativos.</em></p>

Esta skill dá ao Claude as regras de um consultor sênior de planilhas e as ferramentas para conferir o próprio trabalho. Veja o auditor numa planilha de funil de exemplo com os erros de sempre:

<p align="center"><img src="docs/ilustracao-auditor-pt.jpg" alt="Ilustração: um feixe de laser vermelho varre uma planilha num monitor em sala escura, enquadrando um 470 digitado no meio dos resultados de fórmula e a fórmula =MÉDIA(F2:F29), enquanto uma mão de luva descansa na mesa" width="720"></p>
<p align="center"><em>Ilustração. A saída real do auditor está logo abaixo.</em></p>

```text
$ python3 scripts/auditar_planilha.py exemplos/planilha-de-funil-com-erros.xlsx --saida relatorio.md
Relatório gravado em relatorio.md (nota 76 de 100; Crítico 1, Alto 1, Médio 3, Baixo 0).
```

| Gravidade | O que encontrou | Correção que sugere |
|---|---|---|
| Crítico | `G10 = 470` digitado por cima da fórmula de receita `=E2*47` | Restaurar a fórmula e proteger a coluna |
| Alto | `F30 =AVERAGE(F2:F29)`: taxa do mês como média das taxas diárias | Razão dos totais: vendas totais ÷ checkouts totais |
| Médio | Uma aba por mês (`JAN2026`, `FEV2026`) | Uma aba longa de dados e filtro de mês no painel |
| Médio | Preço `47` escondido dentro da fórmula | Levar para uma célula de premissa com rótulo |
| Médio | 56 fórmulas com `IFERROR(...,0)` escondendo erro | `SE(divisor=0;"";a/b)` e `SENÃODISP` nas buscas |

*Saída real. A planilha de exemplo e o relatório completo estão em [`exemplos/`](exemplos/).*

## Instalação

Você precisa do [Claude Code](https://claude.com/claude-code), do git e do Python 3. Os programas que montam e auditam arquivos `.xlsx` precisam também do `openpyxl`.

```bash
git clone https://github.com/Hackerdomarketing/hacker-do-google-planilhas.git ~/.claude/skills/hacker-do-google-planilhas
python3 -m pip install openpyxl
```

Confira se funcionou:

```bash
python3 ~/.claude/skills/hacker-do-google-planilhas/scripts/testes_traduzir_formula.py
```

A última linha deve ser `22 de 22 casos passaram.` Numa sessão nova do Claude Code, digite `/hacker-do-google-planilhas` e a skill aparece na lista.

## Primeiro uso

Abra o Claude Code e peça com suas palavras. A skill escolhe o modo sozinha:

| Você diz | Modo | O que recebe |
|---|---|---|
| *"Monta uma planilha para controlar o estoque da minha loja."* | **A. Criar do zero** | Um `.xlsx` pronto para importar no Google Planilhas (ou enviado direto ao Drive, se o conector estiver ligado), com células de entrada marcadas e aba Verificações |
| *"Audita minha planilha de indicadores de funil e me diz o que está errado."* | **B. Remodelar / auditar** | Nota de 0 a 100, problemas por gravidade, célula, fórmula atual → fórmula correta |
| *"Me dá a fórmula da taxa de conversão do mês."* | **C. Fórmula** | A fórmula em português **e** em inglês, com ponto e vírgula, onde colar e por quê |
| *"Quero receber toda segunda um e-mail com as vendas da semana."* | **D. Apps Script** | Script pronto para colar, com gatilho e segredos guardados do jeito seguro |
| *"Quero escolher ano e mês numa lista e comparar com o ano anterior."* | **E. Painel interativo** | Seletor de período, mesmo período do ano anterior, acumulado do ano até a mesma data, histórico de todos os anos |
| *"Onde meu funil está vazando?"* | **F. Funil de vendas** | Árvore de gargalo, decomposição do faturamento, simulador "e se", alerta de volume baixo |
| *"Deixa mais fácil de ler."* | **G. Interface** | Hierarquia, cores de status seguras para daltônicos (azul / laranja com ▲ ● ▼), cartões de resumo |
| *"Minha planilha está lenta."* | **H. Recursos e desempenho** | Limites, intervalos fechados, Tabelas do Google, tabela dinâmica, Gemini |

Pedidos reais misturam modos ("remodela minha planilha de funil com filtro por ano" = B + E + F + G). A skill combina.

## Por que ela acerta as fórmulas

**Dois idiomas, uma fórmula.** No Google Planilhas, o idioma das funções é de cada *usuário*, não da planilha. Por isso a skill entrega as duas versões, geradas pelo próprio tradutor:

```text
$ python3 scripts/traduzir_formula.py --de ingles --para portugues '=IF(OR(F3="",F3=0),"",G3/F3)'
=SE(OU(F3="";F3=0);"";G3/F3)
```

**Ela sabe o que não existe no Google Planilhas.** `PROCX`, `TEXTSPLIT`, `GROUPBY`, `PIVOTBY` e outras são só do Excel. A skill usa os substitutos do Google.

**Ela conhece as armadilhas encontradas em teste numa planilha viva** (6 de outubro de 2026). Um intervalo aberto como `A2:A` dentro de um `.xlsx` vira `#NAME?` na conversão. Uma variável de `LET` chamada `a1` é lida como célula. O terceiro argumento do `FILTER` no Google é uma condição, não "se vazio".

**Toda afirmação tem nível de certeza.** Os arquivos de referência marcam cada fato como `[Absoluta]` (fonte oficial), `[Forte]` (3 ou mais fontes concordam), `[Fraca]`, `[Popular]` (repetido sem validação) ou `[Indeterminado]` (exige teste ao vivo). Valores de referência de mercado vêm com fonte, data e tamanho da amostra, e a skill prefere o seu próprio histórico a eles.

## O que vem no projeto

| Caminho | O que faz |
|---|---|
| `SKILL.md` | A skill: roteador de modos, regras, processo passo a passo, formato de entrega, checklist |
| `scripts/kit_planilha.py` | Biblioteca que monta `.xlsx` no sistema de design da skill (paleta, células de entrada, listas suspensas, formatação condicional, cartões de indicador, validador de fórmula). `--demo saida.xlsx` gera um exemplo |
| `scripts/modelo_painel_seletor_de_periodo.py` | Painel pronto: seletores de ano, mês e comparação, acumulado do ano, mês a mês, dia a dia, histórico de anos, grade mês × ano, aba Verificações. `saida.xlsx --dados-ficticios` |
| `scripts/auditar_planilha.py` | Audita um `.xlsx` exportado e grava um relatório em Markdown. Mascara e-mail, telefone, CPF e CNPJ |
| `scripts/traduzir_formula.py` | Traduz fórmulas entre inglês com vírgula (`.xlsx`), inglês com ponto e vírgula (Apps Script) e português |
| `scripts/testes_traduzir_formula.py` | 22 testes do tradutor |
| `assets/script-construtor-modelo.gs` | Modelo de script construtor para o Apps Script, que pode rodar várias vezes sem duplicar nada |
| `references/` | 8 estudos: localidade e armadilhas de funções, regras de interface, sistema de design e antipadrões, filtros por período, métricas de funil, Apps Script, rotas de criação, limites e Gemini |
| `evals/evals.json` | Pedidos de teste com critérios de aprovação |
| `exemplos/` | A planilha de exemplo com erros e o relatório da auditoria |
| `docs/` | Imagens do README (inglês e português) |

**O que a skill gera durante o uso:** arquivos `.xlsx` (para importar, ou enviados ao Google Drive se o conector estiver ligado), relatórios de auditoria em Markdown e código de Apps Script para você colar. Quando você pede um ajuste pontual, ela muda só aquilo e aponta o resto.

**Arquivo opcional e privado:** se você criar `references/padroes-das-planilhas-do-usuario.md` descrevendo as suas próprias planilhas (layout, métricas, erros que se repetem), a skill lê esse arquivo no modo de remodelar. Ele está no `.gitignore`, para nunca ser publicado por engano.

## Limites

- Arquivo Excel puro que vai continuar no Excel: use uma skill de Excel.
- O auditor pega erros de estrutura (valor digitado, média de razões, constante escondida, busca frágil, número como texto). Ele não pega uma fórmula errada do mesmo jeito em todas as linhas: o Claude revisa as fórmulas-chave à mão.
- Valores de referência do mercado brasileiro de infoprodutos são quase todos sem validação, e a skill avisa isso.

## Autor

**Hackers Do Marketing**

## Licença

[MIT](LICENSE)
