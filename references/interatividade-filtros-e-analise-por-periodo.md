# Estudo: interatividade avançada e análise por período no Google Planilhas

Data da pesquisa: 6 de outubro de 2026. Método "estudador": fontes Ouro primeiro (Central de Ajuda do Google Documentos em support.google.com/docs, referência do Apps Script em developers.google.com/apps-script, referência da interface de programação do Planilhas em developers.google.com/workspace/sheets, blog oficial workspaceupdates.googleblog.com), triangulação com três ou mais fontes independentes quando não há Ouro, modo de contradição e busca por ausência. Nada foi criado, alterado ou apagado no Google Drive do usuário: pesquisa somente na web.

Este estudo complementa `estudo-google-planilhas-e-apps-script.md` (funções, localidade, limites) e `estudo-design-interface-planilhas.md`. Onde um ponto já estava lá, aqui só aparece o que muda ou se aprofunda.

---

## 0. Legenda, glossário, convenções e achados que governam o resto

### 0.1 Escala de certeza

- **[Absoluta]**: afirmado por fonte Ouro (documentação oficial do Google) de forma direta.
- **[Forte]**: três ou mais fontes independentes convergem, ou fonte oficial indireta somada a fontes da comunidade.
- **[Fraca]**: uma ou duas fontes não oficiais, ou dedução técnica razoável sem teste.
- **[Popular]**: repetido amplamente em tutoriais, sem fonte oficial nem teste controlado.
- **[Indeterminado]**: fontes ausentes ou conflitantes; exige teste numa célula viva antes de a skill afirmar.

### 0.2 Glossário de siglas e termos

- **API**: interface de programação de aplicações. "Sheets API" = interface de programação do Google Planilhas, chamada pelo Apps Script por meio do "serviço avançado Sheets".
- **ISO 8601**: norma da Organização Internacional de Normalização para datas; define a "semana ISO" (começa na segunda-feira; a semana 1 é a que contém a primeira quinta-feira do ano).
- **CPC**: custo por clique = Investimento ÷ Cliques.
- **CPA**: custo por aquisição = Investimento ÷ Vendas.
- **ROAS**: retorno sobre o investimento em anúncios = Faturamento ÷ Investimento.
- **Ticket médio**: Faturamento ÷ Vendas.
- **Taxa de conversão**: Vendas ÷ Cliques.
- **URL**: endereço de uma página na web.
- **JSON**: formato de texto para dados estruturados usado nos pedidos à interface de programação.
- **Acumulado do ano**: soma de 1º de janeiro até uma data de corte (em inglês, "year to date").
- **Segmentação de dados**: o objeto "slicer" do Planilhas (Dados > Adicionar uma segmentação).
- **Visualização de filtro**: "filter view" (Dados > Visualizações de filtro).
- **Tabela dinâmica**: "pivot table".
- **Gráfico de indicador**: "scorecard chart".
- **Matriz espalhada**: resultado de uma fórmula que ocupa várias células (por exemplo FILTER, QUERY, SEQUENCE).

### 0.3 Convenções de escrita das fórmulas deste estudo

1. Toda fórmula aparece em duas versões, ambas com **ponto e vírgula** como separador de argumentos (localidade Brasil):
   - **Inglês**: nomes canônicos (os que funcionam em Apps Script, na interface de programação e na interface do usuário com a opção "Sempre usar nomes de função em inglês").
   - **Português do Brasil**: nomes exibidos com a conta em português. Nomes que ficam iguais nas duas versões (QUERY, FILTER, SORT, UNIQUE, SEQUENCE, LET, LAMBDA, MAP, BYROW, BYCOL, MAKEARRAY, HSTACK, VSTACK, SWITCH, XMATCH, SPLIT, CHOOSECOLS, SUBTOTAL, WEEKNUM, WEEKDAY, TEXTJOIN, ARRAYFORMULA) estão de acordo com a lista oficial em português; ver a contradição C2 sobre os nomes com fontes divergentes (FIMMÊS/EOMONTH, INDIRETO/INDIRECT, MAPEAR/MAP, SOMASES/SUMIFS).
2. Em matriz literal com vírgula decimal: `\` separa colunas e `;` separa linhas (`={"Dia"\"Semana"}`). Quando possível uso HSTACK e VSTACK, que evitam a barra invertida.
3. Dentro da string de uma QUERY, as palavras-chave são sempre em inglês e números usam ponto decimal; o `;` só vale fora da string. [Absoluta para palavras-chave; Forte para o resto, ver estudo anterior]
4. Datas dentro de critérios de SUMIFS: concatenar o número de série (`">="&L3`) e não o texto da data. Isso evita qualquer dependência de formato de data da localidade. [Forte]
5. **O Google Planilhas não tem o operador `#` de referência a matriz espalhada** do Excel (`B23#`). Para referenciar o resultado espalhado, aponte o intervalo inteiro que ele ocupa (`B23:B34`) ou reconstrua dentro de LET. [Forte: ausência na lista oficial de operadores e nas referências de LET/MAP; comunidade]

### 0.4 Base de exemplo usada em todo o estudo

Aba **Base**, uma linha por dia: A `Data`, B `Investimento`, C `Cliques`, D `Vendas`, E `Faturamento`, e colunas auxiliares calculadas F `Ano`, G `Mes`, H `InicioMes`, I `InicioSemana`. Intervalos nomeados (Dados > Intervalos nomeados), todos fechados até a linha 40 000 (mais de cem anos de linhas diárias; aumente se a base tiver várias linhas por dia):

| Nome | Intervalo |
|---|---|
| `bData` | `Base!A2:A40000` |
| `bInv` | `Base!B2:B40000` |
| `bCli` | `Base!C2:C40000` |
| `bVen` | `Base!D2:D40000` |
| `bFat` | `Base!E2:E40000` |
| `bAno` | `Base!F2:F40000` |
| `bMes` | `Base!G2:G40000` |
| `bIniMes` | `Base!H2:H40000` |
| `bIniSem` | `Base!I2:I40000` |

Por que intervalos fechados e nomeados: a orientação oficial de desempenho manda usar intervalo fechado (`A1:A10`) em vez de aberto (`A:A`) porque o Planilhas lê todas as linhas do intervalo aberto [Absoluta: https://support.google.com/docs/answer/12159115]; o nome deixa a fórmula legível e permite aumentar o limite num lugar só.

### 0.5 Os doze achados que mais mudam o comportamento de um modelo de linguagem

1. **Segmentação de dados não filtra fórmulas.** Ela filtra gráficos e tabelas dinâmicas da mesma aba que usam o mesmo conjunto de dados; "não se aplica a fórmulas" que usam esses dados. [Absoluta: https://support.google.com/docs/answer/9245556] Mas, quando a segmentação está **na mesma aba dos dados**, ela oculta as linhas, e `SUBTOTAL` com códigos 1 a 11 e 101 a 111 ignora essas linhas. [Forte: duas páginas da InfoInspired atualizadas em 2026 e a regra oficial de SUBTOTAL] Daí o contorno da receita R20.
2. **Seletor em célula é estado compartilhado.** Uma lista suspensa numa célula muda o painel **para todos** que estão com a planilha aberta, e quem só tem permissão de leitura **não consegue mudar o seletor**. Já a segmentação de dados pode ser ajustada por qualquer pessoa com acesso e a mudança fica visível só para quem mexeu, a menos que vire padrão; visualização de filtro aplicada também é só de quem aplica. [Absoluta: tabela "Filters, filter views & slicers" em https://support.google.com/docs/answer/9245556] Isso decide a arquitetura do painel (seção 1, matriz M1).
3. **Lista suspensa não aceita fórmula como origem.** "Lista suspensa de um intervalo" exige um intervalo em notação A1; digitar `=INDIRECT(G2)` é recusado com "Insira um intervalo válido". Lista dependente = intervalo auxiliar calculado por FILTER (ou por INDIRECT numa célula auxiliar). [Forte: referência oficial `ONE_OF_RANGE` "o valor precisa ser um intervalo válido em notação A1" e `ONE_OF_LIST` "fórmulas não são suportadas" em https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/other ; Sheets Bootcamp março de 2026; vídeo da Comunidade do Google Documentos de maio de 2024; Xelplus; InfoInspired]
4. **QUERY divide agregados sim.** `select G, sum(D)/sum(C) ... group by G` é válido: operadores aritméticos funcionam "sobre qualquer coisa que resulte num único número (inclusive a saída de funções de agregação)", e **divisão por zero devolve nulo** (célula vazia), não erro. [Absoluta: https://developers.google.com/chart/interactive/docs/querylanguage]
5. **Métrica que é razão se agrega como razão de somas**, nunca como média das razões diárias (R22). Na tabela dinâmica isso é o campo calculado `=SUM(Vendas)/SUM(Cliques)` com "Resumir por: Personalizado". [Absoluta para o campo calculado: https://support.google.com/docs/answer/1272900]
6. **`month()` dentro da QUERY é base zero** (janeiro = 0). Use `month(A)+1` em select, group by e pivot, ou uma coluna auxiliar de mês. [Absoluta]
7. **Filtro da tabela dinâmica aceita referência de célula.** "Ao filtrar por condição, você pode inserir um valor, uma referência de célula ou um campo dos dados", por exemplo `=Página1!A1`. A tabela dinâmica pode, portanto, obedecer a um seletor de célula. [Absoluta: https://support.google.com/docs/answer/7572895]
8. **Agrupamento por data na tabela dinâmica** tem 15 regras, incluindo `YEAR`, `MONTH`, `YEAR_MONTH`, `QUARTER`, `YEAR_QUARTER`, `DAY_OF_WEEK`, `YEAR_MONTH_DAY`; anos nas colunas e meses nas linhas = dois agrupamentos do mesmo campo de data. [Absoluta: https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/pivot-tables]
9. **Gráficos ignoram linhas e colunas ocultas por padrão** (`IGNORE_BOTH` é o padrão), o que inclui linhas escondidas por filtro, segmentação, agrupamento recolhido ou ocultação manual; o editor oferece incluir dados ocultos e filtrados desde 2015. [Absoluta: https://developers.google.com/apps-script/reference/charts/chart-hidden-dimension-strategy ; https://workspaceupdates.googleblog.com/2015/08/include-hidden-and-filtered-data-in.html]
10. **Título de gráfico não se liga a célula** nativamente; contorne com o cabeçalho da série (que vira o nome na legenda e pode ser fórmula), com texto numa célula acima do gráfico ou com Apps Script. [Forte: Ben Collins, Spreadsheet Daddy de setembro de 2026, ausência na ajuda oficial de títulos https://support.google.com/docs/answer/63824]
11. **Filtro por data inclusivo "entre" não existe para filtros na interface de programação**: `DATE_BETWEEN`, `DATE_ON_OR_AFTER` e `DATE_ON_OR_BEFORE` são "suportados por validação de dados" apenas; filtros aceitam `DATE_BEFORE`, `DATE_AFTER`, `DATE_EQ` e `CUSTOM_FORMULA`. Para "de tal data até tal data" em filtro, visualização de filtro ou segmentação por código, use fórmula personalizada. [Absoluta: enum ConditionType]
12. **SUMIFS dentro de ARRAYFORMULA não se expande** para vários critérios; use MAP, BYROW ou MAKEARRAY com LAMBDA. [Forte: InfoInspired, Ben Collins, comunidade; comportamento conhecido]

---


> **Correção por teste empírico (6 de outubro de 2026):** a versão original deste estudo usava nomes `a0`, `a1` e `s0` dentro de LET. Numa planilha viva, `a1` é interpretado como a célula A1 e a fórmula inteira dá erro. Os nomes foram trocados por `anoIni`, `anoFim` e `semIni`. Regra: **nomes de LET e de parâmetros de LAMBDA nunca podem parecer referência de célula** (letras seguidas de número, como `a1`, `ab12`, `x2`), nem parecer notação R1C1. [Absoluta para a regra de nomes de funções nomeadas, https://support.google.com/docs/answer/12504534 ; observado em planilha viva para LET]

## 1. Padrões prontos (receitas)

### M1. Matriz: o que esconde o quê, quem vê e o que reage

| Recurso | Quem vê a mudança | Precisa de edição para usar? | Afeta fórmulas comuns (SUMIFS, FILTER, QUERY) | Afeta SUBTOTAL | Afeta gráficos | Afeta tabelas dinâmicas |
|---|---|---|---|---|---|---|
| Seletor em célula (lista suspensa, caixa de seleção) | Todos | Sim (leitor não altera) | Sim, se as fórmulas leem a célula | Sim, pelo mesmo caminho | Sim, se o gráfico lê o resultado das fórmulas | Só se o filtro da tabela dinâmica referenciar a célula |
| Filtro comum | Todos | Sim para criar e mudar | Não | Sim (linhas filtradas nunca entram) | Sim (ignora linhas ocultas por padrão) | Não |
| Visualização de filtro | Só quem aplicou | Leitor cria temporária; salvar exige edição | Não | [Indeterminado] (lacuna L1) | [Indeterminado] para gráficos de outros usuários | Não |
| Segmentação de dados | Só quem mexeu, até "definir como padrão" | Qualquer pessoa com acesso ajusta; criar ou remover exige edição | Não ("não se aplica a fórmulas") | Sim quando a segmentação está na mesma aba dos dados [Forte]; por usuário: [Indeterminado] | Sim (gráficos da mesma aba e mesmo conjunto de dados) | Sim (se "aplicar às tabelas dinâmicas", padrão verdadeiro) |
| Agrupamento de linhas recolhido (+/−) | Todos | Sim | Não | Só códigos 101 a 111 | Sim (linhas ocultas somem do gráfico) | Não |
| Ocultar linhas (menu ou script) | Todos | Sim | Não | Só códigos 101 a 111 | Sim | Não |
| Fórmula alternada por caixa (`IF(caixa; FILTER(...); "")`) | Todos | Sim | É a própria fórmula | — | Sim, se o gráfico lê esse intervalo | — |
| Visualização "agrupar por" das Tabelas | Só quem usa a visualização | Leitor usa temporária | Não [Fraca] | [Indeterminado] | [Indeterminado] | Não |

Fontes: https://support.google.com/docs/answer/9245556 (tabela oficial de visibilidade e permissões) [Absoluta]; https://support.google.com/docs/answer/3093649 (SUBTOTAL) [Absoluta]; https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/sheets (`applyToPivotTables` "padrão verdadeiro") [Absoluta]; https://infoinspired.com/google-docs/spreadsheet/use-slicer-in-google-sheets/ e https://infoinspired.com/google-docs/spreadsheet/subtotal-function-in-google-sheets-a-complete-guide/ (segmentação na mesma aba oculta linhas; SUBTOTAL reage) [Forte por convergência com a regra oficial]; https://support.google.com/docs/answer/14239833 (visualizações das Tabelas "sem afetar o que os outros veem") [Absoluta].

**Regra de arquitetura para a skill** [Forte, dedução das linhas acima]:
- Público que **edita** (dono, equipe pequena, uma pessoa por vez): seletores em célula + fórmulas (receitas R1 a R15) dão o painel mais rico (ano anterior, acumulado comparável, média histórica).
- Público que **só lê** ou muitas pessoas ao mesmo tempo: segmentações de dados + tabelas dinâmicas + gráficos, porque cada leitor filtra sem atrapalhar os outros; fórmulas só respondem por meio de SUBTOTAL (R20).
- Alternativa para muitos editores simultâneos: uma cópia por pessoa, ou uma aba de painel por pessoa (cada aba com seus seletores) lendo a mesma base.

---

### R1. Lista de anos para o seletor

**Objetivo**: alimentar a lista suspensa de Ano com os anos que existem na base, do mais recente para o mais antigo.

**Estrutura**: aba `Listas`, A1 = "Anos", fórmula em A2; validação da célula `Painel!B2` = "Lista suspensa de um intervalo" `Listas!A2:A60`.

**Opção 1, anos que realmente têm dados**
- Inglês: `=SORT(UNIQUE(FILTER(bAno;bAno<>"")); 1; FALSE)`
- Português do Brasil: `=SORT(UNIQUE(FILTER(bAno;bAno<>"")); 1; FALSO)`

**Opção 2, todos os anos entre o primeiro e o último (sem buracos)**
- Inglês: `=SEQUENCE(YEAR(MAX(bData))-YEAR(MIN(bData))+1; 1; YEAR(MAX(bData)); -1)`
- Português do Brasil: `=SEQUENCE(ANO(MÁXIMO(bData))-ANO(MÍNIMO(bData))+1; 1; ANO(MÁXIMO(bData)); -1)`

**Armadilhas**
- A validação aponta para um intervalo fixo maior que a lista (`A2:A60`); células vazias no fim não aparecem como opção. [Popular]
- UNIQUE diferencia maiúsculas e minúsculas e trata texto "2025" diferente do número 2025: a coluna Ano tem de ser numérica. [Absoluta para UNIQUE; Forte para o efeito]
- Ano escolhido e depois sumido da base (dados apagados) fica marcado como inválido (triângulo vermelho), mas o valor permanece. [Popular]
- Se a base estiver vazia, MIN e MAX devolvem 0 e a sequência começa em 1899; proteja com `IF(COUNT(bData)=0;"";...)` (`SE(CONT.NÚM(bData)=0;"";...)`).

**Certeza**: [Absoluta] para SORT, UNIQUE, FILTER e SEQUENCE com passo negativo (sintaxe `SEQUENCE(linhas; colunas; início; passo)`); [Forte] para o padrão.
**Fontes**: https://support.google.com/docs/answer/3093197 ; https://support.google.com/docs/answer/10522653 ; https://support.google.com/docs/answer/9368244

---

### R2. Lista de meses com "Ano inteiro" e número do mês escolhido

**Estrutura**: `Listas!B2` = "Ano inteiro", `Listas!B3:B14` = Janeiro … Dezembro (digitados, com inicial maiúscula). Validação de `Painel!B3` = "Lista suspensa de um intervalo" `Listas!B2:B14`. Célula auxiliar `Painel!L2` = número do mês (0 = ano inteiro).

- Inglês: `=IF($B$3="Ano inteiro"; 0; MATCH($B$3; Listas!$B$3:$B$14; 0))`
- Português do Brasil: `=SE($B$3="Ano inteiro"; 0; CORRESP($B$3; Listas!$B$3:$B$14; 0))`

Gerar os nomes por fórmula (sai em minúsculas na localidade Brasil, "janeiro"):
- Inglês: `=MAP(SEQUENCE(12); LAMBDA(m; TEXT(DATE(2000; m; 1); "mmmm")))`
- Português do Brasil: `=MAP(SEQUENCE(12); LAMBDA(m; TEXTO(DATA(2000; m; 1); "mmmm")))`

**Armadilhas**: digitar os nomes evita depender do idioma da localidade e permite a inicial maiúscula; se a localidade da planilha mudar para inglês, `TEXT(...;"mmmm")` passa a devolver "January" e a comparação com a lista quebra. [Absoluta para `mmmm` seguir a localidade: https://developers.google.com/workspace/sheets/api/guides/formats]
**Certeza**: [Forte].

---

### R3. Janela do período escolhido (início, fim, data de corte)

**Objetivo**: transformar Ano + Mês num par de datas que todas as fórmulas usam, e permitir "comparar só até a data de corte" (período em andamento).

**Estrutura** (aba Painel, coluna L oculta ou agrupada):

| Célula | Significado | Inglês | Português do Brasil |
|---|---|---|---|
| L2 | Número do mês (R2) | ver R2 | ver R2 |
| L3 | Início | `=IF($L$2=0; DATE($B$2;1;1); DATE($B$2;$L$2;1))` | `=SE($L$2=0; DATA($B$2;1;1); DATA($B$2;$L$2;1))` |
| L4 | Fim natural | `=IF($L$2=0; DATE($B$2;12;31); EOMONTH($L$3;0))` | `=SE($L$2=0; DATA($B$2;12;31); FIMMÊS($L$3;0))` |
| L5 | Última data com dados | `=MAX(bData)` | `=MÁXIMO(bData)` |
| L6 | Fim efetivo (corte) | `=IF($B$6; MIN($L$4;$L$5); $L$4)` | `=SE($B$6; MÍNIMO($L$4;$L$5); $L$4)` |

`B6` é uma caixa de seleção "Comparar só até a última data com dados".

**Armadilhas**
- Use a **última data com dados** (`MAX(bData)`) como corte, não `TODAY()`: base carregada com um dia de atraso faria o período atual parecer pior que o anterior. [Forte, dedução; prática comum de relatórios]
- Se o período escolhido estiver inteiro no futuro, L6 < L3 e todas as somas dão 0; mostre um aviso (`IF($L$6<$L$3;"Sem dados neste período";"")`).
- `TODAY()` é volátil; se precisar, use numa única célula e referencie. [Absoluta: https://support.google.com/docs/answer/12159115]
- DATE corrige silenciosamente mês 13 ou dia 32 (`DATE(1969;13;1)` = 1/1/1970): não confie em DATE para validar entrada. [Absoluta: https://support.google.com/docs/answer/3092969]

**Certeza**: [Absoluta] para as funções; [Forte] para o padrão.

---

### R4. SUMIFS por intervalo de datas

- Inglês: `=SUMIFS(bFat; bData; ">="&$L$3; bData; "<="&$L$6)`
- Português do Brasil: `=SOMASES(bFat; bData; ">="&$L$3; bData; "<="&$L$6)`

Contar dias com venda no período:
- Inglês: `=COUNTIFS(bData; ">="&$L$3; bData; "<="&$L$6; bVen; ">0")`
- Português do Brasil: `=CONT.SES(bData; ">="&$L$3; bData; "<="&$L$6; bVen; ">0")`

**Armadilhas**
- `">="&L3` concatena o número de série (por exemplo ">=46023"), que funciona em qualquer localidade; **não** concatene `TEXT(L3;"dd/mm/yyyy")`. [Forte]
- Se a coluna Data tiver hora (importações de plataformas de pagamento costumam trazer), `"<="&L6` corta o último dia depois da meia-noite. Use `"<"&L6+1` ou limpe a hora na base com `INT`. [Forte]
- Data guardada como texto ("05/03/2026" alinhado à esquerda) não entra em nenhum critério de data. Teste: `=COUNT(bData)` deve igualar `=COUNTA(bData)`. [Forte]
- SUMIFS não se expande com ARRAYFORMULA (achado 12).

**Certeza**: [Absoluta] para a sintaxe; [Forte] para as armadilhas.
**Fontes**: https://support.google.com/docs/answer/3238496 (SOMASES em português); https://infoinspired.com/google-docs/spreadsheet/sumifs-array-formula-expanding/

---

### R5. FILTER por intervalo de datas (com proteção contra resultado vazio)

Listar as linhas do período:
- Inglês: `=IFERROR(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); "Sem linhas no período")`
- Português do Brasil: `=SEERRO(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); "Sem linhas no período")`

Somar com FILTER (útil quando o critério é OU, ver R18):
- Inglês: `=SUM(IFERROR(FILTER(bFat; bData>=$L$3; bData<=$L$6); 0))`
- Português do Brasil: `=SOMA(SEERRO(FILTER(bFat; bData>=$L$3; bData<=$L$6); 0))`

**Armadilhas**: FILTER sem resultado devolve `#N/A` e não tem terceiro argumento "se vazio" como no Excel. Condições múltiplas separadas por `;` são "E"; para "OU" some as condições. Todas as condições precisam ter o mesmo número de linhas do intervalo. [Absoluta: https://support.google.com/docs/answer/3093197]
**Certeza**: [Absoluta].

---

### R6. QUERY com datas vindas de célula

- Inglês e português do Brasil (QUERY não se traduz; só TEXT vira TEXTO):
  - Inglês: `=QUERY(Base!A1:E40000; "select A, sum(E) where A >= date '"&TEXT($L$3;"yyyy-mm-dd")&"' and A <= date '"&TEXT($L$6;"yyyy-mm-dd")&"' group by A label sum(E) 'Faturamento'"; 1)`
  - Português do Brasil: `=QUERY(Base!A1:E40000; "select A, sum(E) where A >= date '"&TEXTO($L$3;"yyyy-mm-dd")&"' and A <= date '"&TEXTO($L$6;"yyyy-mm-dd")&"' group by A label sum(E) 'Faturamento'"; 1)`

Por mês do ano escolhido (mês base zero corrigido):
- `=QUERY(Base!A1:E40000; "select month(A)+1, sum(E) where year(A) = "&$B$2&" group by month(A)+1 label month(A)+1 'Mês', sum(E) 'Faturamento'"; 1)`

Por ano e mês com colunas auxiliares (mais simples e mais rápido de ler):
- `=QUERY(Base!A1:G40000; "select G, sum(E) where F = "&$B$2&" group by G label G 'Mês', sum(E) 'Faturamento'"; 1)`

**Armadilhas**
- Literal de data **sempre** `date 'aaaa-mm-dd'` (escrito `yyyy-mm-dd` em TEXT). [Absoluta: https://developers.google.com/chart/interactive/docs/querylanguage]
- `month()` é base zero; `quarter()` e `dayOfWeek()` são base um (domingo = 1). [Absoluta]
- QUERY só devolve meses que têm dados: mês sem venda **some** da tabela, em vez de aparecer com zero. Para grade completa use R15. [Forte, consequência direta de "group by cria uma linha por combinação distinta"]
- Coluna com tipos misturados: o tipo majoritário vence e os demais viram nulo. [Absoluta: https://support.google.com/docs/answer/3093343]
- Não existe `having`: agregados não podem aparecer em `where`; filtre o resultado com outra QUERY por fora usando `Col1`, `Col2`. [Absoluta]

**Certeza**: [Absoluta] para a linguagem; [Forte] para os padrões com célula.

---

### R7. Mesmo período do ano anterior (com regra de fim de mês e 29 de fevereiro)

**Objetivo**: janela de comparação exatamente um ano antes, sem perder nem duplicar o dia 29 de fevereiro.

**Regra**: o início desloca com `EDATE(início; -12)`; o fim desloca com `EOMONTH(fim; -12)` quando o fim é o último dia do mês, senão com `EDATE(fim; -12)`.

| Célula | Inglês | Português do Brasil |
|---|---|---|
| L8 (início da comparação) | `=EDATE($L$3; -12)` | `=DATAM($L$3; -12)` |
| L9 (fim da comparação) | `=IF($L$6=EOMONTH($L$6;0); EOMONTH($L$6;-12); EDATE($L$6;-12))` | `=SE($L$6=FIMMÊS($L$6;0); FIMMÊS($L$6;-12); DATAM($L$6;-12))` |

Por que a regra do fim de mês: `EDATE` leva 31 de janeiro + 1 mês para o último dia de fevereiro (28 ou 29). [Forte: The Bricks; comportamento idêntico documentado no Excel e no DAX; documentação oficial do Google silenciosa: https://support.google.com/docs/answer/3092974] Logo:
- Fevereiro de 2028 inteiro (fim 29/02/2028) → `EDATE` daria 28/02/2027 (correto por acaso) e `EOMONTH` também; sem problema.
- Fevereiro de 2029 inteiro (fim 28/02/2029) contra 2028 → `EDATE` daria 28/02/2028 e **perderia o dia 29/02/2028**; `EOMONTH(...;-12)` dá 29/02/2028. Por isso a regra.

Comparação **dia a dia** (tabela diária): o dia 29/02 não tem par; `EDATE(29/02/2028;-12)` = 28/02/2027, que já é o par de 28/02/2028, e o dia seria contado duas vezes. Trate:
- Inglês: `=IF(AND(MONTH(x)=2; DAY(x)=29); ""; SUMIFS(bFat; bData; EDATE(x;-12)))`
- Português do Brasil: `=SE(E(MÊS(x)=2; DIA(x)=29); ""; SOMASES(bFat; bData; DATAM(x;-12)))`

**Variante "mesmo dia da semana"** (varejo, onde sábado vende diferente de terça): compare com `x-364` (52 semanas antes, mesmo dia da semana). [Popular: prática de calendário de varejo; dedução aritmética Absoluta: 364 = 52 × 7]

**Certeza**: [Forte] para EDATE no fim de mês; [Absoluta] para EOMONTH devolver o último dia do mês calculado (https://support.google.com/docs/answer/3093044).

---

### R8. Período anterior (mês anterior ou ano anterior conforme o seletor)

**Regra**: deslocamento em meses `k` = 12 quando o seletor está em "Ano inteiro", 1 quando um mês está escolhido; mesma regra de fim de mês de R7.

| Célula | Inglês | Português do Brasil |
|---|---|---|
| L7 (k) | `=SWITCH($B$5; "Ano anterior"; 12; "Período anterior"; IF($L$2=0;12;1); 0)` | `=SWITCH($B$5; "Ano anterior"; 12; "Período anterior"; SE($L$2=0;12;1); 0)` |
| L8 | `=IF($L$7=0; ""; EDATE($L$3; -$L$7))` | `=SE($L$7=0; ""; DATAM($L$3; -$L$7))` |
| L9 | `=IF($L$7=0; ""; IF($L$6=EOMONTH($L$6;0); EOMONTH($L$6;-$L$7); EDATE($L$6;-$L$7)))` | `=SE($L$7=0; ""; SE($L$6=FIMMÊS($L$6;0); FIMMÊS($L$6;-$L$7); DATAM($L$6;-$L$7)))` |

Com isso L8:L9 serve tanto para "Ano anterior" quanto para "Período anterior" (R7 vira caso particular com k = 12). k = 0 significa "Nenhum" ou "Média dos anos anteriores" (tratado em R9).

**Armadilha**: "período anterior" de um mês parcial (1 a 15 de março, corte ligado) compara com 1 a 15 de fevereiro, que é o comportamento desejado; de um mês inteiro de 31 dias compara com um mês de 28 a 30 dias. Para comparar mesma quantidade de dias, use `L3-(L6-L3+1)` até `L3-1`. [Forte, aritmética]
**Certeza**: [Forte].

---

### R9. Média dos anos anteriores (mesma janela em cada ano)

**Objetivo**: comparar o período escolhido com a média do mesmo período em todos os anos anteriores que existem por inteiro na base.

| Célula | Inglês | Português do Brasil |
|---|---|---|
| L10 (primeira data) | `=MIN(bData)` | `=MÍNIMO(bData)` |
| L11 (quantos anos anteriores têm a janela inteira na base) | `=MAX(0; $B$2-YEAR($L$10)-IF(DATE(YEAR($L$10); MONTH($L$3); 1)<$L$10; 1; 0))` | `=MÁXIMO(0; $B$2-ANO($L$10)-SE(DATA(ANO($L$10); MÊS($L$3); 1)<$L$10; 1; 0))` |

Conferência de L11: base começando em 15/08/2022, ano escolhido 2026. Com "Ano inteiro" (início 01/01): 2026 − 2022 = 4, menos 1 porque 01/01/2022 é anterior a 15/08/2022 → 3 anos (2023, 2024, 2025). Com "Setembro": 01/09/2022 já está na base → 4 anos (2022 a 2025). [Absoluta, aritmética]

Valor de comparação (exemplo Faturamento):
- Inglês:
```
=IF($L$11=0; "";
  AVERAGE(MAP(SEQUENCE($L$11); LAMBDA(i;
    SUMIFS(bFat; bData; ">="&EDATE($L$3;-12*i);
                 bData; "<="&IF($L$6=EOMONTH($L$6;0); EOMONTH($L$6;-12*i); EDATE($L$6;-12*i)))))))
```
- Português do Brasil:
```
=SE($L$11=0; "";
  MÉDIA(MAP(SEQUENCE($L$11); LAMBDA(i;
    SOMASES(bFat; bData; ">="&DATAM($L$3;-12*i);
                  bData; "<="&SE($L$6=FIMMÊS($L$6;0); FIMMÊS($L$6;-12*i); DATAM($L$6;-12*i)))))))
```

**Armadilhas**
- Ano anterior que começou no meio da janela (primeiro ano da base começou em agosto e a janela é o ano inteiro) puxaria a média para baixo; por isso L11 só conta anos cuja janela começa depois da primeira data. [Forte, dedução]
- Para métrica de razão, a "média dos anos" deve ser **razão das médias das somas** (soma do numerador ÷ soma do denominador em todos os anos), não média das razões anuais (R22). [Forte]
- Cada MAP chama SUMIFS uma vez por ano: barato. [Fraca: limite de cerca de 2 milhões de chamadas por célula, https://sheets.wiki/concept/Calculation-limits]

**Certeza**: [Forte] para o padrão. Todas as chamadas de EDATE e EOMONTH aqui recebem um único valor por vez (dentro de MAP), de propósito: se EDATE aceita matriz dentro de ARRAYFORMULA no Google não foi confirmado (lacuna L15); EOMONTH dentro de ARRAYFORMULA aparece funcionando em exemplo da InfoInspired.

---

### R10. Acumulado do ano até a mesma data (comparável)

**Objetivo**: "de 1º de janeiro até hoje" contra "de 1º de janeiro do ano passado até o mesmo dia do ano passado".

| Célula | Inglês | Português do Brasil |
|---|---|---|
| L13 (corte do ano escolhido) | `=IF($B$6; MIN(DATE($B$2;12;31); $L$5); DATE($B$2;12;31))` | `=SE($B$6; MÍNIMO(DATA($B$2;12;31); $L$5); DATA($B$2;12;31))` |
| L14 (corte equivalente no ano anterior) | `=IF($L$13=EOMONTH($L$13;0); EOMONTH($L$13;-12); EDATE($L$13;-12))` | `=SE($L$13=FIMMÊS($L$13;0); FIMMÊS($L$13;-12); DATAM($L$13;-12))` |
| Acumulado atual | `=SUMIFS(bFat; bData; ">="&DATE($B$2;1;1); bData; "<="&$L$13)` | `=SOMASES(bFat; bData; ">="&DATA($B$2;1;1); bData; "<="&$L$13)` |
| Acumulado anterior comparável | `=SUMIFS(bFat; bData; ">="&DATE($B$2-1;1;1); bData; "<="&$L$14)` | `=SOMASES(bFat; bData; ">="&DATA($B$2-1;1;1); bData; "<="&$L$14)` |

**Variante por número de dias** (mesmo "dia do ano"): `DATE($B$2-1;1;1) + ($L$13 - DATE($B$2;1;1))`. Difere da versão por data em um dia depois de fevereiro quando um dos anos é bissexto; escolha uma e escreva a regra no painel. [Absoluta, aritmética]

**Armadilha clássica**: comparar o acumulado do ano corrente (até ontem) com o ano anterior **inteiro** faz qualquer ano em andamento parecer queda. O total da tabela mensal (R15) deve usar o acumulado comparável, não a soma da coluna inteira do ano anterior. [Forte]
**Certeza**: [Forte].

---

### R11. Variação percentual segura

**Regra**: denominador zero não é erro nem "infinito": é "novo" (ou vazio); denominador negativo (lucro, saldo) exige `ABS`; taxas (conversão) comparam em **pontos percentuais**, não em variação percentual da taxa.

Variação de soma (Período em B, Comparação em C):
- Inglês: `=IF(OR(B10=""; C10=""); ""; IF(C10=0; IF(B10=0; 0; "novo"); (B10-C10)/ABS(C10)))`
- Português do Brasil: `=SE(OU(B10=""; C10=""); ""; SE(C10=0; SE(B10=0; 0; "novo"); (B10-C10)/ABS(C10)))`

Diferença de taxa em pontos percentuais:
- Inglês: `=IF(OR(B15=""; C15=""); ""; (B15-C15)*100)` com formato numérico `+0.00" pontos percentuais";-0.00" pontos percentuais"`
- Português do Brasil: `=SE(OU(B15=""; C15=""); ""; (B15-C15)*100)` com o mesmo padrão de formato (padrões são sempre escritos na notação en_US e exibidos com vírgula na localidade Brasil). [Absoluta: https://developers.google.com/workspace/sheets/api/guides/formats]

Na QUERY, a divisão por zero já devolve nulo (achado 4).

**Certeza**: [Forte] para a regra; [Absoluta] para os formatos.

---

### R12. Semana: ISOWEEKNUM, WEEKNUM e ano ISO

| Função | Começa em | Semana 1 | Observação |
|---|---|---|---|
| `WEEKNUM(data)` ou tipo 1 | domingo | a que contém 1º de janeiro (sistema 1) | padrão |
| `WEEKNUM(data;2)` ou 11 | segunda | sistema 1 | |
| `WEEKNUM(data;21)` | segunda | a que contém a primeira quinta-feira (sistema 2 = ISO 8601) | igual a ISOWEEKNUM |
| `ISOWEEKNUM(data)` (`NÚMSEMANAISO`) | segunda | ISO 8601 | 29 a 31 de dezembro podem ser semana 1; 1 a 3 de janeiro podem ser 52 ou 53 |

[Absoluta: https://support.google.com/docs/answer/3294949 ; https://support.google.com/docs/answer/7368793]

Exemplos verificados por cálculo (ISO 8601): 30/12/2024 = semana 1 de **2025**; 01/01/2027 = semana 53 de **2026**; 03/01/2021 = semana 53 de 2020. Logo **`YEAR(data)` não é o ano da semana ISO.** [Absoluta, aritmética]

Ano ISO (ano da quinta-feira da semana):
- Inglês: `=YEAR(A2-WEEKDAY(A2;2)+4)`
- Português do Brasil: `=ANO(A2-WEEKDAY(A2;2)+4)`

Chave de semana ordenável ("2026-S05"):
- Inglês: `=YEAR(A2-WEEKDAY(A2;2)+4)&"-S"&TEXT(ISOWEEKNUM(A2);"00")`
- Português do Brasil: `=ANO(A2-WEEKDAY(A2;2)+4)&"-S"&TEXTO(NÚMSEMANAISO(A2);"00")`

**Recomendação para a skill** [Forte]: agrupe por **data da segunda-feira da semana** (`A2-WEEKDAY(A2;2)+1`), que é número, ordena sozinha, funciona em gráfico de linha do tempo e não tem a ambiguidade do ano. No Brasil muitos negócios usam semana de domingo a sábado: nesse caso `A2-WEEKDAY(A2;1)+1`. Pergunte ao usuário qual semana ele usa.

---

### R13. Série pela granularidade escolhida (Dia / Semana / Mês / Ano) com uma fórmula

**Objetivo**: uma tabela de duas colunas (início do intervalo, valor) que muda de forma conforme `B4`, pronta para alimentar um gráfico.

- Inglês:
```
=LET(g; $B$4; ini; $L$3; fim; $L$6;
  anoIni; YEAR(MIN(bData)); anoFim; YEAR(MAX(bData));
  inicios; SWITCH(g;
    "Dia";    SEQUENCE(fim-ini+1; 1; ini);
    "Semana"; LET(semIni; ini-WEEKDAY(ini;2)+1; SEQUENCE(INT((fim-semIni)/7)+1; 1; semIni; 7));
    "Mês";    MAP(SEQUENCE((YEAR(fim)-YEAR(ini))*12+MONTH(fim)-MONTH(ini)+1; 1; 0); LAMBDA(k; EDATE(DATE(YEAR(ini);MONTH(ini);1); k)));
    "Ano";    MAP(SEQUENCE(anoFim-anoIni+1; 1; anoIni); LAMBDA(a; DATE(a;1;1))));
  valores; MAP(inicios; LAMBDA(s;
    LET(e; SWITCH(g; "Dia"; s; "Semana"; s+6; "Mês"; EOMONTH(s;0); "Ano"; DATE(YEAR(s);12;31));
        de; IF(g="Ano"; s; MAX(s; ini));
        ate; IF(g="Ano"; e; MIN(e; fim));
        SUMIFS(bFat; bData; ">="&de; bData; "<="&ate))));
  VSTACK(HSTACK("Início"; "Faturamento"); HSTACK(inicios; valores)))
```
- Português do Brasil:
```
=LET(g; $B$4; ini; $L$3; fim; $L$6;
  anoIni; ANO(MÍNIMO(bData)); anoFim; ANO(MÁXIMO(bData));
  inicios; SWITCH(g;
    "Dia";    SEQUENCE(fim-ini+1; 1; ini);
    "Semana"; LET(semIni; ini-WEEKDAY(ini;2)+1; SEQUENCE(INT((fim-semIni)/7)+1; 1; semIni; 7));
    "Mês";    MAP(SEQUENCE((ANO(fim)-ANO(ini))*12+MÊS(fim)-MÊS(ini)+1; 1; 0); LAMBDA(k; DATAM(DATA(ANO(ini);MÊS(ini);1); k)));
    "Ano";    MAP(SEQUENCE(anoFim-anoIni+1; 1; anoIni); LAMBDA(a; DATA(a;1;1))));
  valores; MAP(inicios; LAMBDA(s;
    LET(e; SWITCH(g; "Dia"; s; "Semana"; s+6; "Mês"; FIMMÊS(s;0); "Ano"; DATA(ANO(s);12;31));
        de; SE(g="Ano"; s; MÁXIMO(s; ini));
        ate; SE(g="Ano"; e; MÍNIMO(e; fim));
        SOMASES(bFat; bData; ">="&de; bData; "<="&ate))));
  VSTACK(HSTACK("Início"; "Faturamento"); HSTACK(inicios; valores)))
```

**Armadilhas**
- A primeira coluna sai como número de série; formate a faixa de saída como data (`dd/mm/yyyy`, ou `mmm/yyyy` para mês). O formato não acompanha a mudança de granularidade: use `dd/mm/yy` como compromisso, ou gere um rótulo de texto em vez da data (mas então o gráfico perde o eixo temporal). [Forte]
- "Semana" corta a primeira e a última semana nas bordas do período (somas parciais); o rótulo mostra a segunda-feira mesmo quando o período começa numa quarta. Deixe isso escrito no painel. [Forte, dedução]
- "Dia" num ano inteiro gera 365 linhas: reserve espaço livre abaixo, senão `#REF!` ("a matriz não foi expandida porque sobrescreveria dados"). [Forte]
- LAMBDA em SWITCH: cada ramo é avaliado só se escolhido? [Indeterminado]. Mesmo que todos os ramos sejam calculados, o custo é pequeno.
- "Ano" mostra de propósito **todos os anos da base** (histórico), ignorando Ano e Mês escolhidos; as outras granularidades respeitam o período L3:L6. [Forte, decisão de desenho]

**Certeza**: [Absoluta] para cada função isolada; [Fraca] para a fórmula completa sem teste vivo (lacuna L3).

---

### R14. Todos os anos lado a lado com QUERY e pivot (uma fórmula)

- Inglês e português do Brasil (idênticas):
  - Com colunas auxiliares: `=QUERY(Base!A1:G40000; "select G, sum(E) where A is not null group by G pivot F label G 'Mês'"; 1)`
  - Sem colunas auxiliares: `=QUERY(Base!A1:E40000; "select month(A)+1, sum(E) where A is not null group by month(A)+1 pivot year(A) label month(A)+1 'Mês'"; 1)`
- Razão por ano e mês (ROAS): `=QUERY(Base!A1:G40000; "select G, sum(E)/sum(B) where A is not null group by G pivot F label G 'Mês'"; 1)` [Absoluta para aritmética sobre agregados; Indeterminado só para a combinação com pivot, lacuna L4]

**Vantagens**: uma fórmula, rápida, ganha uma coluna nova sozinha quando chega um ano novo. [Forte]
**Limites**
- Cabeçalho das colunas = os valores do pivot (com uma única agregação, o rótulo fica só "2024", "2025"). Cabeçalhos numéricos podem ser lidos pelo gráfico como dados em vez de nomes de série: marque "Usar a linha 1 como cabeçalho". [Absoluta para a formação do rótulo; Fraca para o efeito no gráfico]
- Mês sem nenhuma venda em nenhum ano some; mês sem venda num ano aparece vazio (nulo), não zero. [Forte]
- Colunas do pivot saem em ordem crescente; não dá para inverter (`order by` não aceita agregados com pivot). [Absoluta: "Quando pivot é usado, a cláusula order by não pode conter colunas de agregação"]
- Coluna usada em `pivot` não pode aparecer em `select`, `group by` nem `order by`. [Absoluta]
- O número de colunas muda com o tempo: gráfico e formatação devem cobrir colunas extras vazias. [Forte]

**Fontes**: https://developers.google.com/chart/interactive/docs/querylanguage ; https://infoinspired.com/google-docs/spreadsheet/query-daily-weekly-monthly-quarterly-yearly-reports-google-sheets/ ; https://infoinspired.com/google-docs/spreadsheet/group-data-by-month-and-year-in-google-sheets/

---

### R15. Todos os anos lado a lado com MAKEARRAY (grade completa, controlada)

- Inglês:
```
=LET(anoIni; YEAR(MIN(bData)); anoFim; YEAR(MAX(bData)); n; anoFim-anoIni+1;
  anos; SEQUENCE(1; n; anoIni);
  corpo; MAKEARRAY(12; n; LAMBDA(l; c; SUMIFS(bFat; bAno; anoIni+c-1; bMes; l)));
  VSTACK(
    HSTACK("Mês"; ARRAYFORMULA("Ano "&anos));
    HSTACK(ARRAYFORMULA(Listas!B3:B14); corpo);
    HSTACK("Total"; BYCOL(corpo; LAMBDA(col; SUM(col))))))
```
- Português do Brasil:
```
=LET(anoIni; ANO(MÍNIMO(bData)); anoFim; ANO(MÁXIMO(bData)); n; anoFim-anoIni+1;
  anos; SEQUENCE(1; n; anoIni);
  corpo; MAKEARRAY(12; n; LAMBDA(l; c; SOMASES(bFat; bAno; anoIni+c-1; bMes; l)));
  VSTACK(
    HSTACK("Mês"; ARRAYFORMULA("Ano "&anos));
    HSTACK(ARRAYFORMULA(Listas!B3:B14); corpo);
    HSTACK("Total"; BYCOL(corpo; LAMBDA(col; SOMA(col))))))
```

Anos do mais recente para o mais antigo: troque `SEQUENCE(1; n; anoIni)` por `SEQUENCE(1; n; anoFim; -1)` e `anoIni+c-1` por `anoFim-c+1`.

Razão (ROAS) por ano e mês, razão de somas:
- Inglês: `MAKEARRAY(12; n; LAMBDA(l; c; LET(f; SUMIFS(bFat; bAno; anoIni+c-1; bMes; l); i; SUMIFS(bInv; bAno; anoIni+c-1; bMes; l); IF(i=0; ""; f/i))))`
- Português do Brasil: `MAKEARRAY(12; n; LAMBDA(l; c; LET(f; SOMASES(bFat; bAno; anoIni+c-1; bMes; l); i; SOMASES(bInv; bAno; anoIni+c-1; bMes; l); SE(i=0; ""; f/i))))`

**Vantagens sobre R14**: sempre 12 linhas; cabeçalho de texto ("Ano 2025") que o gráfico entende como nome de série; ordem controlada; linha de total; mistura soma e razão. **Custo**: 12 × anos chamadas de SUMIFS sobre a base (para 8 anos, 96 chamadas): leve. [Forte]
**Armadilha**: as colunas auxiliares Ano e Mês precisam existir na base (R25); sem elas, use `bData` com `">="&DATE(...)` e `"<="&EOMONTH(...)`. [Forte]
**Certeza**: [Absoluta] para MAKEARRAY, BYCOL, HSTACK e VSTACK existirem com essa sintaxe; [Fraca] para a fórmula completa sem teste vivo.

---

### R16. Todos os anos lado a lado com tabela dinâmica (agrupamento por data, filtro por célula, segmentação)

**Montagem pela interface** (Inserir > Tabela dinâmica sobre `Base!A1:E40000`):
1. Linhas: `Data`. Clique com o botão direito numa data da tabela dinâmica > **Criar grupo de datas da tabela dinâmica** > **Mês**.
2. Colunas: `Data` de novo > Criar grupo de datas > **Ano**.
3. Valores: `Faturamento` (Resumir por SOMA).
4. Valores > Adicionar > **Campo calculado**: nome "ROAS", fórmula `=SUM(Faturamento)/SUM(Investimento)`, Resumir por **Personalizado**. Desde setembro de 2026 há um editor dedicado com menu de colunas e validação em tempo real (marca verde quando a fórmula é válida).
5. Filtros > `Data` > Filtrar por condição > fórmula personalizada, ou condição simples apontando para célula do painel (`=Painel!L3`).

[Absoluta: https://support.google.com/docs/answer/1272900 ; https://support.google.com/docs/answer/7572895 ; https://workspaceupdates.googleblog.com/2026/09/create-and-edit-calculated-fields-in-Google-Sheets-pivot-tables-with-an-improved-editor.html]

Agrupamentos de data disponíveis (interface de programação): `SECOND`, `MINUTE`, `HOUR`, `HOUR_MINUTE`, `HOUR_MINUTE_AMPM`, `DAY_OF_WEEK`, `DAY_OF_YEAR`, `DAY_OF_MONTH`, `DAY_MONTH`, `MONTH`, `QUARTER`, `YEAR`, `YEAR_MONTH`, `YEAR_QUARTER`, `YEAR_MONTH_DAY`. [Absoluta]

**Vantagens**: nenhuma fórmula; responde a **segmentações de dados** da mesma aba com o mesmo intervalo de origem (cada leitor filtra para si); campo calculado faz razão de somas por grupo; "Mostrar como" percentual do total da linha, da coluna ou geral; desde agosto de 2026 os campos agrupados ficam guardados na barra lateral para reutilizar; desde 22 de setembro de 2026 dá para arrastar linhas e colunas para reordenar (ordem preservada ao exportar para Excel). [Absoluta: posts de 25 de agosto e 22 de setembro de 2026]
**Limites**
- Filtro "por valores" guarda a lista de valores visíveis: dados novos (um ano novo) podem ficar escondidos até editar o filtro. Prefira filtro "por condição". [Absoluta: "Pivot table filter settings save the list of visible values"]
- Campo calculado usa nomes de campo; campo com espaço exige aspas. Use cabeçalhos sem espaço na base (`Faturamento`, não `Faturamento bruto`). [Absoluta]
- Linhas vazias na origem viram um grupo "(vazio)"; datas como texto impedem o agrupamento. [Forte: InfoInspired]
- Mês sem dados não aparece (como a QUERY). [Forte]
- Ler um valor da tabela dinâmica para um cartão exige `GETPIVOTDATA`, que quebra se o layout mudar. [Popular]
- Segmentação: uma por coluna; várias segmentações sobre os mesmos dados precisam do **mesmo intervalo**; a escolha fica privada até "Definir filtros atuais como padrão". [Absoluta: https://support.google.com/docs/answer/9245556]

**Quando usar cada uma (R14, R15, R16)** [Forte]:

| Necessidade | Melhor opção |
|---|---|
| Leitores filtram sozinhos (somente leitura) | R16 + segmentação |
| Grade completa 12 × anos, com total, razão e cabeçalho de texto | R15 |
| Rapidez de montagem, poucas linhas de fórmula, aceita buracos | R14 |
| Base enorme (centenas de milhares de linhas) | R16 ou R14 (um único processamento) |

---

### R17. Lista suspensa dependente

**O que funciona** [Forte]:
1. **Intervalo auxiliar gerado por FILTER** numa aba de listas, e a segunda lista aponta para esse intervalo (fixo e maior que o necessário).
2. **INDIRECT numa célula auxiliar** com intervalos nomeados (um nome por categoria), e a segunda lista aponta para a célula auxiliar.
3. Para **várias linhas** (cada linha com sua dependência): uma linha auxiliar por linha de dados, com `TOROW`, e a validação usando referência de linha **relativa** (`=Aux!E2:2` sem cifrão na linha), que se ajusta ao copiar a validação para baixo. [Forte: InfoInspired atualizado em setembro de 2026; Xelplus atualizado em abril de 2026; vídeo da Comunidade Google de 2024]

**O que não funciona** [Forte]:
- Digitar fórmula na origem da lista (`=INDIRECT(G2)`, `=FILTER(...)`): recusado ("Insira um intervalo válido"). [Sheets Bootcamp, março de 2026; vídeo da Comunidade Google; referência oficial `ONE_OF_RANGE` "precisa ser um intervalo válido em notação A1"; `ONE_OF_LIST` "fórmulas não são suportadas nos valores"]
- Intervalo nomeado com espaço no nome (para o método INDIRECT). [Forte]

**Receita para painel** (um seletor pai em `Painel!B8` "Categoria" e um filho em `Painel!B9` "Produto"; a base ganharia colunas `Categoria` e `Produto`, nomeadas `bCat` e `bProd`):
- `Listas!E2` (filhos com "Todos" no topo):
  - Inglês: `=VSTACK("Todos"; IFERROR(SORT(UNIQUE(FILTER(bProd; bProd<>""; (Painel!$B$8="Todos")+(bCat=Painel!$B$8)))); ""))`
  - Português do Brasil: `=VSTACK("Todos"; SEERRO(SORT(UNIQUE(FILTER(bProd; bProd<>""; (Painel!$B$8="Todos")+(bCat=Painel!$B$8)))); ""))`
  - (Na aba Listas a referência ao pai é `Painel!$B$8`; ajuste conforme a aba.)
- Validação de `Painel!B9`: Lista suspensa de um intervalo `Listas!E2:E500`.

**Filho desatualizado**: ao trocar o pai, o filho mantém o valor antigo e fica marcado como inválido. Duas saídas:
- Fórmula de "valor efetivo" usada pelo resto do painel (`Painel!L20`):
  - Inglês: `=IF(COUNTIF(Listas!$E$2:$E$500; $B$9)=0; "Todos"; $B$9)`
  - Português do Brasil: `=SE(CONT.SE(Listas!$E$2:$E$500; $B$9)=0; "Todos"; $B$9)`
- Script `onEdit` que zera o filho quando o pai muda (seção 3, F). [Absoluta para a capacidade do gatilho simples]

**Validação por fórmula personalizada** (sem seta de lista, só rejeita): critério "A fórmula personalizada é" com `=COUNTIF(FILTER(Listas!B:B; Listas!A:A=$A2); B2)>0` valida dependência linha a linha sem coluna auxiliar. Na validação, a referência direta a outra aba é aceita (diferente da formatação condicional, que exige INDIRECT). [Fraca: InfoInspired de julho de 2026; ver contradição C4]

**Certeza**: [Forte] para o conjunto.

---

### R18. A opção "Todos" dentro das fórmulas

| Função | Padrão | Cuidado |
|---|---|---|
| SUMIFS | critério `IF($B$8="Todos"; "*"; $B$8)` | O curinga `*` **só casa texto**: não casa número nem célula vazia. Linhas sem categoria somem de "Todos". [Forte: sheets.wiki; comentário confirmado na InfoInspired; Ablebits] |
| SUMIFS (seguro) | duas fórmulas: `IF($B$8="Todos"; SUMIFS(bFat; bData; ">="&$L$3; bData; "<="&$L$6); SUMIFS(bFat; bData; ">="&$L$3; bData; "<="&$L$6; bCat; $B$8))` | Mais longo, mas inclui vazios e números. [Forte] |
| FILTER | condição OU: `($B$8="Todos")+(bCat=$B$8)` | Funciona porque FILTER avalia as condições como matriz; envolver em IFERROR. [Forte] |
| QUERY | montar a cláusula: `"... where A is not null"&IF($B$8="Todos"; ""; " and H = '"&$B$8&"'")` | Apóstrofo no valor (D'Ávila) quebra a string; troque por aspas duplas dentro da consulta ou use `SUBSTITUTE`. [Forte] |

Versões completas:
- SUMIFS seguro, Inglês: `=IF($B$8="Todos"; SUMIFS(bFat; bData; ">="&$L$3; bData; "<="&$L$6); SUMIFS(bFat; bData; ">="&$L$3; bData; "<="&$L$6; bCat; $B$8))`
- SUMIFS seguro, Português do Brasil: `=SE($B$8="Todos"; SOMASES(bFat; bData; ">="&$L$3; bData; "<="&$L$6); SOMASES(bFat; bData; ">="&$L$3; bData; "<="&$L$6; bCat; $B$8))`
- FILTER, Inglês: `=SUM(IFERROR(FILTER(bFat; bData>=$L$3; bData<=$L$6; ($B$8="Todos")+(bCat=$B$8)); 0))`
- FILTER, Português do Brasil: `=SOMA(SEERRO(FILTER(bFat; bData>=$L$3; bData<=$L$6; ($B$8="Todos")+(bCat=$B$8)); 0))`

---

### R19. Lista suspensa com várias seleções (chips)

**Fatos** [Absoluta: https://support.google.com/docs/answer/186103]: "Permitir várias seleções" só funciona no estilo **chip**; no celular ainda não dá para escolher várias; espaços no início ou fim das opções impedem a seleção múltipla. Estilos de exibição: Chip, Seta, Texto simples. Lançado no fim de julho de 2024 com distribuição em agosto e setembro de 2024. [Forte: Ben Collins; blog de tecnologia do Manhattan College de julho de 2024]

**Como o valor fica guardado**: um texto com os itens separados por **vírgula e espaço** ("Curso A, Curso B"). [Forte: Ben Collins; InfoInspired dezembro de 2024, atualizado setembro de 2026]

**Fórmulas que leem a seleção** (`Painel!B10` com seleção múltipla; vazio = todos):
- FILTER, Inglês: `=IFERROR(FILTER(Base!A2:E40000; ($B$10="")+ISNUMBER(XMATCH(bProd; SPLIT($B$10; ", "; FALSE)))); "")`
- FILTER, Português do Brasil: `=SEERRO(FILTER(Base!A2:E40000; ($B$10="")+ÉNÚM(XMATCH(bProd; SPLIT($B$10; ", "; FALSO)))); "")`
- Soma no período, Inglês: `=SUM(IFERROR(FILTER(bFat; bData>=$L$3; bData<=$L$6; ($B$10="")+ISNUMBER(XMATCH(bProd; SPLIT($B$10; ", "; FALSE)))); 0))`
- Soma no período, Português do Brasil: `=SOMA(SEERRO(FILTER(bFat; bData>=$L$3; bData<=$L$6; ($B$10="")+ÉNÚM(XMATCH(bProd; SPLIT($B$10; ", "; FALSO)))); 0))`
- Quantos itens foram escolhidos: `=IF($B$10=""; 0; COUNTA(SPLIT($B$10; ", "; FALSE)))` (`=SE($B$10=""; 0; CONT.VALORES(SPLIT($B$10; ", "; FALSO)))`)

**Armadilhas**: o terceiro argumento de SPLIT tem de ser FALSO para separar pela sequência ", " inteira (o padrão separa por cada caractere). [Absoluta: https://support.google.com/docs/answer/3094136] Item que contém vírgula quebra a leitura: não use vírgula nos nomes de opção. [Forte] Não há método documentado no Apps Script para ligar estilo chip ou seleção múltipla. [Fraca, por ausência; ver estudo anterior]

---

### R20. Fazer fórmulas obedecerem a filtro e segmentação

**Regra oficial do SUBTOTAL** [Absoluta: https://support.google.com/docs/answer/3093649]: códigos 1 a 11 (MÉDIA, CONTAR, CONT.VALORES, MÁXIMO, MÍNIMO, PRODUTO, DESVPAD, DESVPADP, SOMA, VAR, VARP); somar 100 (101 a 111) também pula linhas ocultas manualmente; "células ocultas por critério de filtro automático **nunca** entram no SUBTOTAL, qualquer que seja o código". A própria ajuda sugere o código vindo de célula com lista suspensa para "painéis dinâmicos".

Portanto:
- `SUBTOTAL(9; bFat)` pula linhas escondidas por **filtro** e por **segmentação na mesma aba**; conta as escondidas à mão e por grupo recolhido.
- `SUBTOTAL(109; bFat)` pula tudo que estiver oculto (filtro, segmentação, ocultar, grupo recolhido). [Forte: InfoInspired, guia de SUBTOTAL modificado em 30 de setembro de 2026]

**SUBTOTAL com condição** (somar só linhas visíveis E de um período): coluna auxiliar de visibilidade ou MAP.
- Coluna auxiliar `Base!J2` (copiada para baixo): `=SUBTOTAL(103; A2)` → 1 se a linha está visível, 0 se oculta. Depois:
  - Inglês: `=SUMIFS(bFat; Base!J2:J40000; 1; bData; ">="&$L$3; bData; "<="&$L$6)`
  - Português do Brasil: `=SOMASES(bFat; Base!J2:J40000; 1; bData; ">="&$L$3; bData; "<="&$L$6)`
- Sem coluna auxiliar (mais pesado):
  - Inglês: `=SUMIFS(bFat; MAP(bData; LAMBDA(r; SUBTOTAL(103; r))); 1; bData; ">="&$L$3; bData; "<="&$L$6)`
  - Português do Brasil: `=SOMASES(bFat; MAP(bData; LAMBDA(r; SUBTOTAL(103; r))); 1; bData; ">="&$L$3; bData; "<="&$L$6)`

[Forte: InfoInspired "SUMIF excluding hidden rows" com a mesma estrutura; a função 103 cobre filtro, Tabelas, segmentação, ocultar e agrupar]

**Limites**
- Só funciona quando a segmentação ou o filtro está **na mesma aba dos dados** (é isso que oculta as linhas). Segmentação em outra aba não oculta linhas da base, e então nada muda para as fórmulas. [Forte: InfoInspired "slicers only affect the sheet they are placed in"]
- Se as linhas ficam ocultas só para quem aplicou (visualização de filtro, segmentação não padrão), não está documentado se o SUBTOTAL recalcula só para essa pessoa. [Indeterminado: lacuna L1]
- Fórmulas que não são SUBTOTAL (SUMIFS, FILTER, QUERY) **nunca** enxergam filtros. [Absoluta para segmentação; Forte para filtros]

---

### R21. "Mostrar detalhes" com caixa de seleção (sem script)

`Painel!B7` = caixa de seleção. Na área de detalhes:
- Inglês: `=IF($B$7; IFERROR(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); "Sem linhas"); "")`
- Português do Brasil: `=SE($B$7; SEERRO(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); "Sem linhas"); "")`

Variante que esconde os 10 maiores dias quando desmarcada:
- Inglês: `=IF($B$7; SORTN(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); 10; 0; 5; FALSE); "")`
- Português do Brasil: `=SE($B$7; SORTN(FILTER(Base!A2:E40000; bData>=$L$3; bData<=$L$6); 10; 0; 5; FALSO); "")`

Caixa de seleção com valores personalizados (por exemplo "Sim"/"Não"): Inserir > Caixa de seleção > valores personalizados; por código `requireCheckbox('Sim', 'Não')`; a fórmula compara com o texto (`$B$7="Sim"`). [Absoluta: referência de DataValidationBuilder e `BOOLEAN` com dois valores em ConditionType]

**Armadilhas**: a área abaixo tem de estar vazia (senão `#REF!` de expansão); o estado da caixa é compartilhado (M1). A fórmula ocupa espaço mesmo devolvendo "": não há "recolher" automático das linhas; combine com agrupamento de linhas (seção 3, E) ou com o script de ocultar (seção 3, F). [Forte]

---

### R22. Métricas de razão: razão de somas, nunca média das razões

**Por quê** (exemplo numérico): dia 1 = 100 cliques e 10 vendas (10%); dia 2 = 1 000 cliques e 20 vendas (2%). Média das razões = 6%. Razão das somas = 30 ÷ 1 100 = 2,73%. A média das razões dá ao dia de 100 cliques o mesmo peso do dia de 1 000 e superestima a conversão em mais que o dobro. O agregado correto de qualquer razão (conversão, CPC, CPA, ROAS, ticket médio) é **soma do numerador ÷ soma do denominador** no mesmo recorte. [Absoluta, aritmética; Forte como prática de análise de mídia]

**Em fórmula** (cartões e tabelas): calcule as somas e divida as somas (seção 2, bloco 1). Nunca `AVERAGE` de uma coluna de taxa diária.

**Em QUERY**:
- `=QUERY(Base!A1:G40000; "select G, sum(D)/sum(C), sum(B)/sum(D), sum(E)/sum(B) where F = "&$B$2&" group by G label G 'Mês', sum(D)/sum(C) 'Conversão', sum(B)/sum(D) 'Custo por aquisição', sum(E)/sum(B) 'ROAS'"; 1)`
- Válido: operadores aritméticos sobre saídas de agregação, rótulo sobre expressão (`label` aceita "saída de funções de agregação, funções escalares ou operadores"), divisão por zero = nulo. **Inválido**: `sum(D/C)` (agregação só aceita identificador de coluna) e `avg(...)` de uma coluna de taxa (é a média das razões). [Absoluta: https://developers.google.com/chart/interactive/docs/querylanguage]
- Formatar como percentual: `format sum(D)/sum(C) '0.00%'` (padrão ICU, ponto decimal dentro da consulta). [Absoluta para a cláusula format com padrões ICU; Fraca para a exibição com vírgula na localidade Brasil]

**Em tabela dinâmica**: campo calculado `=SUM(Vendas)/SUM(Cliques)`, Resumir por **Personalizado**; o campo é recalculado em cada grupo (mês, ano), portanto é razão de somas por grupo. [Absoluta: https://support.google.com/docs/answer/1272900] Por Apps Script: `pivotTable.addCalculatedPivotValue('Conversão', '=SUM(Vendas)/SUM(Cliques)')` (Resumir por `CUSTOM`, "válido só para campos calculados"). [Absoluta: https://developers.google.com/apps-script/reference/spreadsheet/pivot-table e https://developers.google.com/apps-script/reference/spreadsheet/pivot-table-summarize-function]

**Média ponderada explícita** (quando a base já traz a taxa diária e o peso): `=SUMPRODUCT(taxa; peso)/SUM(peso)` (`=SOMARPRODUTO(taxa; peso)/SOMA(peso)`). [Absoluta]

**Armadilha de separador**: dentro do campo calculado, uma fórmula com dois argumentos (`IFERROR(SUM(Vendas)/SUM(Cliques); 0)`) deve seguir o separador da localidade? [Indeterminado: lacuna L7]. Fórmulas de um argumento por função (`=SUM(Vendas)/SUM(Cliques)`) evitam o problema.

---

### R23. Gráficos que mudam com o seletor

**1. Gráfico apontando para intervalo calculado por fórmula**: o gráfico lê o resultado de QUERY, FILTER, MAP ou de fórmulas comuns; quando o seletor muda, as fórmulas recalculam e o gráfico acompanha. [Forte: Ben Collins "dynamic charts"; InfoInspired "dynamic range in charts" ("charts can read output from formulas like QUERY and FILTER"); Lido]

**2. Ano atual contra ano anterior no mesmo gráfico**: intervalo de três colunas `Mês | Faturamento <ano> | Faturamento <ano-1>` (bloco 3 da seção 2). Cabeçalhos dinâmicos em fórmula (`="Faturamento "&$B$2`) viram os nomes da legenda, porque a legenda usa a primeira linha do intervalo como cabeçalho. [Absoluta para a legenda vir da primeira linha ou coluna: https://support.google.com/docs/answer/63824 ; Forte para cabeçalho por fórmula atualizar a legenda]

**3. Intervalo que cresce**
- Linhas: com o intervalo `A1:B2`, novas linhas logo abaixo são detectadas e o gráfico se ajusta; uma linha vazia funciona como fronteira. Colunas novas **não** entram: selecione colunas vazias extras ao criar o gráfico. [Forte: InfoInspired; Lido]
- Para matriz espalhada de tamanho variável (R13, R14), aponte o gráfico para o retângulo máximo que ela pode ocupar (por exemplo `A40:C420`). [Forte]
- Linhas vazias no fim: valores `""` gerados por fórmula são texto; se o gráfico os desenha como zero ou como falha depende do tipo e da opção "Plotar valores nulos" (campo `interpolateNulls` da interface de programação existe). [Absoluta para a existência do campo: https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/charts ; Indeterminado para o tratamento de `""`: lacuna L5]

**4. Linhas ocultas**: gráficos ignoram linhas e colunas ocultas por padrão (estratégia `IGNORE_BOTH`); isso inclui linhas escondidas por filtro, segmentação, agrupamento recolhido e ocultação manual. No editor, a mensagem "dados removidos do gráfico" oferece incluir dados ocultos e filtrados; por Apps Script, `setHiddenDimensionStrategy(Charts.ChartHiddenDimensionStrategy.SHOW_BOTH)`. Agrupar a área de dados de um gráfico e recolher o grupo **esvazia o gráfico**. [Absoluta]

**5. Título dinâmico**: não existe vínculo nativo de título a célula. Contornos: (a) título vazio e uma célula de texto grande logo acima do gráfico (`="Faturamento diário de "&$B$3&" de "&$B$2`); (b) cabeçalho da série dinâmico (vira legenda); (c) Apps Script que reescreve o título no `onEdit` (seção 3, G). [Forte: Ben Collins; Spreadsheet Daddy setembro de 2026; ausência na ajuda oficial]

**6. Gráfico de linha do tempo (anotada)**: primeira coluna com datas (ou data e hora), segunda com números, terceira e quarta opcionais com título e texto da anotação. Tipo `TIMELINE` no Apps Script. Bom para série diária longa com zoom. [Absoluta: https://support.google.com/docs/answer/9146783 ; https://developers.google.com/apps-script/reference/charts/chart-type]

**7. Escala do eixo**: o eixo vertical não se ajusta à mudança de ordem de grandeza quando o seletor muda de "ano inteiro" para "um mês"? Ben Collins aponta que é preciso configurar o eixo manualmente em alguns casos. [Fraca] Deixe mínimo e máximo em automático.

**8. Gráfico de pizza com filtro**: todos os itens continuam na legenda mesmo filtrados. [Fraca: Ben Collins]

---

### R24. Gráfico de indicador (scorecard) com valor de referência

**Interface**: Inserir > Gráfico > Tipo > (Outros) **Gráfico de indicador**. "Valor-chave": uma célula ou um grupo de células (com "Agregar" escolhido). "Valor de referência": célula ou intervalo para comparar; em Personalizar > Valor de referência > "Mostrar comparação com o valor-chave como" absoluto ou percentual. [Absoluta: https://support.google.com/docs/answer/9245873]

**Padrão de painel**: valor-chave = célula do período (`Painel!B13`), referência = célula da comparação (`Painel!C13`). Como as duas são fórmulas que leem o seletor, o indicador muda com ele. [Forte: o indicador lê células; a ajuda mostra exemplo com intervalo de comparação]

**Por código**: só pela interface de programação (`scorecardChart` com `keyValueData`, `baselineValueData`, `aggregateType`, `baselineValueFormat.comparisonType` = `ABSOLUTE_DIFFERENCE` ou `PERCENTAGE_DIFFERENCE`, cores positiva e negativa). Não existe no enum de tipos do Apps Script. [Absoluta: https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/charts ; estudo anterior 4.6]

**Armadilhas**: para métrica em que "menor é melhor" (custo por aquisição), troque as cores positiva e negativa (`positiveColorStyle`, `negativeColorStyle`); referência vazia ("") deixa o indicador sem comparação. [Absoluta para os campos de cor; Fraca para o comportamento com vazio]

---

### R25. Desempenho de painéis com base de vários anos

**Oficial** [Absoluta: https://support.google.com/docs/answer/12159115]: dados na mesma planilha (não IMPORTRANGE); intervalos fechados; funções voláteis (HOJE, AGORA, ALEATÓRIO, ALEATÓRIOENTRE) uma vez só, em célula referenciada; evitar cadeias longas de referência.

**Melhorias do motor** [Absoluta]: cálculo duas vezes mais rápido no Chrome e no Edge (junho de 2024, motor portado para WasmGC); condições de filtro até 50% mais rápidas (fevereiro de 2025); formatação condicional até 60% mais rápida em planilhas acima de 1 milhão de células (abril de 2026); limite de 20 milhões de células disponível para todos a partir de 10 e 28 de setembro de 2026; **modo de cálculo manual** (Arquivo > Configurações > Cálculo) desde 21 de setembro de 2026, só editores, não existe no celular. Posts: https://workspaceupdates.googleblog.com/2024/06/improving-calculation-speed-in-google-sheets.html , https://workspaceupdates.googleblog.com/2025/02/improvements-to-everyday-google-sheets-actions.html , https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html , https://workspaceupdates.googleblog.com/2026/09/new-manual-calculation-setting-in-Google-Sheets.html

**Práticas recomendadas para a skill** [Forte quando indicado; Popular no restante]:
1. **Colunas auxiliares na base** calculadas por uma única ARRAYFORMULA no cabeçalho (Ano, Mês, InícioMês, InícioSemana). Assim SUMIFS compara números iguais (`bAno; 2026; bMes; 3`) em vez de calcular YEAR dentro de cada fórmula, e QUERY e tabela dinâmica agrupam sem funções escalares. [Forte]
   - `Base!F1`, Inglês: `=VSTACK("Ano"; ARRAYFORMULA(IF(A2:A40000=""; ""; YEAR(A2:A40000))))`; Português do Brasil: `=VSTACK("Ano"; ARRAYFORMULA(SE(A2:A40000=""; ""; ANO(A2:A40000))))`
   - `Base!G1`: mesmo padrão com `MONTH`/`MÊS`, cabeçalho "Mes".
   - `Base!H1`, Inglês: `=VSTACK("InicioMes"; ARRAYFORMULA(IF(A2:A40000=""; ""; EOMONTH(A2:A40000; -1)+1)))`; Português do Brasil: `=VSTACK("InicioMes"; ARRAYFORMULA(SE(A2:A40000=""; ""; FIMMÊS(A2:A40000; -1)+1)))`
   - `Base!I1`, Inglês: `=VSTACK("InicioSemana"; ARRAYFORMULA(IF(A2:A40000=""; ""; A2:A40000-WEEKDAY(A2:A40000; 2)+1)))`; Português do Brasil: `=VSTACK("InicioSemana"; ARRAYFORMULA(SE(A2:A40000=""; ""; A2:A40000-WEEKDAY(A2:A40000; 2)+1)))`
   - Se a base for preenchida por formulário ou por script que acrescenta linhas, a fórmula de cabeçalho continua cobrindo as linhas novas; não digite nada nas colunas F a I. [Forte]
2. **Pré-agregar** quando a base tiver várias linhas por dia (transações): uma aba "Diário" com `QUERY(... group by A)` e o painel lendo a aba diária, que tem no máximo 366 linhas por ano. [Popular, coerente com a orientação oficial de reduzir o volume lido]
3. **Uma QUERY ou uma MAKEARRAY que gera a grade inteira** e cartões lendo a grade com `INDEX`/`XLOOKUP`, em vez de centenas de SUMIFS espalhados. Não encontrei medição confiável comparando as duas abordagens no Google. [Indeterminado para o ganho; Popular para a recomendação]
4. **Intervalos nomeados fechados** (seção 0.4) ou **Tabelas** com referências estruturadas (`Vendas[Faturamento]`), que se ajustam ao inserir ou remover linhas. [Absoluta para o ajuste: https://support.google.com/docs/answer/14239833] Se gráficos e listas suspensas aceitam referência de Tabela como origem: [Indeterminado].
5. **Funções LAMBDA**: cada célula tem limite de cerca de 2 milhões de chamadas; MAP linha a linha sobre a base inteira (R20 sem coluna auxiliar) com dezenas de milhares de linhas fica perto do limite se o corpo for grande. Prefira a coluna auxiliar. [Fraca: sheets.wiki]
6. **Formatação condicional** só nas áreas do painel, não em colunas inteiras da base. [Popular; reforçado pela melhoria oficial de 2026 ser justamente em formatação condicional]
7. **Modo de cálculo manual** para editar a estrutura de um painel pesado e depois recalcular. [Absoluta para a existência]
8. **Modo "ao alterar e a cada minuto"** só se o painel usar HOJE/AGORA e precisar virar o dia sozinho. [Absoluta para as opções]

---

### R26. Recursos de 2024 a 2026 relevantes para interatividade

| Recurso | Data | O que faz para o painel | Certeza e fonte |
|---|---|---|---|
| Tabelas (Formatar > Converter em tabela) | maio de 2024 | Tipos de coluna, referências estruturadas que crescem, menu da tabela, visualizações | [Absoluta] https://workspaceupdates.googleblog.com/2024/05/tables-in-google-sheets.html |
| Visualização "agrupar por" nas Tabelas | maio de 2024 | Agrupa linhas por uma coluna e agrega por coluna: média, contagem, vazio, preenchido, máximo, mínimo, percentual vazio, percentual preenchido, percentual único, soma, únicos. Primeira coluna à esquerda nasce com "Contagem" | [Absoluta] https://support.google.com/docs/answer/14239833 |
| Visualizações temporárias e salvas das Tabelas | 2024 | Visualização temporária some ao recarregar; quem edita pode salvar; "sem afetar o que os outros veem" | [Absoluta] mesma página |
| Melhorias de referência de tabela | novembro de 2024 | `Tabela2[[#ALL];[Coluna 1]:[Coluna 2]]` | [Absoluta] https://workspaceupdates.googleblog.com/2024/11/table-reference-improvements-in-google-sheets.html |
| Listas suspensas em chip mais fáceis; converter dados em chips | março e maio de 2024 | Botão direito > Lista suspensa sobre dados existentes cria as opções | [Absoluta] posts de 5 de março e 7 de maio de 2024 |
| Seleção múltipla em lista suspensa (chip) | julho a setembro de 2024 | R19 | [Absoluta para o recurso: https://support.google.com/docs/answer/186103 ; Forte para a data] |
| Caixa de seleção com valores personalizados | antigo, documentado | R21 | [Absoluta] |
| Visualização de linha do tempo (Inserir > Linha do tempo) | 2022, ampliada | Cartões com título, início, fim, cor, grupo; exige ao menos uma coluna de data. Edições: Essentials, Business Starter, Standard e Plus, Enterprise Essentials, Starter, Standard e Plus, Education Fundamentals, Standard e Plus, Frontline. Agora também visível no celular | [Absoluta] https://support.google.com/docs/answer/12935277 (contas pessoais gratuitas não aparecem na lista) |
| Gemini cria listas suspensas, formatação condicional, tabelas dinâmicas, filtros e ordenações por linguagem natural | maio de 2025 | Atalho para montar seletores e filtros | [Absoluta] https://workspaceupdates.googleblog.com/2025/05/use-gemini-google-sheets-advanced-actions.html |
| Gemini com tarefas de várias etapas | outubro de 2025 | Vários ajustes num pedido | [Absoluta] |
| Gemini constrói planilhas inteiras; em português desde junho de 2026 | abril e junho de 2026 | Pode montar um painel inteiro a partir de descrição | [Absoluta] estudo anterior |
| **Sheets canvas** | 13 de agosto de 2026 | Mini aplicativos interativos de leitura e escrita sobre os dados (painéis, quadros), criados por pedido ao Gemini; **só na web e só com conta em inglês** por enquanto | [Absoluta] https://workspaceupdates.googleblog.com/2026/08/use-google-sheets-canvas-to-visualize-data.html |
| Campos agrupados da tabela dinâmica preservados | 25 de agosto de 2026 | Agrupamentos de data e numéricos ficam na barra lateral para reutilizar | [Absoluta] https://workspaceupdates.googleblog.com/2026/08/preserve-and-reuse-grouped-pivot-table-fields-in-Google-Sheets.html |
| Editor de campo calculado | 9 de setembro de 2026 | Menus de colunas e funções, validação em tempo real | [Absoluta] |
| Reordenar tabela dinâmica arrastando | 22 de setembro de 2026 | Ordem personalizada persiste a filtros e atualizações | [Absoluta] https://workspaceupdates.googleblog.com/2026/09/manually-reorder-and-custom-sort-pivot.html |
| Gráficos combinados novos tipos; dispersão com vários eixos X | julho de 2026 | Barras do ano atual com linha do ano anterior em eixo secundário | [Absoluta] estudo anterior |
| Fontes da web em gráficos | 8 de setembro de 2026 | Identidade visual do painel | [Absoluta] https://workspaceupdates.googleblog.com/2026/09/use-custom-web-fonts-in-google-sheets-charts.html |
| Gráficos de ações (máxima-mínima-fechamento e abertura-máxima-mínima-fechamento) | 5 de outubro de 2026 | Distribuição gradual até 22 de outubro de 2026 | [Absoluta] https://workspaceupdates.googleblog.com/2026/10/use-stock-charts-in-sheets-to-better-visualize-price-movements.html |
| Modo de cálculo manual | 21 de setembro de 2026 | R25 | [Absoluta] |

---

## 2. Exemplo completo: painel "seletor de período" para base diária de vendas

Base: aba **Base** com A `Data`, B `Investimento`, C `Cliques`, D `Vendas`, E `Faturamento` (uma linha por dia) e as colunas auxiliares F a I da receita R25, com os intervalos nomeados da seção 0.4. Abas do painel: **Listas**, **Painel**, **Serie**.

Certeza do exemplo como um todo: cada função e cada padrão têm a certeza indicada nas receitas; a montagem completa é **[Fraca] até ser testada numa planilha viva** (lacuna L3). A skill deve, ao entregar, recomendar o teste rápido da seção 2.9.

### 2.1 Mapa da aba Painel

| Área | Células | Conteúdo |
|---|---|---|
| Título | A1 | "Painel de vendas" |
| Seletores | A2:B7 | Ano, Mês, Granularidade, Comparar com, Corte, Mostrar detalhes |
| Mensagens de estado | D2:D4 | Período, comparação, aviso |
| Auxiliares | K2:L14 | Rótulos em K, fórmulas em L (coluna K e L agrupadas e recolhidas, seção 3.E) |
| Bloco 1: cartões do período | A10:E20 | Métrica, Período, Comparação, Variação, Sentido |
| Bloco 2: acumulado do ano comparável | A22:D27 | |
| Bloco 3: mês a mês do ano escolhido contra ano anterior | A30 (título), A31 (fórmula, ocupa A31:F44) | |
| Bloco 4: dia a dia do mês escolhido | A47 (título), A48 (fórmula, ocupa A48:H79) | |
| Bloco 5: histórico de todos os anos | A82 (título), A83 (fórmula anual), A106 (título), A107 (grade mês × ano) | |
| Série do gráfico principal | aba Serie, A1 | Receita R13 |

### 2.2 Aba Listas

| Célula | Conteúdo | Inglês | Português do Brasil |
|---|---|---|---|
| A1 | "Anos" | | |
| A2 | anos com dados, do mais recente | `=SORT(UNIQUE(FILTER(bAno;bAno<>"")); 1; FALSE)` | `=SORT(UNIQUE(FILTER(bAno;bAno<>"")); 1; FALSO)` |
| B1 | "Meses" | | |
| B2:B14 | "Ano inteiro", "Janeiro" … "Dezembro" (digitados) | | |
| C1 | "Granularidade" | | |
| C2:C5 | "Dia", "Semana", "Mês", "Ano" (digitados) | | |
| D1 | "Comparar com" | | |
| D2:D5 | "Ano anterior", "Período anterior", "Média dos anos anteriores", "Nenhum" (digitados) | | |

### 2.3 Seletores e validação de dados de cada um

| Célula | Rótulo (coluna A) | Validação (Dados > Validação de dados) | Valor inicial |
|---|---|---|---|
| B2 | Ano | Lista suspensa de um intervalo `Listas!A2:A60`; rejeitar entrada; texto de ajuda "Escolha o ano" | o ano mais recente |
| B3 | Mês | Lista suspensa de um intervalo `Listas!B2:B14`; rejeitar | "Ano inteiro" |
| B4 | Granularidade | Lista suspensa de um intervalo `Listas!C2:C5`; rejeitar | "Mês" |
| B5 | Comparar com | Lista suspensa de um intervalo `Listas!D2:D5`; rejeitar | "Ano anterior" |
| B6 | Só até a última data com dados | Caixa de seleção | marcada |
| B7 | Mostrar detalhes | Caixa de seleção | desmarcada |

Estilo de exibição das listas: "Chip" ou "Seta" (Opções avançadas > Estilo de exibição). Não ligar "Permitir várias seleções" nestas células: as fórmulas abaixo esperam um único valor. Dê às células B2:B7 um preenchimento de "campo de entrada" (por exemplo fundo amarelo claro) e proteja o resto da aba com "mostrar aviso". [Absoluta para as opções: https://support.google.com/docs/answer/186103]

### 2.4 Auxiliares (K = rótulo, L = fórmula)

| Célula | Rótulo | Inglês | Português do Brasil |
|---|---|---|---|
| L2 | Número do mês | `=IF($B$3="Ano inteiro"; 0; MATCH($B$3; Listas!$B$3:$B$14; 0))` | `=SE($B$3="Ano inteiro"; 0; CORRESP($B$3; Listas!$B$3:$B$14; 0))` |
| L3 | Início | `=IF($L$2=0; DATE($B$2;1;1); DATE($B$2;$L$2;1))` | `=SE($L$2=0; DATA($B$2;1;1); DATA($B$2;$L$2;1))` |
| L4 | Fim natural | `=IF($L$2=0; DATE($B$2;12;31); EOMONTH($L$3;0))` | `=SE($L$2=0; DATA($B$2;12;31); FIMMÊS($L$3;0))` |
| L5 | Última data com dados | `=MAX(bData)` | `=MÁXIMO(bData)` |
| L6 | Fim efetivo | `=IF($B$6; MIN($L$4;$L$5); $L$4)` | `=SE($B$6; MÍNIMO($L$4;$L$5); $L$4)` |
| L7 | Deslocamento em meses | `=SWITCH($B$5; "Ano anterior"; 12; "Período anterior"; IF($L$2=0;12;1); 0)` | `=SWITCH($B$5; "Ano anterior"; 12; "Período anterior"; SE($L$2=0;12;1); 0)` |
| L8 | Início da comparação | `=IF($L$7=0; ""; EDATE($L$3; -$L$7))` | `=SE($L$7=0; ""; DATAM($L$3; -$L$7))` |
| L9 | Fim da comparação | `=IF($L$7=0; ""; IF($L$6=EOMONTH($L$6;0); EOMONTH($L$6;-$L$7); EDATE($L$6;-$L$7)))` | `=SE($L$7=0; ""; SE($L$6=FIMMÊS($L$6;0); FIMMÊS($L$6;-$L$7); DATAM($L$6;-$L$7)))` |
| L10 | Primeira data com dados | `=MIN(bData)` | `=MÍNIMO(bData)` |
| L11 | Anos anteriores com a janela inteira | `=MAX(0; $B$2-YEAR($L$10)-IF(DATE(YEAR($L$10); MONTH($L$3); 1)<$L$10; 1; 0))` | `=MÁXIMO(0; $B$2-ANO($L$10)-SE(DATA(ANO($L$10); MÊS($L$3); 1)<$L$10; 1; 0))` |
| L12 | Texto da comparação | `=IF($B$5="Média dos anos anteriores"; "média de "&$L$11&" anos"; IF($L$7=0; "sem comparação"; TEXT($L$8;"dd/mm/yyyy")&" a "&TEXT($L$9;"dd/mm/yyyy")))` | `=SE($B$5="Média dos anos anteriores"; "média de "&$L$11&" anos"; SE($L$7=0; "sem comparação"; TEXTO($L$8;"dd/mm/yyyy")&" a "&TEXTO($L$9;"dd/mm/yyyy")))` |
| L13 | Corte do acumulado | `=IF($B$6; MIN(DATE($B$2;12;31); $L$5); DATE($B$2;12;31))` | `=SE($B$6; MÍNIMO(DATA($B$2;12;31); $L$5); DATA($B$2;12;31))` |
| L14 | Corte equivalente no ano anterior | `=IF($L$13=EOMONTH($L$13;0); EOMONTH($L$13;-12); EDATE($L$13;-12))` | `=SE($L$13=FIMMÊS($L$13;0); FIMMÊS($L$13;-12); DATAM($L$13;-12))` |

Mensagens de estado:
- D2, Inglês: `="Período: "&TEXT($L$3;"dd/mm/yyyy")&" a "&TEXT($L$6;"dd/mm/yyyy")`; Português do Brasil: `="Período: "&TEXTO($L$3;"dd/mm/yyyy")&" a "&TEXTO($L$6;"dd/mm/yyyy")`
- D3: `="Comparação: "&$L$12` (igual nas duas versões)
- D4, Inglês: `=IF($L$6<$L$3; "Sem dados neste período: escolha outro ano ou mês"; "")`; Português do Brasil: `=SE($L$6<$L$3; "Sem dados neste período: escolha outro ano ou mês"; "")`

### 2.5 Bloco 1: cartões do período e comparação

Cabeçalhos na linha 11: A11 "Métrica", B11 "Período", C11 `="Comparação ("&$B$5&")"`, D11 "Variação", E11 "Sentido". Linhas 12 a 20:

| Linha | A (Métrica) | E (Sentido) | Formato de B e C |
|---|---|---|---|
| 12 | Investimento | neutro | `"R$ "#,##0.00` |
| 13 | Cliques | maior é melhor | `#,##0` |
| 14 | Vendas | maior é melhor | `#,##0` |
| 15 | Faturamento | maior é melhor | `"R$ "#,##0.00` |
| 16 | Custo por clique | menor é melhor | `"R$ "#,##0.00` |
| 17 | Taxa de conversão | maior é melhor | `0.00%` |
| 18 | Custo por aquisição | menor é melhor | `"R$ "#,##0.00` |
| 19 | ROAS | maior é melhor | `0.00"x"` |
| 20 | Ticket médio | maior é melhor | `"R$ "#,##0.00` |

**Coluna B, somas (linhas 12 a 15)**. B12, copiar para B13:B15 trocando `bInv` por `bCli`, `bVen`, `bFat`:
- Inglês: `=SUMIFS(bInv; bData; ">="&$L$3; bData; "<="&$L$6)`
- Português do Brasil: `=SOMASES(bInv; bData; ">="&$L$3; bData; "<="&$L$6)`

**Coluna C, somas de comparação (linhas 12 a 15)**. C12, copiar para C13:C15 trocando só o primeiro nome (`bInv`):
- Inglês:
```
=LET(col; bInv;
  IF($B$5="Nenhum"; "";
  IF($B$5="Média dos anos anteriores";
     IF($L$11=0; "";
        AVERAGE(MAP(SEQUENCE($L$11); LAMBDA(i;
          SUMIFS(col; bData; ">="&EDATE($L$3; -12*i);
                      bData; "<="&IF($L$6=EOMONTH($L$6;0); EOMONTH($L$6;-12*i); EDATE($L$6;-12*i)))))));
     SUMIFS(col; bData; ">="&$L$8; bData; "<="&$L$9))))
```
- Português do Brasil:
```
=LET(col; bInv;
  SE($B$5="Nenhum"; "";
  SE($B$5="Média dos anos anteriores";
     SE($L$11=0; "";
        MÉDIA(MAP(SEQUENCE($L$11); LAMBDA(i;
          SOMASES(col; bData; ">="&DATAM($L$3; -12*i);
                       bData; "<="&SE($L$6=FIMMÊS($L$6;0); FIMMÊS($L$6;-12*i); DATAM($L$6;-12*i)))))));
     SOMASES(col; bData; ">="&$L$8; bData; "<="&$L$9))))
```

**Linhas de razão (16 a 20), colunas B e C** (razão de somas, receita R22). Exemplo para a coluna B; a coluna C é igual trocando B por C:

| Linha | Inglês | Português do Brasil |
|---|---|---|
| 16 Custo por clique | `=IF(OR(B13=""; B13=0); ""; B12/B13)` | `=SE(OU(B13=""; B13=0); ""; B12/B13)` |
| 17 Taxa de conversão | `=IF(OR(B13=""; B13=0); ""; B14/B13)` | `=SE(OU(B13=""; B13=0); ""; B14/B13)` |
| 18 Custo por aquisição | `=IF(OR(B14=""; B14=0); ""; B12/B14)` | `=SE(OU(B14=""; B14=0); ""; B12/B14)` |
| 19 ROAS | `=IF(OR(B12=""; B12=0); ""; B15/B12)` | `=SE(OU(B12=""; B12=0); ""; B15/B12)` |
| 20 Ticket médio | `=IF(OR(B14=""; B14=0); ""; B15/B14)` | `=SE(OU(B14=""; B14=0); ""; B15/B14)` |

Na comparação "Média dos anos anteriores", a coluna C das razões fica certa automaticamente: as linhas 12 a 15 são médias de somas com o mesmo número de anos, e a razão de duas médias com o mesmo divisor é igual à razão das somas totais. [Absoluta, aritmética]

**Coluna D, variação**. D12 (copiar para D13:D16 e D18:D20), formato `+0.0%;-0.0%;0.0%`:
- Inglês: `=IF(OR(B12=""; C12=""); ""; IF(C12=0; IF(B12=0; 0; "novo"); (B12-C12)/ABS(C12)))`
- Português do Brasil: `=SE(OU(B12=""; C12=""); ""; SE(C12=0; SE(B12=0; 0; "novo"); (B12-C12)/ABS(C12)))`

D17 (taxa de conversão, em pontos percentuais), formato `+0.00" pontos percentuais";-0.00" pontos percentuais"`:
- Inglês: `=IF(OR(B17=""; C17=""); ""; (B17-C17)*100)`
- Português do Brasil: `=SE(OU(B17=""; C17=""); ""; (B17-C17)*100)`

**Gráficos de indicador** (receita R24): um para Faturamento (valor-chave `Painel!B15`, referência `Painel!C15`, comparação em percentual) e um para ROAS (`B19` contra `C19`). Para Custo por aquisição (`B18` contra `C18`), inverter as cores positiva e negativa.

### 2.6 Bloco 2: acumulado do ano até a mesma data

A22: `="Acumulado do ano até "&TEXT($L$13;"dd/mm")` (Português do Brasil: `TEXTO`). Cabeçalhos na linha 23: A23 "Métrica", B23 `=$B$2`, C23 `=$B$2-1`, D23 "Variação". Linhas 24 a 26 para Investimento, Vendas, Faturamento (troque `bInv` por `bVen` e `bFat`):

| Coluna | Inglês | Português do Brasil |
|---|---|---|
| B24 | `=SUMIFS(bInv; bData; ">="&DATE($B$2;1;1); bData; "<="&$L$13)` | `=SOMASES(bInv; bData; ">="&DATA($B$2;1;1); bData; "<="&$L$13)` |
| C24 | `=SUMIFS(bInv; bData; ">="&DATE($B$2-1;1;1); bData; "<="&$L$14)` | `=SOMASES(bInv; bData; ">="&DATA($B$2-1;1;1); bData; "<="&$L$14)` |
| D24 | `=IF(C24=0; IF(B24=0; 0; "novo"); (B24-C24)/ABS(C24))` | `=SE(C24=0; SE(B24=0; 0; "novo"); (B24-C24)/ABS(C24))` |

Linha 27, ROAS acumulado: B27 `=IF(B24=0; ""; B26/B24)` (`=SE(B24=0; ""; B26/B24)`), C27 igual com C, D27 com a fórmula de variação.

### 2.7 Bloco 3: mês a mês do ano escolhido contra o ano anterior

A30: `="Mês a mês: "&$B$2&" contra "&($B$2-1)`. Fórmula única em A31 (ocupa A31:F44):

- Inglês:
```
=LET(a; $B$2; corte; $L$13; corteAnt; $L$14; m; SEQUENCE(12);
  fat;     MAP(m; LAMBDA(i; IF(DATE(a;i;1)>corte; ""; SUMIFS(bFat; bAno; a; bMes; i; bData; "<="&corte))));
  inv;     MAP(m; LAMBDA(i; IF(DATE(a;i;1)>corte; ""; SUMIFS(bInv; bAno; a; bMes; i; bData; "<="&corte))));
  fatAnt;  MAP(m; LAMBDA(i; SUMIFS(bFat; bAno; a-1; bMes; i)));
  invAnt;  MAP(m; LAMBDA(i; SUMIFS(bInv; bAno; a-1; bMes; i)));
  baseAnt; MAP(m; LAMBDA(i; SUMIFS(bFat; bAno; a-1; bMes; i; bData; "<="&corteAnt)));
  var;     MAP(fat; baseAnt; LAMBDA(f; b; IF(f=""; ""; IF(b=0; IF(f=0; 0; "novo"); (f-b)/ABS(b)))));
  roas;    MAP(fat; inv; LAMBDA(f; v; IF(OR(f=""; v=0); ""; f/v)));
  roasAnt; MAP(fatAnt; invAnt; LAMBDA(f; v; IF(v=0; ""; f/v)));
  tFat;    SUMIFS(bFat; bData; ">="&DATE(a;1;1); bData; "<="&corte);
  tFatAnt; SUMIFS(bFat; bData; ">="&DATE(a-1;1;1); bData; "<="&corteAnt);
  tInv;    SUMIFS(bInv; bData; ">="&DATE(a;1;1); bData; "<="&corte);
  tInvAnt; SUMIFS(bInv; bData; ">="&DATE(a-1;1;1); bData; "<="&corteAnt);
  VSTACK(
    HSTACK("Mês"; "Faturamento "&a; "Faturamento "&(a-1); "Variação"; "ROAS "&a; "ROAS "&(a-1));
    HSTACK(Listas!B3:B14; fat; fatAnt; var; roas; roasAnt);
    HSTACK("Total até "&TEXT(corte; "dd/mm"); tFat; tFatAnt;
           IF(tFatAnt=0; ""; (tFat-tFatAnt)/ABS(tFatAnt));
           IF(tInv=0; ""; tFat/tInv); IF(tInvAnt=0; ""; tFatAnt/tInvAnt))))
```
- Português do Brasil:
```
=LET(a; $B$2; corte; $L$13; corteAnt; $L$14; m; SEQUENCE(12);
  fat;     MAP(m; LAMBDA(i; SE(DATA(a;i;1)>corte; ""; SOMASES(bFat; bAno; a; bMes; i; bData; "<="&corte))));
  inv;     MAP(m; LAMBDA(i; SE(DATA(a;i;1)>corte; ""; SOMASES(bInv; bAno; a; bMes; i; bData; "<="&corte))));
  fatAnt;  MAP(m; LAMBDA(i; SOMASES(bFat; bAno; a-1; bMes; i)));
  invAnt;  MAP(m; LAMBDA(i; SOMASES(bInv; bAno; a-1; bMes; i)));
  baseAnt; MAP(m; LAMBDA(i; SOMASES(bFat; bAno; a-1; bMes; i; bData; "<="&corteAnt)));
  var;     MAP(fat; baseAnt; LAMBDA(f; b; SE(f=""; ""; SE(b=0; SE(f=0; 0; "novo"); (f-b)/ABS(b)))));
  roas;    MAP(fat; inv; LAMBDA(f; v; SE(OU(f=""; v=0); ""; f/v)));
  roasAnt; MAP(fatAnt; invAnt; LAMBDA(f; v; SE(v=0; ""; f/v)));
  tFat;    SOMASES(bFat; bData; ">="&DATA(a;1;1); bData; "<="&corte);
  tFatAnt; SOMASES(bFat; bData; ">="&DATA(a-1;1;1); bData; "<="&corteAnt);
  tInv;    SOMASES(bInv; bData; ">="&DATA(a;1;1); bData; "<="&corte);
  tInvAnt; SOMASES(bInv; bData; ">="&DATA(a-1;1;1); bData; "<="&corteAnt);
  VSTACK(
    HSTACK("Mês"; "Faturamento "&a; "Faturamento "&(a-1); "Variação"; "ROAS "&a; "ROAS "&(a-1));
    HSTACK(Listas!B3:B14; fat; fatAnt; var; roas; roasAnt);
    HSTACK("Total até "&TEXTO(corte; "dd/mm"); tFat; tFatAnt;
           SE(tFatAnt=0; ""; (tFat-tFatAnt)/ABS(tFatAnt));
           SE(tInv=0; ""; tFat/tInv); SE(tInvAnt=0; ""; tFatAnt/tInvAnt))))
```

Notas do bloco:
- A coluna do ano anterior mostra o **mês inteiro** (bom para o gráfico), mas a variação do mês em andamento compara só até o dia equivalente (`baseAnt`), e o total compara acumulado com acumulado (R10). A soma visual da coluna C pode, por isso, ser maior que o total da linha 44: escreva isso numa nota da célula C44.
- **Gráfico "ano atual contra ano anterior"**: Inserir > Gráfico com intervalo `A31:C43`, tipo "Combinado" (colunas para o ano escolhido, linha para o ano anterior), "Usar a linha 31 como cabeçalho" e "Usar a coluna A como rótulos". Os nomes das séries acompanham o seletor porque os cabeçalhos são fórmulas. Meses futuros ficam vazios (""), não zerados. [Forte para o comportamento; Indeterminado para "" ser desenhado como lacuna: lacuna L5]

### 2.8 Bloco 4: dia a dia do mês escolhido

A47: `=IF($L$2=0; "Dia a dia: escolha um mês"; "Dia a dia: "&$B$3&" de "&$B$2)` (`SE` em português). Fórmula em A48 (ocupa até A48:H79):

- Inglês:
```
=IF($L$2=0; "Escolha um mês no seletor para ver os dias";
  LET(d; SEQUENCE($L$4-$L$3+1; 1; $L$3); ult; $L$5;
    inv;  MAP(d; LAMBDA(x; IF(x>ult; ""; SUMIFS(bInv; bData; x))));
    ven;  MAP(d; LAMBDA(x; IF(x>ult; ""; SUMIFS(bVen; bData; x))));
    fat;  MAP(d; LAMBDA(x; IF(x>ult; ""; SUMIFS(bFat; bData; x))));
    roas; MAP(inv; fat; LAMBDA(i; f; IF(OR(i=""; i=0); ""; f/i)));
    ant;  MAP(d; LAMBDA(x; IF(AND(MONTH(x)=2; DAY(x)=29); ""; SUMIFS(bFat; bData; EDATE(x; -12)))));
    var;  MAP(fat; ant; LAMBDA(f; a; IF(OR(f=""; a=""); ""; IF(a=0; IF(f=0; 0; "novo"); (f-a)/ABS(a)))));
    VSTACK(
      HSTACK("Data"; "Dia"; "Investimento"; "Vendas"; "Faturamento"; "ROAS"; "Faturamento um ano antes"; "Variação");
      HSTACK(d; MAP(d; LAMBDA(x; TEXT(x; "ddd"))); inv; ven; fat; roas; ant; var))))
```
- Português do Brasil:
```
=SE($L$2=0; "Escolha um mês no seletor para ver os dias";
  LET(d; SEQUENCE($L$4-$L$3+1; 1; $L$3); ult; $L$5;
    inv;  MAP(d; LAMBDA(x; SE(x>ult; ""; SOMASES(bInv; bData; x))));
    ven;  MAP(d; LAMBDA(x; SE(x>ult; ""; SOMASES(bVen; bData; x))));
    fat;  MAP(d; LAMBDA(x; SE(x>ult; ""; SOMASES(bFat; bData; x))));
    roas; MAP(inv; fat; LAMBDA(i; f; SE(OU(i=""; i=0); ""; f/i)));
    ant;  MAP(d; LAMBDA(x; SE(E(MÊS(x)=2; DIA(x)=29); ""; SOMASES(bFat; bData; DATAM(x; -12)))));
    var;  MAP(fat; ant; LAMBDA(f; a; SE(OU(f=""; a=""); ""; SE(a=0; SE(f=0; 0; "novo"); (f-a)/ABS(a)))));
    VSTACK(
      HSTACK("Data"; "Dia"; "Investimento"; "Vendas"; "Faturamento"; "ROAS"; "Faturamento um ano antes"; "Variação");
      HSTACK(d; MAP(d; LAMBDA(x; TEXTO(x; "ddd"))); inv; ven; fat; roas; ant; var))))
```

Notas: formate A49:A79 como `dd/mm`; `TEXT(x;"ddd")` sai em português ("seg", "ter") na localidade Brasil [Absoluta: guia de formatos]. A comparação "um ano antes" usa a mesma data do calendário; para o varejo, troque `EDATE(x; -12)` por `x-364` (mesmo dia da semana, R7). Se a base tiver hora na coluna Data, `SUMIFS(...; bData; x)` não encontra nada: limpe a hora na origem. Para o caso "Mostrar detalhes" (B7), use a receita R21 numa área abaixo (A125) com as linhas brutas do período.

### 2.9 Bloco 5: histórico de todos os anos

A82: "Histórico anual". Fórmula em A83:

- Inglês:
```
=LET(pri; MIN(bData); ult; MAX(bData); anoIni; YEAR(pri); anoFim; YEAR(ult);
  anos; SEQUENCE(anoFim-anoIni+1; 1; anoFim; -1);
  inv;  MAP(anos; LAMBDA(a; SUMIFS(bInv; bAno; a)));
  ven;  MAP(anos; LAMBDA(a; SUMIFS(bVen; bAno; a)));
  fat;  MAP(anos; LAMBDA(a; SUMIFS(bFat; bAno; a)));
  roas; MAP(inv; fat; LAMBDA(i; f; IF(i=0; ""; f/i)));
  var;  MAP(anos; fat; LAMBDA(a; f; IF(a=anoIni; "";
          LET(p; IF(a=anoFim;
                    SUMIFS(bFat; bData; ">="&DATE(a-1;1;1); bData; "<="&IF(ult=EOMONTH(ult;0); EOMONTH(ult;-12); EDATE(ult;-12)));
                    SUMIFS(bFat; bAno; a-1));
              IF(p=0; IF(f=0; 0; "novo"); (f-p)/ABS(p))))));
  sit;  MAP(anos; LAMBDA(a; IF(a=anoFim; "parcial até "&TEXT(ult; "dd/mm");
          IF(AND(a=anoIni; pri>DATE(anoIni;1;1)); "parcial desde "&TEXT(pri; "dd/mm"); "completo"))));
  VSTACK(
    HSTACK("Ano"; "Investimento"; "Vendas"; "Faturamento"; "ROAS"; "Variação do faturamento"; "Situação");
    HSTACK(anos; inv; ven; fat; roas; var; sit)))
```
- Português do Brasil:
```
=LET(pri; MÍNIMO(bData); ult; MÁXIMO(bData); anoIni; ANO(pri); anoFim; ANO(ult);
  anos; SEQUENCE(anoFim-anoIni+1; 1; anoFim; -1);
  inv;  MAP(anos; LAMBDA(a; SOMASES(bInv; bAno; a)));
  ven;  MAP(anos; LAMBDA(a; SOMASES(bVen; bAno; a)));
  fat;  MAP(anos; LAMBDA(a; SOMASES(bFat; bAno; a)));
  roas; MAP(inv; fat; LAMBDA(i; f; SE(i=0; ""; f/i)));
  var;  MAP(anos; fat; LAMBDA(a; f; SE(a=anoIni; "";
          LET(p; SE(a=anoFim;
                    SOMASES(bFat; bData; ">="&DATA(a-1;1;1); bData; "<="&SE(ult=FIMMÊS(ult;0); FIMMÊS(ult;-12); DATAM(ult;-12)));
                    SOMASES(bFat; bAno; a-1));
              SE(p=0; SE(f=0; 0; "novo"); (f-p)/ABS(p))))));
  sit;  MAP(anos; LAMBDA(a; SE(a=anoFim; "parcial até "&TEXTO(ult; "dd/mm");
          SE(E(a=anoIni; pri>DATA(anoIni;1;1)); "parcial desde "&TEXTO(pri; "dd/mm"); "completo"))));
  VSTACK(
    HSTACK("Ano"; "Investimento"; "Vendas"; "Faturamento"; "ROAS"; "Variação do faturamento"; "Situação");
    HSTACK(anos; inv; ven; fat; roas; var; sit)))
```

Nota: a variação do ano corrente compara o acumulado até a última data com o mesmo intervalo do ano anterior (comparável); a dos demais anos compara ano inteiro com ano inteiro.

A106: "Faturamento por mês, todos os anos". Fórmula em A107: receita R15 (grade 12 × anos com total). Gráfico de linhas sobre a grade (uma linha por ano) ou mapa de calor por formatação condicional (2.11).

**Alternativa sem fórmulas para leitores**: numa aba "Explorar", tabela dinâmica da receita R16 sobre a Base com duas segmentações de dados (Data e, se houver, Produto). Leitores filtram por conta própria sem mexer nos seletores do Painel (matriz M1).

**Teste rápido de aceitação** (a skill deve pedir ao usuário, ou fazer se tiver acesso de leitura ao arquivo convertido): (1) escolher um mês com dados e conferir B15 com `=SUM(FILTER(bFat; bIniMes=DATE(ano;mês;1)))`; (2) escolher fevereiro de um ano bissexto e o ano seguinte, conferir que C15 inclui o dia 29; (3) mudar "Comparar com" para "Média dos anos anteriores" e conferir L11; (4) procurar `#REF!`, `#N/A`, `#ERROR!`, `#VALUE!`, `#NAME?` na aba.

### 2.10 Série do gráfico principal (aba Serie)

`Serie!A1`: fórmula da receita R13 (granularidade de B4). Para a série acompanhar o seletor de outra aba, troque `$B$4`, `$L$3`, `$L$6` por `Painel!$B$4`, `Painel!$L$3`, `Painel!$L$6`. Formate `Serie!A2:A400` como `dd/mm/yy`.

Gráfico no Painel: Inserir > Gráfico, intervalo `Serie!A1:B400`, tipo Colunas (ou Linhas para "Dia"), "Usar a linha 1 como cabeçalho". O título fica numa célula acima do gráfico: `="Faturamento por "&LOWER($B$4)&" de "&$B$3&" de "&$B$2` (Português do Brasil: `MINÚSCULA` no lugar de `LOWER`, conforme a lista oficial em português).

### 2.11 Formatação condicional

Regras com fórmula personalizada (Formatar > Formatação condicional > "A fórmula personalizada é"). A fórmula é escrita para a primeira célula do intervalo e se desloca; travar colunas com `$`. Todas as referências são da própria aba (outra aba exigiria INDIRECT). [Absoluta: https://support.google.com/docs/answer/78413]

| # | Intervalo | Objetivo | Inglês | Português do Brasil | Estilo |
|---|---|---|---|---|---|
| 1 | D12:D20 | Variação boa | `=AND(ISNUMBER($D12); OR(AND($E12="maior é melhor"; $D12>0); AND($E12="menor é melhor"; $D12<0)))` | `=E(ÉNÚM($D12); OU(E($E12="maior é melhor"; $D12>0); E($E12="menor é melhor"; $D12<0)))` | texto verde escuro, fundo verde claro |
| 2 | D12:D20 | Variação ruim | `=AND(ISNUMBER($D12); OR(AND($E12="maior é melhor"; $D12<0); AND($E12="menor é melhor"; $D12>0)))` | `=E(ÉNÚM($D12); OU(E($E12="maior é melhor"; $D12<0); E($E12="menor é melhor"; $D12>0)))` | texto vermelho escuro, fundo vermelho claro |
| 3 | D24:D27 | Acumulado bom ou ruim | `=AND(ISNUMBER($D24); $D24>0)` e `=AND(ISNUMBER($D24); $D24<0)` | `=E(ÉNÚM($D24); $D24>0)` e `=E(ÉNÚM($D24); $D24<0)` | verde e vermelho |
| 4 | A32:F43 | Meses ainda não ocorridos em cinza | `=DATE($B$2; ROW()-31; 1)>$L$13` | `=DATA($B$2; LIN()-31; 1)>$L$13` | texto cinza |
| 5 | A32:F43 | Mês escolhido em destaque | `=ROW()-31=$L$2` | `=LIN()-31=$L$2` | negrito, fundo azul claro |
| 6 | D32:D44 | Variação mensal | `=AND(ISNUMBER($D32); $D32>0)` e `<0` | `=E(ÉNÚM($D32); $D32>0)` e `<0` | verde e vermelho |
| 7 | A49:H79 | Fim de semana | `=AND(ISNUMBER($A49); WEEKDAY($A49; 2)>5)` | `=E(ÉNÚM($A49); WEEKDAY($A49; 2)>5)` | fundo cinza claro |
| 8 | H49:H79 | Variação diária | `=AND(ISNUMBER($H49); $H49>0)` e `<0` | `=E(ÉNÚM($H49); $H49>0)` e `<0` | verde e vermelho |
| 9 | B108:Z119 | Mapa de calor do histórico | escala de cores (mínimo branco, máximo verde) | igual | escala de cores |
| 10 | D4 | Aviso | `=$D$4<>""` | `=$D$4<>""` | texto vermelho, negrito |
| 11 | G84:G103 | Ano parcial | `=LEFT($G84; 7)="parcial"` | `=ESQUERDA($G84; 7)="parcial"` | itálico cinza |

Ordem das regras importa (a primeira que casa vence): coloque as de destaque (5) acima das de cinza (4). A regra 4 usa `ROW()`: se o bloco for movido, ajuste o deslocamento 31. [Forte]

**Atenção ao "novo"**: as regras 1 a 3, 6 e 8 usam `ISNUMBER`, então "novo" e "" ficam sem cor. [Forte]

---

## 3. Apps Script de referência

Regras gerais (do estudo anterior e da referência oficial):
- Fórmulas gravadas por script: nomes em **inglês** e separador `;` numa planilha de localidade Brasil. [Forte]
- Gatilho simples `onEdit(e)`: roda quando um usuário edita; **não roda** para edições feitas por script ou pela interface de programação, **não roda** para quem abriu em modo leitura ou comentário, limite de 30 segundos, pode modificar o próprio arquivo, não pode usar serviços que exigem autorização. [Absoluta: https://developers.google.com/apps-script/guides/triggers]
- Valor de caixa de seleção em `e.value` chega como texto `"TRUE"`/`"FALSE"`. [Forte: comunidade; coerente com o objeto de evento]
- Serviço avançado Sheets (Editor > Serviços > Google Sheets API) para visualizações de filtro e gráfico de indicador: `Sheets.Spreadsheets.batchUpdate({requests: [...]}, spreadsheetId)`. [Absoluta: https://developers.google.com/apps-script/advanced/sheets]

### 3.A Filtro comum por script (período, valores e fórmula)

```javascript
// Filtro comum: visível para TODOS. Uma aba tem no máximo um filtro.
function filtrarBasePeloPeriodo() {
  const ss = SpreadsheetApp.getActive();
  const base = ss.getSheetByName('Base');
  const painel = ss.getSheetByName('Painel');
  const inicio = painel.getRange('L3').getValue();   // objeto Date
  const fim = painel.getRange('L6').getValue();

  let filtro = base.getFilter();
  if (!filtro) filtro = base.getRange('A1:I' + base.getLastRow()).createFilter();

  // "Entre duas datas" não existe como critério de filtro: usar fórmula personalizada.
  // Fórmula com nomes em inglês e ';' (localidade Brasil). Datas montadas como DATE(...)
  // para não depender de formato de texto.
  const f = (d) => 'DATE(' + d.getFullYear() + ';' + (d.getMonth() + 1) + ';' + d.getDate() + ')';
  const criterio = SpreadsheetApp.newFilterCriteria()
    .whenFormulaSatisfied('=AND(A:A>=' + f(inicio) + ';A:A<=' + f(fim) + ')')
    .build();
  filtro.setColumnFilterCriteria(1, criterio); // 1 = coluna A (posição na aba, começa em 1)
}

// Outros critérios úteis
function exemplosDeCriterios() {
  const filtro = SpreadsheetApp.getActive().getSheetByName('Base').getFilter();
  // Datas depois de uma data fixa
  filtro.setColumnFilterCriteria(1, SpreadsheetApp.newFilterCriteria()
    .whenDateAfter(new Date(2026, 0, 1)).build());
  // Datas relativas: TODAY, TOMORROW, YESTERDAY, PAST_WEEK, PAST_MONTH, PAST_YEAR
  filtro.setColumnFilterCriteria(1, SpreadsheetApp.newFilterCriteria()
    .whenDateAfter(SpreadsheetApp.RelativeDate.PAST_MONTH).build());
  // Esconder valores de uma coluna de texto (só em abas comuns)
  // filtro.setColumnFilterCriteria(10, SpreadsheetApp.newFilterCriteria().setHiddenValues(['Teste']).build());
  // Faixa numérica (inclusiva)
  filtro.setColumnFilterCriteria(5, SpreadsheetApp.newFilterCriteria().whenNumberBetween(1000, 50000).build());
  filtro.sort(1, false); // ordena pela coluna A, decrescente
}

function limparFiltro() {
  const filtro = SpreadsheetApp.getActive().getSheetByName('Base').getFilter();
  if (filtro) filtro.remove();
}
```
Fontes [Absoluta]: https://developers.google.com/apps-script/reference/spreadsheet/filter ; https://developers.google.com/apps-script/reference/spreadsheet/filter-criteria-builder (métodos `whenDateAfter(date)` e `whenDateAfter(RelativeDate)`, `whenDateBefore`, `whenDateEqualTo`, `whenDateEqualToAny`, `whenDateNotEqualTo`, `whenNumberBetween`, `whenNumberEqualToAny`, `whenTextContains`, `whenTextEqualToAny`, `whenCellEmpty`, `whenCellNotEmpty`, `whenFormulaSatisfied`, `setHiddenValues`; `setVisibleValues` só para filtros de tabela dinâmica); https://developers.google.com/apps-script/reference/spreadsheet/relative-date ; https://developers.google.com/apps-script/reference/spreadsheet/range (`createFilter`: "não é possível criar mais de um filtro numa aba"). O estilo de fórmula com coluna inteira (`=B:B<C:C`) é o do exemplo oficial de `whenFormulaSatisfied`. Separador `;` dentro dessa fórmula numa planilha pt-BR: [Fraca] (lacuna L7).

### 3.B Visualização de filtro pela interface de programação (serviço avançado Sheets)

```javascript
// Cria uma visualização de filtro salva (cada pessoa aplica a sua; não muda a tela dos outros)
// e devolve o link direto para ela.
function criarVisualizacaoDeFiltroDoMes(ano, mes) {
  const ss = SpreadsheetApp.getActive();
  const base = ss.getSheetByName('Base');
  const sheetId = base.getSheetId();
  const ini = 'DATE(' + ano + ';' + mes + ';1)';
  const fim = 'EOMONTH(' + ini + ';0)';
  const pedido = {
    addFilterView: {
      filter: {
        title: 'Mês ' + mes + '/' + ano,
        range: {sheetId: sheetId, startRowIndex: 0, startColumnIndex: 0, endColumnIndex: 9},
        filterSpecs: [{
          columnIndex: 0, // coluna A, índice começando em ZERO na interface de programação
          filterCriteria: {condition: {type: 'CUSTOM_FORMULA',
            values: [{userEnteredValue: '=AND(A:A>=' + ini + ';A:A<=' + fim + ')'}]}}
        }],
        sortSpecs: [{dimensionIndex: 0, sortOrder: 'ASCENDING'}]
      }
    }
  };
  const resp = Sheets.Spreadsheets.batchUpdate({requests: [pedido]}, ss.getId());
  const fvid = resp.replies[0].addFilterView.filter.filterViewId;
  const url = ss.getUrl() + '#gid=' + sheetId + '&fvid=' + fvid;
  Logger.log(url);
  return url;
}
```
Fatos [Absoluta: https://developers.google.com/workspace/sheets/api/guides/filters ; referência `FilterView`, `FilterSpec`, `ConditionType`]:
- Uma aba tem um filtro comum; pode ter várias visualizações de filtro salvas, aplicadas uma por vez; link direto `#gid=<id da aba>&fvid=<id da visualização>`.
- `FilterView` pode ser apoiada em `range`, `namedRangeId` ou `tableId` (Tabela). O campo `criteria` (mapa por coluna, usado no exemplo antigo da documentação) está **obsoleto**: use `filterSpecs`.
- Condições aceitas em filtros: `DATE_EQ`, `DATE_BEFORE`, `DATE_AFTER` (com data relativa), `NUMBER_*`, `TEXT_*`, `BLANK`, `NOT_BLANK`, `CUSTOM_FORMULA`. `DATE_ON_OR_AFTER`, `DATE_ON_OR_BEFORE`, `DATE_BETWEEN`, `DATE_NOT_BETWEEN` são "suportados por validação de dados" apenas. `userEnteredValue` é lido "como se o usuário tivesse digitado numa célula" e aceita fórmula começando com `=`.
- O SpreadsheetApp **não tem** classe de visualização de filtro: só pela interface de programação. [Forte, por ausência na lista de classes]

### 3.C Segmentação de dados por script

```javascript
// Segmentação na MESMA aba dos dados: filtra gráficos e tabelas dinâmicas dessa aba
// e oculta linhas da base (o que faz SUBTOTAL reagir, receita R20).
function criarSegmentacoes() {
  const ss = SpreadsheetApp.getActive();
  const aba = ss.getSheetByName('Explorar');           // aba com a cópia ou a tabela dinâmica
  const dados = aba.getRange('A1:I40000');             // MESMO intervalo para todas as segmentações
  const segAno = aba.insertSlicer(dados, 1, 12);       // âncora: linha 1, coluna L
  segAno.setTitle('Ano')
        .setColumnFilterCriteria(6, null)              // coluna F (Ano), posição relativa ao intervalo; null = sem filtro
        .setApplyToPivotTables(true);
  const segMes = aba.insertSlicer(dados, 4, 12);
  segMes.setTitle('Mês').setColumnFilterCriteria(7, null).setApplyToPivotTables(true);

  // Exemplo de critério já aplicado: últimos 30 dias na coluna Data
  const segData = aba.insertSlicer(dados, 7, 12);
  segData.setTitle('Período')
         .setColumnFilterCriteria(1, SpreadsheetApp.newFilterCriteria()
           .whenDateAfter(SpreadsheetApp.RelativeDate.PAST_MONTH).build());
}
```
Fatos: `Sheet.insertSlicer(range, anchorRowPos, anchorColPos[, offsetX, offsetY])`; `Slicer.setColumnFilterCriteria(columnPosition, filterCriteria)` ("um valor nulo reinicia o filtro"); `getColumnPosition()` é "relativa ao intervalo de dados da segmentação"; `setApplyToPivotTables(boolean)`; a classe descreve a segmentação como algo que filtra "intervalos, gráficos e tabelas dinâmicas de maneira não colaborativa". Na interface de programação, `applyToPivotTables` "se não definido, padrão verdadeiro". [Absoluta: https://developers.google.com/apps-script/reference/spreadsheet/slicer ; https://developers.google.com/apps-script/reference/spreadsheet/sheet ; referência `SlicerSpec`] Se o critério gravado por script vira o "padrão" visto por todos: [Indeterminado] (lacuna L13). Se a posição de coluna é base 1 (como em `Filter`): [Fraca], dedução pelo padrão do SpreadsheetApp.

### 3.D Tabela dinâmica com agrupamento por ano e mês e campo calculado

```javascript
function criarDinamicaAnosLadoALado() {
  const ss = SpreadsheetApp.getActive();
  const base = ss.getSheetByName('Base');
  const destino = ss.getSheetByName('Explorar').getRange('A1');
  const td = destino.createPivotTable(base.getRange('A1:E40000'));

  const linhas = td.addRowGroup(1);                     // coluna A (Data), número absoluto da coluna
  linhas.setDateTimeGroupingRule(SpreadsheetApp.DateTimeGroupingRuleType.MONTH);
  const colunas = td.addColumnGroup(1);                 // mesma coluna Data nas colunas
  colunas.setDateTimeGroupingRule(SpreadsheetApp.DateTimeGroupingRuleType.YEAR);

  td.addPivotValue(5, SpreadsheetApp.PivotTableSummarizeFunction.SUM)   // Faturamento
    .setDisplayName('Faturamento');
  td.addCalculatedPivotValue('ROAS', '=SUM(Faturamento)/SUM(Investimento)');
  td.addCalculatedPivotValue('Conversão', '=SUM(Vendas)/SUM(Cliques)');

  // Filtro por condição: só linhas com data preenchida (evita o grupo "(vazio)")
  td.addFilter(1, SpreadsheetApp.newFilterCriteria().whenCellNotEmpty().build());
}
```
Fatos [Absoluta: https://developers.google.com/apps-script/reference/spreadsheet/pivot-table ; https://developers.google.com/apps-script/reference/spreadsheet/pivot-group ; https://developers.google.com/apps-script/reference/spreadsheet/date-time-grouping-rule-type ; https://developers.google.com/apps-script/reference/spreadsheet/pivot-table-summarize-function]: `Range.createPivotTable(sourceData)`; `addRowGroup`, `addColumnGroup`, `addPivotValue`, `addFilter` recebem o **número absoluto da coluna na aba** (1 = A); `addCalculatedPivotValue(nome, fórmula)`; `PivotGroup.setDateTimeGroupingRule(tipo)` com os 15 tipos (mais `UNSUPPORTED`); `PivotTableSummarizeFunction.CUSTOM` "válido só para campos calculados". Usar a mesma coluna de data em linhas e colunas ao mesmo tempo funciona na interface [Forte: InfoInspired]; pelo Apps Script, [Fraca] sem teste.

### 3.E Agrupamento de linhas e colunas com +/− por script

```javascript
function montarGrupos() {
  const p = SpreadsheetApp.getActive().getSheetByName('Painel');
  // Controle do grupo ACIMA do grupo (BEFORE) ou ABAIXO (AFTER). Defina antes de agrupar:
  // com BEFORE, tentar agrupar a partir da linha 1 gera erro.
  p.setRowGroupControlPosition(SpreadsheetApp.GroupControlTogglePosition.BEFORE);
  p.getRange('48:79').shiftRowGroupDepth(1);      // grupo do bloco "dia a dia" (profundidade 1)
  p.getRange('83:121').shiftRowGroupDepth(1);     // grupo do histórico
  p.getRange('K:L').shiftColumnGroupDepth(1);     // colunas auxiliares
  p.getRowGroup(48, 1).collapse();                // recolhe (o índice pode ser qualquer linha do grupo)
  p.getColumnGroup(11, 1).collapse();             // recolhe K:L
}

function abrirTudo()   { SpreadsheetApp.getActive().getSheetByName('Painel').expandAllRowGroups(); }
function fecharTudo()  { SpreadsheetApp.getActive().getSheetByName('Painel').collapseAllRowGroups(); }
function nivel(n)      { SpreadsheetApp.getActive().getSheetByName('Painel').expandRowGroupsUpToDepth(n); }
```
Fatos [Absoluta: https://developers.google.com/apps-script/reference/spreadsheet/range ; .../sheet ; .../group ; .../group-control-toggle-position]: `shiftRowGroupDepth(delta)` cria, altera ou destrói grupos; sem efeito abaixo de zero ou acima de oito níveis; com controle `BEFORE`, alterar a profundidade da primeira linha dá erro. `Group` tem `collapse()`, `expand()`, `isCollapsed()`, `getDepth()`, `getRange()`, `getControlIndex()`, `remove()`. `Sheet.getRowGroup(índice, profundidade)` devolve o grupo ou lança exceção se não existir. `Range.collapseGroups()` e `expandGroups()` agem nos grupos contidos no intervalo. `Range.shiftColumnGroupDepth(delta)` e `Sheet.getColumnGroup(índiceDaColuna, profundidade)` são os equivalentes para colunas. [Absoluta]

Lembrete: recolher um grupo **oculta linhas para todos** e faz gráficos que leem essas linhas perderem os dados (achado 9).

### 3.F Gatilho de edição: caixa que oculta ou mostra linhas, filho que volta para "Todos", título de gráfico

```javascript
// Gatilho SIMPLES: basta existir com este nome. Roda só quando uma pessoa com permissão de edição altera uma célula.
function onEdit(e) {
  if (!e || !e.range) return;
  const aba = e.range.getSheet();
  if (aba.getName() !== 'Painel') return;
  const a1 = e.range.getA1Notation();

  // 1) Caixa "Mostrar detalhes" em B7: mostra ou oculta as linhas 125 a 400 (área de detalhes)
  if (a1 === 'B7') {
    if (e.value === 'TRUE') aba.showRows(125, 276);
    else aba.hideRows(125, 276);
  }

  // 2) Lista dependente: ao trocar o pai (B8), o filho (B9) volta para "Todos"
  if (a1 === 'B8') aba.getRange('B9').setValue('Todos');

  // 3) Título do gráfico principal acompanha Ano, Mês e Granularidade
  if (['B2', 'B3', 'B4'].indexOf(a1) !== -1) atualizarTituloDoGrafico_(aba);
}

function atualizarTituloDoGrafico_(aba) {
  const ano = aba.getRange('B2').getDisplayValue();
  const mes = aba.getRange('B3').getDisplayValue();
  const gran = aba.getRange('B4').getDisplayValue();
  const graficos = aba.getCharts();
  if (!graficos.length) return;
  const novo = graficos[0].modify()
    .setOption('title', 'Faturamento por ' + gran.toLowerCase() + ' · ' + mes + ' de ' + ano)
    .build();
  aba.updateChart(novo);
}
```
Fatos: `hideRows(índice, quantidade)`, `showRows(índice, quantidade)`, `isRowHiddenByUser`, `isRowHiddenByFilter` [Absoluta: referência de Sheet]; `chart.modify()...build()` e `sheet.updateChart(chart)` [Absoluta: exemplo oficial de `updateChart`]; título via `setOption('title', ...)` [Absoluta: estudo anterior 4.6]. Restrições do gatilho simples na abertura desta seção. Quando o seletor muda por fórmula ou por script, o `onEdit` não dispara. [Absoluta]

**Alternativa sem script para "Mostrar detalhes"**: receita R21 (a fórmula devolve "" quando desmarcado) + grupo de linhas (3.E) que o usuário abre e fecha com o +/−.

### 3.G Construtor dos seletores, da validação e da formatação condicional

```javascript
function montarSeletoresEFormatos() {
  const ss = SpreadsheetApp.getActive();
  ss.setSpreadsheetLocale('pt_BR');                    // garante ';' e vírgula decimal
  const p = ss.getSheetByName('Painel');
  const l = ss.getSheetByName('Listas');
  const lista = (faixa, ajuda) => SpreadsheetApp.newDataValidation()
      .requireValueInRange(l.getRange(faixa), true)    // true = mostrar a seta ou o chip
      .setAllowInvalid(false).setHelpText(ajuda).build();

  p.getRange('B2').setDataValidation(lista('A2:A60', 'Escolha o ano'));
  p.getRange('B3').setDataValidation(lista('B2:B14', 'Escolha o mês ou "Ano inteiro"'));
  p.getRange('B4').setDataValidation(lista('C2:C5', 'Dia, Semana, Mês ou Ano'));
  p.getRange('B5').setDataValidation(lista('D2:D5', 'Base de comparação'));
  p.getRange('B6:B7').insertCheckboxes();
  p.getRange('B6').setValue(true);
  p.getRange('B2:B7').setBackground('#FFF8E1');      // cor de "campo de entrada"

  // Formatação condicional (fórmulas em inglês com ';')
  const verde = (faixa, f) => SpreadsheetApp.newConditionalFormatRule().whenFormulaSatisfied(f)
      .setFontColor('#137333').setBackground('#E6F4EA').setRanges([p.getRange(faixa)]).build();
  const vermelho = (faixa, f) => SpreadsheetApp.newConditionalFormatRule().whenFormulaSatisfied(f)
      .setFontColor('#A50E0E').setBackground('#FCE8E6').setRanges([p.getRange(faixa)]).build();
  const regras = [
    SpreadsheetApp.newConditionalFormatRule().whenFormulaSatisfied('=ROW()-31=$L$2')
      .setBold(true).setBackground('#E8F0FE').setRanges([p.getRange('A32:F43')]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenFormulaSatisfied('=DATE($B$2;ROW()-31;1)>$L$13')
      .setFontColor('#9AA0A6').setRanges([p.getRange('A32:F43')]).build(),
    verde('D12:D20', '=AND(ISNUMBER($D12);OR(AND($E12="maior é melhor";$D12>0);AND($E12="menor é melhor";$D12<0)))'),
    vermelho('D12:D20', '=AND(ISNUMBER($D12);OR(AND($E12="maior é melhor";$D12<0);AND($E12="menor é melhor";$D12>0)))'),
    verde('D32:D44', '=AND(ISNUMBER($D32);$D32>0)'),
    vermelho('D32:D44', '=AND(ISNUMBER($D32);$D32<0)'),
    SpreadsheetApp.newConditionalFormatRule().whenFormulaSatisfied('=AND(ISNUMBER($A49);WEEKDAY($A49;2)>5)')
      .setBackground('#F1F3F4').setRanges([p.getRange('A49:H79')]).build(),
    SpreadsheetApp.newConditionalFormatRule()
      .setGradientMinpoint('#FFFFFF').setGradientMaxpoint('#57BB8A')
      .setRanges([p.getRange('B108:Z119')]).build()
  ];
  p.setConditionalFormatRules(p.getConditionalFormatRules().concat(regras));
}
```
Fatos [Absoluta: referência de DataValidationBuilder, ConditionalFormatRuleBuilder, `Range.insertCheckboxes`]; acrescentar regras exige ler as existentes e concatenar, porque `setConditionalFormatRules` substitui todas (estudo anterior 4.3).

### 3.H Gráfico de indicador pelo serviço avançado (referência)

Ver o estudo anterior, seção 4.6 (`scorecardChart` com `keyValueData`, `baselineValueData`, `baselineValueFormat.comparisonType` = `PERCENTAGE_DIFFERENCE`). Para o painel: chave `Painel!B15`, referência `Painel!C15`. Campos para inverter cores: `baselineValueFormat.positiveColorStyle` e `negativeColorStyle`. [Absoluta: https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/charts]

### 3.I Estratégia para dados ocultos num gráfico criado por script

```javascript
// Fazer um gráfico continuar mostrando linhas ocultas (por exemplo, um bloco recolhido em grupo)
const g = sh.newChart().setChartType(Charts.ChartType.LINE)
  .addRange(sh.getRange('A31:C43')).setNumHeaders(1)
  .setHiddenDimensionStrategy(Charts.ChartHiddenDimensionStrategy.SHOW_BOTH)
  .setPosition(30, 9, 0, 0).build();
sh.insertChart(g);
```
`IGNORE_BOTH` (padrão), `IGNORE_ROWS`, `IGNORE_COLUMNS`, `SHOW_BOTH`. [Absoluta: https://developers.google.com/apps-script/reference/charts/chart-hidden-dimension-strategy]

---

## 4. Contradições

**C1. Segmentação de dados "não afeta fórmulas", mas SUBTOTAL reage a ela.**
- Oficial: "Slicers don't apply to formulas in a sheet that use the same data set." https://support.google.com/docs/answer/9245556
- InfoInspired (dois artigos, 2026): na mesma aba dos dados, a segmentação oculta linhas, e SUBTOTAL (códigos 3, 9, 103, 109) as ignora, "como no teste com Criar um filtro". A referência do Apps Script descreve a segmentação como filtro de "intervalos, gráficos e tabelas dinâmicas".
- Resolução: não é contradição de fato. As fórmulas não são filtradas pela segmentação; o que muda é a visibilidade das linhas, e SUBTOTAL lê visibilidade. [Forte] Não resolvido: se as linhas ocultas por uma segmentação **não padrão** (privada) mudam o SUBTOTAL só para quem filtrou ou para todos (lacuna L1).

**C2. Nomes em português de funções de data e de pesquisa.**
- A Central de Ajuda em português (baixada nesta pesquisa) mostra: `SOMASES`, `COUNT.SES` (título, enquanto o estudo anterior registrou `CONT.SES` no corpo), `DATAM (EDATE)`, `NÚMSEMANAISO (ISOWEEKNUM)`, `ANO`, `MÊS`, `DIA`, `DATA`, `SEERRO`, `TEXTO`, `E`, `OU`, `SE`, `CORRESP`, `ÍNDICE`, `ESCOLHER`, `SOMARPRODUTO`, `ÉCÉL.VAZIA`; mas mostra **`EOMONTH`**, **`INDIRECT`**, **`WEEKDAY`**, **`WEEKNUM`**, `SUBTOTAL`, `FILTER`, `QUERY` com título em inglês.
- A tabela oficial em português, segundo o estudo anterior, lista `FIMMÊS` para EOMONTH e `INDIRETO` para INDIRECT.
- Posição: uso `FIMMÊS`, `INDIRETO` e `SOMASES` na versão em português (tabela oficial e artigo de SOMASES), e mantenho `WEEKDAY`/`WEEKNUM` em inglês nas duas versões. [Indeterminado para FIMMÊS e INDIRETO até teste numa célula viva]. Mitigação permanente: a versão em inglês funciona para qualquer usuário que marque "Sempre usar nomes de função em inglês", e é a forma que o Apps Script grava.

**C3. Comportamento de EDATE no fim do mês.**
- Documentação oficial do Google: silenciosa (só fala de truncar meses não inteiros). https://support.google.com/docs/answer/3092974
- The Bricks e o comportamento documentado do Excel e do DAX: 31 de janeiro + 1 mês = último dia de fevereiro.
- Posição: [Forte] para "devolve o último dia do mês quando o dia não existe"; a regra de R7 (EOMONTH quando o fim é último dia do mês) torna o resultado correto em qualquer hipótese.

**C4. Validação com fórmula personalizada pode referenciar outra aba diretamente?**
- InfoInspired (julho de 2026, modificado em setembro de 2026): sim, `=Sheet1!$B$1="Yes"` funciona em validação de dados; a exigência de INDIRECT vale para formatação condicional.
- Muitos tutoriais antigos aplicam a exigência de INDIRECT também à validação.
- Oficial: a exigência de INDIRECT está documentada só para formatação condicional (https://support.google.com/docs/answer/78413).
- Posição: [Fraca] para referência direta em validação; a skill pode usar INDIRECT também na validação por segurança (funciona nos dois casos).

**C5. Dependência por fórmula direta na origem da lista suspensa.**
- Sheets Bootcamp (março de 2026), Comunidade do Google (2024), Xelplus, InfoInspired, Lido, SpreadsheetPoint: não aceita fórmula; precisa de intervalo auxiliar.
- Nenhuma fonte encontrada afirmando o contrário em 2025 ou 2026 (busca por ausência). Referência oficial `ONE_OF_RANGE` exige "intervalo válido em notação A1".
- Posição: [Forte] "não aceita fórmula".

**C6. "Média dos anos anteriores" para métricas de razão.**
- Painéis de mercado costumam mostrar a média das taxas anuais.
- Matemática e a regra de razão de somas (R22) indicam soma do numerador ÷ soma do denominador em todos os anos.
- Posição: o painel da seção 2 faz razão das médias das somas (equivale à razão das somas totais, porque os anos têm o mesmo divisor). [Absoluta, aritmética]

**C7. Gráfico lê matriz espalhada?**
- Pergunta do pedido ("gráfico não lê matriz espalhada?"). InfoInspired e Ben Collins: gráficos leem resultados de QUERY e FILTER normalmente; não há relato oficial de limitação.
- O que existe de fato: o gráfico aponta para um **retângulo fixo**; se a matriz crescer além dele (mais colunas no pivot, mais dias), a parte nova fica de fora, e colunas novas não são detectadas automaticamente. [Forte]
- Posição: gráfico lê matriz espalhada [Forte]; dimensione o intervalo do gráfico para o tamanho máximo.

**C8. Fontes com sinais de texto gerado automaticamente.**
- Simular.ai afirma que "o mesmo SUBTOTAL serve a todas as visualizações de filtro" (sugerindo que SUBTOTAL reage a visualização de filtro). Nenhuma fonte Ouro ou de comunidade com teste confirma. Classificada como não confiável para esse ponto. [Fraca]
- ModelMonkey e FindAnomaly sobre desempenho QUERY versus SUMIFS: sem medição reproduzível. Não usadas.

---

## 5. Lacunas (o que não consegui validar e como fechar)

| Código | Lacuna | Como fechar |
|---|---|---|
| L1 | SUBTOTAL com **visualização de filtro** ou segmentação **não padrão**: o resultado muda só para quem aplicou, para todos, ou não muda? | Teste com duas contas: conta A aplica visualização de filtro; conta B observa a célula com `SUBTOTAL(109;...)`. |
| L2 | Visualização "agrupar por" das Tabelas: afeta SUBTOTAL, gráficos ou fórmulas de alguém? | Mesmo teste de L1 com uma Tabela. |
| L3 | As fórmulas completas das receitas R9, R13, R15 e dos blocos 2.5 a 2.9 não foram executadas numa planilha viva (não criei arquivos no Drive do usuário, por instrução). | Gerar um .xlsx de teste (rota validada no `teste-empirico-conversao-xlsx.md`) com base fictícia de três anos, converter, ler e procurar erros; ou pedir ao usuário que cole numa cópia. |
| L4 | QUERY com `pivot` e coluna calculada `sum(E)/sum(B)` ao mesmo tempo: rótulos e validade. | Teste vivo. A documentação permite aritmética sobre agregados e pivot com várias agregações, mas não mostra a combinação. |
| L5 | Como um gráfico desenha células com `""` produzido por fórmula (lacuna, zero ou erro) e o efeito da opção "Plotar valores nulos". | Teste vivo com gráfico de linha e de colunas. Alternativa segura: devolver `NA()` em vez de `""` nas séries de gráfico (comportamento clássico de lacuna; [Popular]). |
| L6 | Se gráfico, lista suspensa e segmentação aceitam **referência de Tabela** (`Vendas[Data]`) como origem. | Teste vivo. |
| L7 | Separador dentro de fórmula de campo calculado de tabela dinâmica, de critério de filtro (`whenFormulaSatisfied`) e de `userEnteredValue` numa planilha pt-BR: `;` obrigatório, `,` aceito, ou ambos? | Teste vivo com fórmula de dois argumentos. Mitigação: preferir funções de um argumento ou `AND` com `;` (padrão do Apps Script em pt-BR). |
| L8 | Funções dentro de SWITCH/IF com LAMBDA: avaliação preguiçosa (só o ramo escolhido) ou de todos os ramos? Afeta desempenho de R13. | Medição de tempo com base grande. |
| L9 | Comparação de desempenho medida: uma QUERY/MAKEARRAY contra centenas de SUMIFS com 50 000 linhas. | Medição com o modo de cálculo manual e cronômetro, três repetições. |
| L10 | Limite de itens numa lista suspensa e limite de regras de formatação condicional por aba. | Sem número oficial encontrado (já era lacuna no estudo anterior). |
| L11 | Valor exato de `e.value` para caixa de seleção com valores personalizados no `onEdit`. | Teste com `Logger.log(e.value)`. |
| L12 | Método do Apps Script para ligar seleção múltipla e estilo chip em lista suspensa. | Busca por ausência já feita (não existe na classe DataValidationBuilder: só `requireValueInList`, `requireValueInRange`, `requireCheckbox`, `requireDate…`, `requireNumber…`, `requireText…`, `requireFormulaSatisfied`, `setAllowInvalid`, `setHelpText`, `withCriteria`); pela interface de programação o campo `DataValidationRule` só tem `condition`, `inputMessage`, `strict`, `showCustomUi`. Conclusão provisória: **não há como ligar seleção múltipla por código**. [Forte por ausência] |
| L13 | Critério gravado numa segmentação por `setColumnFilterCriteria` vira o filtro "padrão" visto por todos? | Teste com duas contas. |
| L14 | `Slicer.setColumnFilterCriteria(columnPosition, ...)`: posição base 1 ou base 0? | Teste vivo (a documentação diz só "relativa ao intervalo de dados"). |
| L15 | EDATE aceita matriz dentro de ARRAYFORMULA no Google? | Teste vivo. As receitas evitam depender disso (EDATE sempre dentro de MAP). |
| L16 | Sheets canvas (agosto de 2026) em contas em português: previsão de disponibilidade. | Acompanhar workspaceupdates.googleblog.com. |

---

## 6. Fontes

**Ouro (oficiais do Google)**
- Segmentações, filtros e visualizações (tabela de visibilidade e permissões): https://support.google.com/docs/answer/9245556
- SUBTOTAL: https://support.google.com/docs/answer/3093649
- Tabela dinâmica, campo calculado: https://support.google.com/docs/answer/1272900
- Personalizar tabela dinâmica (agrupar por data, filtro por condição com referência de célula, reordenar): https://support.google.com/docs/answer/7572895
- Lista suspensa (chip, seleção múltipla, estilos): https://support.google.com/docs/answer/186103
- Tabelas, visualizações e "agrupar por": https://support.google.com/docs/answer/14239833
- Gráfico de indicador: https://support.google.com/docs/answer/9245873
- Gráficos (intervalo, legenda, títulos): https://support.google.com/docs/answer/63824 ; tipos: https://support.google.com/docs/answer/190718 ; linha do tempo: https://support.google.com/docs/answer/9146783
- Visualização de linha do tempo: https://support.google.com/docs/answer/12935277
- Desempenho: https://support.google.com/docs/answer/12159115
- Formatação condicional: https://support.google.com/docs/answer/78413
- Funções: DATE https://support.google.com/docs/answer/3092969 ; EDATE https://support.google.com/docs/answer/3092974 ; EOMONTH https://support.google.com/docs/answer/3093044 ; WEEKNUM https://support.google.com/docs/answer/3294949 ; ISOWEEKNUM https://support.google.com/docs/answer/7368793 ; WEEKDAY https://support.google.com/docs/answer/3092985 ; FILTER https://support.google.com/docs/answer/3093197 ; QUERY https://support.google.com/docs/answer/3093343 ; SPLIT https://support.google.com/docs/answer/3094136 ; SOMASES em português https://support.google.com/docs/answer/3238496?hl=pt-BR
- Linguagem de consulta (aritmética sobre agregados, divisão por zero, pivot, rótulos, month base zero): https://developers.google.com/chart/interactive/docs/querylanguage
- Apps Script: Filter https://developers.google.com/apps-script/reference/spreadsheet/filter ; FilterCriteriaBuilder https://developers.google.com/apps-script/reference/spreadsheet/filter-criteria-builder ; RelativeDate https://developers.google.com/apps-script/reference/spreadsheet/relative-date ; Slicer https://developers.google.com/apps-script/reference/spreadsheet/slicer ; Sheet https://developers.google.com/apps-script/reference/spreadsheet/sheet ; Range https://developers.google.com/apps-script/reference/spreadsheet/range ; Group https://developers.google.com/apps-script/reference/spreadsheet/group ; GroupControlTogglePosition https://developers.google.com/apps-script/reference/spreadsheet/group-control-toggle-position ; PivotTable https://developers.google.com/apps-script/reference/spreadsheet/pivot-table ; PivotGroup https://developers.google.com/apps-script/reference/spreadsheet/pivot-group ; DateTimeGroupingRuleType https://developers.google.com/apps-script/reference/spreadsheet/date-time-grouping-rule-type ; PivotTableSummarizeFunction https://developers.google.com/apps-script/reference/spreadsheet/pivot-table-summarize-function ; DataValidationBuilder https://developers.google.com/apps-script/reference/spreadsheet/data-validation-builder ; ChartHiddenDimensionStrategy https://developers.google.com/apps-script/reference/charts/chart-hidden-dimension-strategy ; gatilhos https://developers.google.com/apps-script/guides/triggers ; serviço avançado https://developers.google.com/apps-script/advanced/sheets
- Interface de programação do Planilhas: filtros e visualizações https://developers.google.com/workspace/sheets/api/guides/filters e https://developers.google.com/workspace/sheets/api/guides/filters-overview ; tipos de condição e datas relativas https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/other ; segmentação, visualização de filtro https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/sheets ; tabela dinâmica e agrupamentos de data https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/pivot-tables ; gráficos e indicador https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/charts ; regra de validação https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/cells ; formatos https://developers.google.com/workspace/sheets/api/guides/formats
- Blog oficial: incluir dados ocultos e filtrados em gráficos (2015) https://workspaceupdates.googleblog.com/2015/08/include-hidden-and-filtered-data-in.html ; Tabelas (maio de 2024) https://workspaceupdates.googleblog.com/2024/05/tables-in-google-sheets.html ; referências de tabela (novembro de 2024) https://workspaceupdates.googleblog.com/2024/11/table-reference-improvements-in-google-sheets.html ; velocidade de cálculo (junho de 2024) https://workspaceupdates.googleblog.com/2024/06/improving-calculation-speed-in-google-sheets.html ; ações do dia a dia (fevereiro de 2025) https://workspaceupdates.googleblog.com/2025/02/improvements-to-everyday-google-sheets-actions.html ; Gemini com listas, filtros e tabelas dinâmicas (maio de 2025) https://workspaceupdates.googleblog.com/2025/05/use-gemini-google-sheets-advanced-actions.html ; Sheets canvas (agosto de 2026) https://workspaceupdates.googleblog.com/2026/08/use-google-sheets-canvas-to-visualize-data.html ; campos agrupados preservados (agosto de 2026) https://workspaceupdates.googleblog.com/2026/08/preserve-and-reuse-grouped-pivot-table-fields-in-Google-Sheets.html ; editor de campo calculado (setembro de 2026) https://workspaceupdates.googleblog.com/2026/09/create-and-edit-calculated-fields-in-Google-Sheets-pivot-tables-with-an-improved-editor.html ; reordenar tabela dinâmica (setembro de 2026) https://workspaceupdates.googleblog.com/2026/09/manually-reorder-and-custom-sort-pivot.html ; cálculo manual (setembro de 2026) https://workspaceupdates.googleblog.com/2026/09/new-manual-calculation-setting-in-Google-Sheets.html ; 20 milhões de células (setembro de 2026) https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html ; fontes em gráficos https://workspaceupdates.googleblog.com/2026/09/use-custom-web-fonts-in-google-sheets-charts.html ; gráficos de ações (outubro de 2026) https://workspaceupdates.googleblog.com/2026/10/use-stock-charts-in-sheets-to-better-visualize-price-movements.html

**Comunidade (para triangulação)**
- InfoInspired: segmentação https://infoinspired.com/google-docs/spreadsheet/use-slicer-in-google-sheets/ ; SUBTOTAL completo https://infoinspired.com/google-docs/spreadsheet/subtotal-function-in-google-sheets-a-complete-guide/ ; SUMIF sem linhas ocultas https://infoinspired.com/google-docs/spreadsheet/sumif-excluding-hidden-rows-in-google-sheets/ ; relatórios por período com QUERY https://infoinspired.com/google-docs/spreadsheet/query-daily-weekly-monthly-quarterly-yearly-reports-google-sheets/ ; agrupar por mês e ano https://infoinspired.com/google-docs/spreadsheet/group-data-by-month-and-year-in-google-sheets/ ; tabela dinâmica por mês, trimestre, ano https://infoinspired.com/google-docs/spreadsheet/month-quarter-year-wise-grouping-in-pivot-table-in-google-sheets/ ; lista dependente em várias linhas https://infoinspired.com/google-docs/spreadsheet/dynamic-dependent-drop-down-list-in-google-sheets/ ; filtro por seleção múltipla https://infoinspired.com/google-docs/spreadsheet/filter-data-multi-select-drop-downs-google-sheets ; validação personalizada https://infoinspired.com/google-docs/spreadsheet/custom-formula-data-validation-google-sheets/ ; intervalo dinâmico em gráficos https://infoinspired.com/google-docs/spreadsheet/how-to-get-dynamic-range-in-charts-in-google-sheets/ ; SUMIFS em matriz https://infoinspired.com/google-docs/spreadsheet/sumifs-array-formula-expanding/ ; curingas https://infoinspired.com/?p=9603
- Ben Collins: gráficos dinâmicos https://www.benlcollins.com/spreadsheets/dynamic-charts-google-sheets/ ; seleção múltipla https://www.benlcollins.com/?p=21047 ; QUERY https://www.benlcollins.com/spreadsheets/google-sheets-query-sql/
- Sheets Bootcamp (lista dependente, março de 2026) https://www.sheetsbootcamp.com/data-validation/dependent-dropdown/
- Comunidade do Google Documentos (vídeo, listas dependentes com FILTER, maio de 2024) https://support.google.com/docs/community-video/274940258/google-sheets-create-dependent-dropdowns-with-a-formula?hl=en
- Xelplus (listas dependentes múltiplas, abril de 2026) https://www.xelplus.com/google-sheets-multiple-dependent-dropdown-lists/
- Lido (lista dependente com INDIRECT, maio de 2024) https://www.lido.app/tutorials/dependent-drop-down-list-google-sheets
- SpreadsheetPoint (lista dependente, janeiro de 2026) https://spreadsheetpoint.com/?p=7415
- sheets.wiki (curingas só em texto) https://sheets.wiki/concept/Wildcard ; limites de cálculo https://sheets.wiki/concept/Calculation-limits
- Ablebits (SUMIF e curingas) https://www.ablebits.com/office-addins-blog/2018/03/15/sumif-google-sheets/
- Spreadsheet Daddy (título dinâmico, setembro de 2026) https://spreadsheetdaddy.com/google-sheets/dynamic-chart-title-from-cell
- The Bricks (EDATE no fim do mês) https://www.thebricks.com/resources/how-to-use-edate-in-google-sheets-a-step-by-step-guide
