# Funções, localidade Brasil e armadilhas de fórmula

> Fonte: estudo de domínio da skill (6 de outubro de 2026), com certeza graduada em cada item: [Absoluta] fonte oficial; [Forte] três ou mais fontes convergentes; [Fraca] evidência parcial; [Popular] repetido sem validação; [Indeterminado] exige teste numa planilha viva.

## 0. Legenda, glossário e achados que governam o resto

### 0.1 Escala de certeza (rótulo entre colchetes em cada item)

- **[Absoluta]** = Verdade Absoluta: está escrito em fonte oficial do Google (central de ajuda, documentação de desenvolvedor, blog oficial de atualizações).
- **[Forte]** = Verdade Provável Forte: três ou mais fontes independentes convergem, ou fonte oficial indireta somada a duas fontes da comunidade.
- **[Fraca]** = Verdade Provável Fraca: uma ou duas fontes não oficiais, coerentes com o resto, sem contradição.
- **[Popular]** = Verdade Popular sem Validação: repetida em tutoriais, não encontrei confirmação oficial nem teste reprodutível.
- **[Indeterminado]** = fontes se contradizem ou não há evidência; exige teste numa planilha viva.

### 0.2 Glossário de siglas usadas

- API: Interface de Programação de Aplicações (forma de um programa conversar com outro).
- Sheets API: a Interface de Programação de Aplicações oficial do Google Planilhas, versão 4.
- batchUpdate: método da Sheets API que aplica uma lista de pedidos de alteração numa única chamada.
- OAuth: protocolo de autorização em que o usuário concede escopos (permissões) a um aplicativo.
- JSON: Notação de Objetos JavaScript, formato de texto para dados estruturados.
- URL: endereço de uma página ou recurso na internet.
- HTTP: Protocolo de Transferência de Hipertexto; GET e POST são tipos de requisição.
- RE2: biblioteca de expressões regulares do Google usada pelas funções REGEX.
- MCP: Protocolo de Contexto de Modelo (Model Context Protocol), padrão para agentes de inteligência artificial chamarem ferramentas externas.
- UTC: Tempo Universal Coordenado (fuso de referência zero).
- OOXML: Office Open XML, o padrão de arquivo por trás do .xlsx do Excel.
- CSV: valores separados por vírgula (arquivo de texto tabular).
- JSDoc: comentários estruturados em JavaScript (por exemplo `@customfunction`).
- V8: motor JavaScript moderno usado pelo Apps Script (substituiu o motor antigo Rhino).
- pt-BR: português do Brasil. en_US: inglês dos Estados Unidos (código de localidade).

### 0.3 Os dez achados que mais mudam o comportamento de um modelo de linguagem

1. **Existe um "idioma das funções" separado da "localidade"**. A localidade (Arquivo > Configurações > Localidade) controla moeda, data, separador decimal e separador de argumentos. O idioma dos nomes das funções segue o idioma da Conta Google de cada usuário, com a opção por usuário "Sempre usar nomes de funções em inglês". A mesma planilha pode mostrar PROCV para um usuário e VLOOKUP para outro. [Absoluta para a existência da opção e a separação localidade/idioma: https://support.google.com/docs/answer/58515 ; Forte para "é por usuário": blog oficial de 2015 https://workspaceupdates.googleblog.com/2015/12/view-functions-in-google-sheets-in-your_14.html e resposta no Web Applications Stack Exchange 155128]
2. **Apps Script grava fórmulas com nome em inglês, mas o separador segue a localidade**. Numa planilha pt-BR, `range.setFormula('=SE(A1="";"";1)')` dá `#NAME?`; `'=IF(A1="","",1)'` pode dar `#ERROR!` quando há números com vírgula ambígua; `'=IF(A1="";"";1)'` funciona. Ponto e vírgula funciona em qualquer localidade. [Forte: Stack Overflow 80005626 de setembro de 2026 testado em pt-BR, Web Applications 155128, rastreador de problemas do Google 451339909 citado como confirmado]
3. **O separador de colunas dentro de matrizes literais `{ }` vira barra invertida `\` em localidades com vírgula decimal (Brasil)**: `={1\2\3}` é uma linha; `={1;2;3}` é uma coluna. [Absoluta: https://support.google.com/docs/answer/6208276]
4. **Não existe PROCX, TEXTSPLIT, TEXTBEFORE, TEXTAFTER, GROUPBY, PIVOTBY, TRIMRANGE, SORTBY, EXPAND, REGEXTEST, PERCENTOF, PERCENTIF, ISOMITTED, VALUETOTEXT, ARRAYTOTEXT, AGGREGATE, NUMBERVALUE no Google Planilhas** (ausentes da lista oficial de 516 funções em 6 de outubro de 2026). [Absoluta por busca por ausência na lista oficial https://support.google.com/docs/table/25273]
5. **O Apps Script nativo (SpreadsheetApp) não tem classe para as Tabelas de 2024**. Para criar uma Tabela com tipos de coluna por código é preciso o serviço avançado Sheets (Sheets API `addTable`). [Absoluta por ausência: lista de classes do serviço Spreadsheet; Absoluta para `AddTableRequest`: https://developers.google.com/workspace/sheets/api/guides/tables]
6. **Funções novas de 2026**: `SHEET`/`SHEETS` (fevereiro de 2026), modo de **cálculo manual** (21 de setembro de 2026, Arquivo > Configurações > Cálculo), limite de **20 milhões de células** (beta em abril de 2026; a página de limites do Drive já diz 20 milhões). [Absoluta: posts oficiais citados na seção 1.6]
7. **Função `=AI()` (ou `=Gemini()`) existe**, em português aparece como `IA`, depende de plano com Gemini, não pode ser aninhada dentro de outra função e só gera quando o usuário clica em Gerar; desde outubro de 2025 consulta a Pesquisa Google. [Absoluta: https://support.google.com/docs/answer/15877199 e blog de outubro de 2025]
8. **Webhook via `doPost` não lê cabeçalhos HTTP**, então não valida assinaturas de plataformas de pagamento que vêm no cabeçalho; e a resposta é um redirecionamento 302 que o remetente precisa seguir. [Forte: Stack Overflow 47634044 e 41357834, fóruns Zoom e Smartsheet, artigo de um desenvolvedor do Google no dev.to]
9. **Formatação condicional não aceita referência direta a outra aba**; precisa de `INDIRECT`. [Absoluta: https://support.google.com/docs/answer/78413]
10. **Existe um servidor MCP oficial do Google Planilhas** (Programa de Prévia para Desenvolvedores) que deixa agentes como o Claude ler, escrever fórmulas e executar `batchUpdate` direto na planilha. [Absoluta: https://developers.google.com/workspace/sheets/api/guides/configure-mcp-server]

---

## 1. Mapa de conhecimento por tema

### 1.1 Catálogo de funções: o que existe de fato em outubro de 2026

Fonte base: lista oficial em inglês (516 linhas, 17 categorias: Array 29, Data 26, Engenharia 47, Filtro 4, Financeira 50, Google 7, Informação 18, Lógica 13, Pesquisa 17, Matemática 84, Operador 17, Analisador 6, Estatística 136, Texto 41, Web 8, Banco de dados 12, IA 1). https://support.google.com/docs/table/25273 [Absoluta]

**Presentes (confirmadas na lista ou em artigo oficial próprio)**

- Matriz e lambda: `LET`, `LAMBDA`, `MAP`, `REDUCE`, `SCAN`, `BYROW`, `BYCOL`, `MAKEARRAY`, `TOCOL`, `TOROW`, `WRAPROWS`, `WRAPCOLS`, `CHOOSECOLS`, `CHOOSEROWS`, `HSTACK`, `VSTACK`, `FLATTEN`, `ARRAY_CONSTRAIN`, `SEQUENCE`, `RANDARRAY`, `TRANSPOSE`, `MMULT`, `SUMPRODUCT`, `FREQUENCY`. [Absoluta]
- Pesquisa: `XLOOKUP`, `VLOOKUP`, `HLOOKUP`, `LOOKUP`, `INDEX`, `MATCH`, `INDIRECT`, `OFFSET`, `CHOOSE`, `ADDRESS`, `FORMULATEXT`, `GETPIVOTDATA`, `SHEET`. [Absoluta]
- `XMATCH` **existe** (artigo oficial https://support.google.com/docs/answer/12406049), mas **não aparece na tabela da lista oficial**. [Absoluta para a existência; a omissão é uma falha da lista]
- `COUNTUNIQUEIFS` **existe** (https://support.google.com/docs/answer/9584429), também ausente da tabela. [Absoluta]
- Filtro: `FILTER`, `SORT`, `SORTN`, `UNIQUE`. [Absoluta]
- Google: `ARRAYFORMULA`, `QUERY`, `SPARKLINE`, `IMAGE`, `GOOGLEFINANCE`, `GOOGLETRANSLATE`, `DETECTLANGUAGE`. [Absoluta]
- Web: `IMPORTRANGE`, `IMPORTXML`, `IMPORTHTML`, `IMPORTDATA`, `IMPORTFEED`, `HYPERLINK`, `ENCODEURL`, `ISURL`. [Absoluta]
- Informação: `ISEMAIL`, `ISDATE`, `ISFORMULA`, `SHEETS`, `CELL`, `TYPE`, `ERROR.TYPE`. [Absoluta]
- Operador (funções que equivalem a operadores): `ADD`, `MINUS`, `MULTIPLY`, `DIVIDE`, `CONCAT` (apenas 2 argumentos), `EQ`, `GT`, `GTE`, `LT`, `LTE`, `NE`, `POW`, `UMINUS`, `UPLUS`, `UNARY_PERCENT`, `ISBETWEEN`. [Absoluta]
- Analisador: `TO_DATE`, `TO_DOLLARS`, `TO_PERCENT`, `TO_PURE_NUMBER`, `TO_TEXT`, `CONVERT`. [Absoluta]
- Data: `EPOCHTODATE` (converte carimbo Unix para data e hora em UTC; unidade 1 segundos, 2 milissegundos, 3 microssegundos; não aceita negativo). [Absoluta: https://support.google.com/docs/answer/13193461]
- Estatística nova: `MARGINOFERROR(intervalo; confiança)`, `AVERAGE.WEIGHTED`, `MINIFS`, `MAXIFS`. [Absoluta]
- IA: `AI` (exibida como `IA` em português; aceita `=AI()` ou `=Gemini()`). [Absoluta]

**Ausentes (busca por ausência na lista oficial em inglês e português, e no texto bruto das duas páginas)**

`TEXTSPLIT`, `TEXTBEFORE`, `TEXTAFTER`, `GROUPBY`, `PIVOTBY`, `TRIMRANGE` (e o operador de ponto do Excel `A:.A`), `PERCENTIF`, `PERCENTOF`, `SORTBY`, `EXPAND`, `REGEXTEST`, `ISOMITTED`, `VALUETOTEXT`, `ARRAYTOTEXT`, `AGGREGATE`, `NUMBERVALUE`, `STOCKHISTORY`, `FILTERXML`, `PROCX` (nome português do XLOOKUP no Excel). [Absoluta por ausência na fonte oficial]

**Situação disputada**: `TAKE` e `DROP`. Não estão na lista oficial. SpreadsheetWeb (teste de 1 de julho de 2026) afirma que "TAKE e DROP funcionam quando digitados". InfoInspired (artigo atualizado em 22 de setembro de 2026) afirma que "DROP não está disponível no Google Planilhas". [Indeterminado] Regra para a skill: não usar; substituir por `CHOOSEROWS(matriz; SEQUENCE(n))` para pegar as n primeiras linhas e `CHOOSEROWS(matriz; SEQUENCE(LINS(matriz)-n; 1; n+1))` para descartar as n primeiras, ou `ARRAY_CONSTRAIN`.

### 1.2 Comportamento exato das funções modernas

**LET** — `LET(nome1; valor1; [nome2; valor2; …]; expressão)`. Nomes não diferenciam maiúsculas; cada expressão de valor é avaliada uma vez só, mesmo que usada várias vezes; um nome pode usar nomes declarados antes. [Absoluta: https://support.google.com/docs/answer/13190535]

**LAMBDA** — `LAMBDA(nome; …; expressão)`; para executar sozinha precisa dos parênteses de chamada logo depois: `=LAMBDA(x; x*0,3)(C5)`. Sem a chamada, devolve erro. [Absoluta: https://support.google.com/docs/answer/12508718]

**MAP** — `MAP(matriz1; [matriz2; …]; LAMBDA)`. A LAMBDA precisa ter exatamente um nome por matriz, senão `#N/A`. Cada valor mapeado precisa virar **um único valor**: devolver matriz por elemento não é suportado. Uma função nomeada pode ser passada no lugar da LAMBDA, **sem parênteses**. [Absoluta: https://support.google.com/docs/answer/12568985]

**REDUCE** — `REDUCE(valor_inicial; matriz; LAMBDA(acumulador; atual; …))`; exatamente 2 nomes, senão `#N/A`; percorre linha por linha. [Absoluta: https://support.google.com/docs/answer/12568597] **SCAN** devolve todos os passos intermediários; **BYROW**/**BYCOL** aplicam a LAMBDA a cada linha ou coluna e esperam um valor por linha; **MAKEARRAY(linhas; colunas; LAMBDA(l; c; …))**. [Absoluta para a existência e sintaxe: lista oficial]

**Limite de cálculo das lambdas** — cada célula de fórmula tem limite de cerca de 2 000 000 chamadas de função e 10 000 chamadas recursivas; ao estourar, `#ERROR!`. MAP sobre 400 000 linhas com corpo de 5 nós já estoura. [Fraca: https://sheets.wiki/concept/Calculation-limits, medido empiricamente pela comunidade]

**Funções nomeadas** — Dados > Funções nomeadas. Nome sem espaços, sem caracteres especiais (exceto sublinhado), não pode coincidir com função nativa, não pode ser VERDADEIRO/FALSO nem parecer referência (A1, R1C1), não começa com número, menos de 255 caracteres. Aceitam recursão (a função pode chamar a si mesma), aceitam LAMBDA, e podem ser importadas de outra planilha (Dados > Funções nomeadas > Importar função); ao importar com mesmo nome, a importada sobrescreve. [Absoluta: https://support.google.com/docs/answer/12504534]

**XLOOKUP** — `XLOOKUP(chave; intervalo_pesquisa; intervalo_resultado; [valor_ausente]; [modo_correspondência]; [modo_pesquisa])`. Intervalo de pesquisa deve ser uma única linha ou coluna. Modo de correspondência: 0 exato (padrão), 1 exato ou próximo maior, -1 exato ou próximo menor, 2 curinga (`*` e `?`). Modo de pesquisa: 1 do início (padrão), -1 do fim (pega a última ocorrência), 2 e -2 busca binária em dados ordenados. Se o intervalo de resultado tiver várias colunas, devolve a linha inteira. [Absoluta: https://support.google.com/docs/answer/12405947] Na versão para BigQuery (planilhas conectadas) não há `modo_pesquisa`. [Absoluta]

**XMATCH** — `XMATCH(chave; intervalo; [modo_correspondência]; [modo_pesquisa])`, mesmos códigos do XLOOKUP. [Absoluta: https://support.google.com/docs/answer/12406049]

**VLOOKUP/PROCV** — quarto argumento `classificado` é opcional e o padrão é VERDADEIRO (correspondência aproximada em dados ordenados). Omiti-lo é a causa clássica de resultado errado silencioso. [Forte: sintaxe oficial com `[is_sorted]` opcional; comportamento repetido em toda a comunidade]

**FILTER** — `FILTER(intervalo; condição1; [condição2; …])`. Condições múltiplas são "E". Para "OU" some as condições: `FILTER(A2:C; (B2:B="X")+(B2:B="Y"))`. Condições precisam ter exatamente o mesmo comprimento do intervalo; não pode misturar condição de linha com condição de coluna. **Sem resultado devolve `#N/A`** e **não existe terceiro argumento "se vazio"** como no Excel; envolver em `SEERRO`/`SENÃODISP`. [Absoluta: https://support.google.com/docs/answer/3093197]

**SORT** — `SORT(intervalo; coluna; crescente; [coluna2; crescente2; …])`; `crescente` é VERDADEIRO/FALSO (o Excel usa 1/-1 e ordem de argumentos diferente). A coluna pode ser número relativo ou um intervalo externo do mesmo tamanho. [Absoluta: https://support.google.com/docs/answer/3093150]

**SORTN** — `SORTN(intervalo; [n]; [modo_empates]; [coluna; crescente]; …)`; modo de empates 0 = só n linhas, 1 = n linhas mais empates com a última, 2 = n linhas removendo duplicatas, 3 = n valores únicos com todas as repetições. Útil para "top N" e para tirar duplicatas mantendo a primeira ocorrência. [Forte: lista oficial com a sintaxe; detalhes dos modos repetidos por InfoInspired, sheets.wiki e Ben Collins]

**UNIQUE** — `UNIQUE(intervalo; [por_coluna]; [exatamente_uma_vez])`; ordem da primeira aparição; espaços invisíveis e formatos diferentes geram "duplicatas" aparentes. **Diferencia maiúsculas de minúsculas** (o Excel não). [Absoluta para a sintaxe: https://support.google.com/docs/answer/10522653 ; Fraca para a diferença de maiúsculas: teste da SpreadsheetWeb de julho de 2026]

**QUERY** — `QUERY(dados; consulta; [cabeçalhos])`, linguagem de consulta da API de Visualização do Google.
- Cada coluna só pode ter um tipo (booleano, número incluindo data e hora, ou texto). **Em coluna com tipos misturados, o tipo majoritário vence e os minoritários viram nulo** (somem do resultado sem erro). [Absoluta: https://support.google.com/docs/answer/3093343]
- `cabeçalhos` omitido ou -1 = adivinhado; defina explicitamente (1) para evitar que a primeira linha de dados seja tratada como cabeçalho ou que cabeçalhos múltiplos se fundam. [Absoluta]
- Referência a colunas: letras (`A`, `B`) quando `dados` é um intervalo direto; `Col1`, `Col2` quando `dados` é uma matriz construída (`{…}`, `IMPORTRANGE`, `VSTACK`, `FILTER`). [Absoluta para as duas notações; Forte para a regra de quando usar cada uma]
- Cláusulas na ordem: `select`, `where`, `group by`, `pivot`, `order by`, `limit`, `offset`, `label`, `format`. Palavras-chave sempre em inglês, independentemente do idioma da planilha. [Absoluta: https://developers.google.com/chart/interactive/docs/querylanguage]
- Datas literais: `where A >= date '2026-02-01'` sempre em `aaaa-mm-dd`; a partir de célula: `"where A >= date '"&TEXT(E2;"yyyy-mm-dd")&"'"`. `datetime 'aaaa-mm-dd hh:mm:ss'` para data e hora. [Absoluta para o formato literal; Forte para o padrão com TEXT]
- `month()` dentro da QUERY é **base zero** (janeiro = 0); `dayOfWeek()` é base um (domingo = 1); `now()` em UTC. [Absoluta]
- Comparação de texto diferencia maiúsculas (`contains`, `starts with`, `ends with`, `matches` com expressão regular, `like` com `%` e `_`); use `lower()`. [Absoluta]
- O separador de argumentos da localidade só vale **fora** da string da consulta; dentro dela números usam ponto decimal. [Forte: InfoInspired, Better Sheets, documentação da linguagem]
- `label sum(C) 'Total'` renomeia; `label sum(C) ''` remove o cabeçalho gerado. [Forte]

**ARRAYFORMULA e espalhamento** — Muitas fórmulas de matriz se expandem sozinhas, dispensando ARRAYFORMULA; Ctrl+Shift+Enter insere `ARRAYFORMULA(`. [Absoluta: https://support.google.com/docs/answer/3093275] Funções que já devolvem matriz e não precisam de ARRAYFORMULA: `FILTER`, `SORT`, `SORTN`, `UNIQUE`, `QUERY`, `SEQUENCE`, `IMPORTRANGE`, `VSTACK`, `HSTACK`, `MAP`, `BYROW`, `SPLIT`. [Forte: documentação de cada função e InfoInspired atualizado em setembro de 2026] **Ainda é necessária** para operação elemento a elemento sobre intervalos dentro de funções escalares: `=ARRAYFORMULA(SE(A2:A="";"";B2:B*C2:C))`. Uma referência nua `=B2:B15` numa célula não se espalha no Google (o exportador para Excel acrescenta `@` justamente para reproduzir esse valor único). [Forte: SpreadsheetWeb, documentação oficial, InfoInspired] Se o espalhamento encontrar células ocupadas, o resultado é `#REF!` com a mensagem de que a matriz não foi expandida porque sobrescreveria dados. [Forte]

**IMPORTRANGE** — `IMPORTRANGE(url_ou_id; "Aba!A1:C10")`; aceita referência de tabela (`"Vendas[Valor]"`) e intervalo nomeado. [Absoluta: https://support.google.com/docs/answer/3093340]
- Permissão: na primeira conexão aparece `#REF!` com "Permitir acesso"; depois de concedido, **qualquer editor da planilha de destino** pode importar **qualquer parte** da origem, até quem concedeu ser removido da origem; esse acesso conta no limite de 600 usuários de compartilhamento da origem. [Absoluta]
- Se a origem tiver "Desativar download, impressão e cópia", novas fórmulas IMPORTRANGE não funcionam (as antigas continuam). [Absoluta]
- Limite de 10 MB recebidos por requisição; espera a origem terminar de calcular; cadeias A→B→C propagam atrasos; ciclos A↔B nunca resolvem. Agregue na origem e importe o resumo. [Absoluta]
- Funções de importação **não podem referenciar, direta ou indiretamente, AGORA, ALEATÓRIO ou ALEATÓRIOENTRE** (`#ERROR!`); HOJE é a exceção permitida. [Absoluta]
- Frequência de atualização: ver contradição C4 (30 minutos versus de hora em hora).

**IMPORTXML, IMPORTHTML, IMPORTDATA, IMPORTFEED** — recalculam de hora em hora; não executam JavaScript da página (só HTML servido); limites de uso são cobrados do **criador do documento** e a mensagem "Carregando… muitas requisições" indica estrangulamento. [Absoluta para recálculo e cobrança: https://support.google.com/docs/answer/58515 e https://support.google.com/docs/answer/3093340 ; Forte para "não executa JavaScript"]

**GOOGLEFINANCE** — preço em tempo real com atraso de até 20 minutos; use sempre o prefixo da bolsa (`"BVMF:PETR4"`, `"NASDAQ:GOOG"`); dados históricos sempre voltam como matriz com cabeçalho, mesmo para um dia; moedas não têm abertura, máxima, mínima e volume. [Absoluta: https://support.google.com/docs/answer/3093281] Câmbio com `"CURRENCY:USDBRL"`. [Forte]

**SPARKLINE** — `SPARKLINE(dados; {"charttype"\"column"; "color"\"#1A73E8"})` em pt-BR (no inglês: `{"charttype","column";"color","#1A73E8"}`). Tipos: `line` (padrão), `bar` (barra empilhada, opções `max`, `color1`, `color2`), `column`, `winloss`. Opções de linha: `xmin`, `xmax`, `ymin`, `ymax`, `color`, `linewidth`, `empty` ("zero"/"ignore"), `nan` ("convert"/"ignore"), `rtl`. Coluna e ganho/perda: `color`, `lowcolor`, `highcolor`, `firstcolor`, `lastcolor`, `negcolor`, `axis`, `axiscolor`, `ymin`, `ymax`. Cores por nome ou hexadecimal; a cor da linha também muda pela cor da fonte da célula. As opções também podem vir de um intervalo de duas colunas. [Absoluta: https://support.google.com/docs/answer/3093289]

**IMAGE** — `IMAGE(url; [modo]; [altura]; [largura])`; modo 1 cabe mantendo proporção (padrão), 2 estica, 3 tamanho original, 4 personalizado. **Não aceita URL de drive.google.com nem SVG**; não pode depender de função volátil na base da URL. Nenhum modo redimensiona a célula. [Absoluta: https://support.google.com/docs/answer/3093333]

**REGEXMATCH / REGEXEXTRACT / REGEXREPLACE** — sintaxe RE2, sem classes de caracteres Unicode; RE2 não tem lookahead, lookbehind nem retrorreferências (`\1` na busca). Só aceitam **texto**: número na entrada dá erro; converter com `TEXTO()` ou `&""`; a saída é texto (usar `VALOR()` para número). REGEXEXTRACT devolve a primeira correspondência; com grupos de captura devolve várias colunas. [Absoluta: https://support.google.com/docs/answer/3098244 ; Forte para ausência de lookahead: documentação do RE2]

**SPLIT** — `SPLIT(texto; delimitador; [dividir_por_cada]; [remover_texto_vazio])`. **Por padrão cada caractere do delimitador separa individualmente** ("the" separa em t, h e e); para separar pela sequência inteira use FALSO no terceiro argumento. O quarto argumento padrão VERDADEIRO junta delimitadores consecutivos. [Absoluta: https://support.google.com/docs/answer/3094136]

**TEXTJOIN** — `TEXTJOIN(delimitador; ignorar_vazio; texto1; …)` existe. `JOIN(delimitador; matriz)` é a versão do Google. `CONCAT` só aceita dois valores (equivale a `&`). [Absoluta]

**ISEMAIL / ISURL** — validação melhorada em agosto de 2025, afetando fórmulas existentes. [Absoluta: https://workspaceupdates.googleblog.com/2025/08/improving-isemail-isurl-google-sheets.html]

**SHEET / SHEETS** — lançadas em 23 de fevereiro de 2026; `=SHEET()` dá o número da aba atual, `=SHEET("Nome")` o de outra; `=SHEETS()` o total de abas; recalculam quando abas são criadas, removidas, movidas ou renomeadas. [Absoluta: https://workspaceupdates.googleblog.com/2026/02/two-new-functions-in-google-sheets.html] Sobre argumento em SHEETS, ver contradição C5.

**AI / IA (Gemini)** — `=AI("prompt"; [intervalo])` ou `=Gemini(...)`. Gera texto, resume, categoriza, analisa sentimento, e (desde 15 de outubro de 2025) consulta a Pesquisa Google. Português suportado desde 23 de setembro de 2025. Limites: só texto; não enxerga a planilha inteira (passe o intervalo); não dá para desfazer (só regenerar); **não pode ser aninhada** (`=SE(AI(...);…)` não é suportado); gera no máximo 350 células selecionadas por vez; limites diários de geração; se você criar função personalizada chamada AI ou Gemini, ela é remapeada para a nativa. Se o prompt concatenar células (`"…"&B2`), mudanças nelas **não** pedem atualização automática. A geração acontece ao clicar "Gerar e inserir", e a edição fica atribuída ao usuário no histórico. Coluna de IA pode ser adicionada a uma Tabela. Planos: Business Standard e Plus, Enterprise Standard e Plus, Google AI Pro e Ultra, entre outros. [Absoluta: https://support.google.com/docs/answer/15877199 , https://workspaceupdates.googleblog.com/2025/10/enhanced-ai-function-sheets-google-search.html , https://workspaceupdates.googleblog.com/2025/09/ai-function-google-sheets-new-languages.html]

**Funções personalizadas por Apps Script** — ver seção 1.7.

### 1.3 Localidade Brasil: separadores, nomes, datas, moeda, formatos

- **Onde se configura**: Arquivo > Configurações > Geral > Localidade e Fuso horário; vale para a planilha inteira e para todos que a abrem. Mudar a localidade **não** muda o idioma da interface. [Absoluta: https://support.google.com/docs/answer/58515]
- **Idioma das funções**: Arquivo > Configurações > Idioma de exibição > desmarcar "Sempre usar nomes de função em inglês" (só aparece se a Conta Google estiver em idioma não inglês). Idiomas suportados: 22, incluindo Português (Brasil) e Português (Portugal). Algumas funções continuam em inglês mesmo assim (QUERY, FILTER, SORT, ARRAYFORMULA, IMPORTRANGE, XLOOKUP, LET…). [Absoluta: https://support.google.com/docs/answer/58515 e blog de 2015]
- **Separador de argumentos**: em localidades com vírgula decimal (Brasil, Portugal, Alemanha, França, Espanha) o separador de argumentos é ponto e vírgula `;`. [Forte: exemplos oficiais em português usam `;` (SOMA, SE, SOMASES, HSTACK, VSTACK), InfoInspired, Better Sheets, Web Applications 99938] Em algumas localidades a interface aceita os dois e converte (o teste com localidade México aceitou `,` e `;`); na Alemanha não converteu. [Fraca: Web Applications 99938, teste de 2016] Regra da skill: **para o Brasil, sempre `;`**.
- **Matrizes literais**: em vírgula decimal, `\` separa colunas e `;` separa linhas: `={"Mês"\"Receita"; "Jan"\1500}`. [Absoluta: https://support.google.com/docs/answer/6208276] HSTACK/VSTACK evitam a barra invertida.
- **Números literais**: em pt-BR digite `0,3` dentro das fórmulas; `0.3` vira erro de análise ou texto. [Forte]
- **Padrões de formato numérico e de data** (Formatar > Número > Formato personalizado, `setNumberFormat`, Sheets API): o padrão é sempre escrito na notação en_US, com ponto como decimal e vírgula como milhar; a localidade decide como é **exibido**. Ex.: `"R$ #,##0.00"` exibe `R$ 1.234,56` em pt-BR. Tokens de data em inglês: `d dd ddd dddd m mm mmm mmmm yy yyyy h hh mm ss am/pm`; `ddd` e `mmmm` saem em português na localidade Brasil (exemplo oficial: `mmmm d [dddd]` → "5 de abril [terça-feira]"). [Absoluta: https://developers.google.com/workspace/sheets/api/guides/formats?hl=pt-br]
- **Função TEXTO**: tokens documentados em inglês (`yyyy`, `dd`, `mmmm`, `HH`), não suporta `?`, `*` nem frações. [Absoluta: https://support.google.com/docs/answer/3094139] Se `"dd/mm/aaaa"` funciona numa planilha pt-BR: [Indeterminado]. Regra: use `yyyy`. Se o formato numérico dentro de `TEXTO()` segue a notação en_US (`"#,##0.00"`) ou a local (`"#.##0,00"`): [Indeterminado], exige célula de teste.
- **Datas**: número de série a partir de 30 de dezembro de 1899; fração = hora; 1900 tratado corretamente como não bissexto (diferente do Excel). Fuso da planilha afeta AGORA/HOJE e o que o Apps Script lê como objeto `Date`. [Absoluta: guia de formatos da Sheets API; guia de funções personalizadas]
- **Dica para a skill** (padrão de entrega): ao entregar fórmula para colar na interface de um usuário brasileiro, entregar nomes em português **e** a versão em inglês, ambas com `;`, e avisar que a versão exibida depende do idioma da conta dele. Ao entregar para Apps Script: nomes em inglês com `;`.


## 2. Tabela de equivalência de nomes de funções: inglês para português do Brasil

Como foi construída: as duas listas oficiais (https://support.google.com/docs/table/25273?hl=en e ?hl=pt-BR) foram baixadas em 6 de outubro de 2026 e unidas pelo identificador do artigo de ajuda de cada função (o mesmo número nas duas línguas). Casos ambíguos foram resolvidos lendo o artigo de ajuda em português da função. [Absoluta para cada linha, salvo observação]

Regras de uso:
- A coluna "Português do Brasil" é o que o usuário **vê e digita** quando a conta dele está em português e a opção "Sempre usar nomes de função em inglês" está desmarcada.
- A coluna "Inglês" é o nome canônico. É o que se usa em `setFormula`, `setFormulas`, Sheets API e servidor MCP, sempre com o separador `;` numa planilha de localidade Brasil (ver achado 0.3 item 2).
- Quando as duas colunas são iguais, a função **não tem tradução** e se digita igual nas duas línguas (ex.: QUERY, FILTER, XLOOKUP, LET, IFS, SWITCH, SUMIFS na lista).
- Na lista oficial em português, alguns nomes estão em inglês e alguns exemplos usam vírgula: a lista em português é inconsistente (ver contradição C3). Quando a lista e o artigo da função divergem, a observação diz.
- Argumentos opcionais aparecem entre colchetes.

| # | Inglês (nome canônico, usado em Apps Script e API) | Português do Brasil (exibido com idioma pt-BR) | Sintaxe em pt-BR (lista oficial) | Observação |
|---|---|---|---|---|
| 1 | SUM | SOMA | `SOMA(valor1; valor2)` |  |
| 2 | SUMIF | SOMASE | `SOMASE(intervalo; criterio; intervalo_da_soma)` |  |
| 3 | SUMIFS | SUMIFS | `SUMIFS(intervalo_da_soma, intervalo de critérios1, critério1, [intervalo_de_critérios2, critério2, ...])` | Lista oficial em português mostra SUMIFS; artigo de ajuda em português mostra SOMASES. Ver contradição C3. |
| 4 | COUNT | CONT.NÚM | `CONT.NÚM(valor1; [valor2; ...])` |  |
| 5 | COUNTA | CONT.VALORES | `CONT.VALORES(valor1, [valor2, ...])` |  |
| 6 | COUNTIF | CONT.SE | `CONT.SE(intervalo; criterio)` |  |
| 7 | COUNTIFS | COUNTIFS | `COUNTIFS(intervalo_de_critérios1, critério1, [intervalo_de_critérios2, critério2, ...])` | Lista mostra COUNTIFS; artigo de ajuda mostra CONT.SES (título da página: COUNT.SES). |
| 8 | COUNTBLANK | CONTAR.VAZIO | `CONTAR.VAZIO(intervalo)` |  |
| 9 | COUNTUNIQUE | COUNTUNIQUE | `COUNTUNIQUE(valor1; valor2)` |  |
| 10 | AVERAGE | MÉDIA | `MÉDIA(valor1; valor2)` |  |
| 11 | AVERAGEIF | MÉDIASE | `MÉDIASE(intervalo_de_criterios; criterio; [intervalo_da_media])` |  |
| 12 | AVERAGEIFS | AVERAGEIFS | `AVERAGEIFS(intervalo_médio, intervalo_de_critérios1, critério1, [intervalo_de_critérios2, critério2, ...])` | Lista mostra AVERAGEIFS; artigo de ajuda mostra MÉDIASES. |
| 13 | MAX | MÁXIMO | `MÁXIMO(valor1; valor2)` |  |
| 14 | MIN | MÍNIMO | `MÍNIMO(valor1; valor2)` |  |
| 15 | MAXIFS | MAXIFS | `MAXIFS(intervalo, intervalo_critérios1, critério1, [intervalo_critérios2, critério2], …)` |  |
| 16 | MINIFS | MINIFS | `MINIFS(intervalo, intervalo_critérios1, critério1, [intervalo_critérios2, critério2], …)` |  |
| 17 | ROUND | ARRED | `ARRED(valor; casas)` |  |
| 18 | ROUNDUP | ARREDONDAR.PARA.CIMA | `ARREDONDAR.PARA.CIMA(valor; locais)` |  |
| 19 | ROUNDDOWN | ARREDONDAR.PARA.BAIXO | `ARREDONDAR.PARA.BAIXO(valor; casas)` |  |
| 20 | TRUNC | TRUNCAR | `TRUNCAR(valor; casas)` |  |
| 21 | INT | INT | `INT(valor)` |  |
| 22 | MOD | MOD | `MOD(dividendo; divisor)` |  |
| 23 | ABS | ABS | `ABS(valor)` |  |
| 24 | SUMPRODUCT | SOMARPRODUTO | `SOMARPRODUTO(matriz1; matriz2)` |  |
| 25 | SUBTOTAL | SUBTOTAL | `SUBTOTAL(codigo_da_funcao; intervalo1; intervalo2)` |  |
| 26 | SEQUENCE | SEQUENCE | `SEQUENCE(linhas; colunas; início; passo)` |  |
| 27 | RAND | ALEATÓRIO | `ALEATÓRIO()` | Volátil. |
| 28 | RANDBETWEEN | ALEATÓRIOENTRE | `ALEATÓRIOENTRE(baixo; alto)` |  |
| 29 | RANK | ORDEM | `ORDEM(valor; dados; crescente)` |  |
| 30 | LARGE | MAIOR | `MAIOR(dados; n)` |  |
| 31 | SMALL | MENOR | `MENOR(dados; n)` |  |
| 32 | MEDIAN | MED | `MED(valor1; valor2)` |  |
| 33 | IF | SE | `SE(expressao_logica; valor_se_verdadeiro; valor_se_falso)` |  |
| 34 | IFS | IFS | `IFS(condição1, valor1, [condição2, valor2], …)` | Permanece IFS. |
| 35 | IFERROR | SEERRO | `SEERRO(valor; [valor_se_erro])` |  |
| 36 | IFNA | SENÃODISP | `SENÃODISP(valor; valor_não_disponível)` |  |
| 37 | AND | E | `E(expressao_logica1; expressao_logica2)` |  |
| 38 | OR | OU | `OU(expressao_logica1; expressao_logica2)` |  |
| 39 | NOT | NÃO | `NÃO(expressao_logica)` |  |
| 40 | SWITCH | SWITCH | `SWITCH(expressão, caso1, valor1, [padrão ou caso2, valor2], …)` | Permanece SWITCH. |
| 41 | TRUE | VERDADEIRO | `VERDADEIRO()` |  |
| 42 | FALSE | FALSO | `FALSO()` |  |
| 43 | LET | LET | `LET(nome1, valor_da_expressão1, [nome2, …], [valor_da_expressão2, …], expressão_da_fórmula )` |  |
| 44 | LAMBDA | LAMBDA | `LAMBDA(name, formula_expression)` |  |
| 45 | MAP | MAPEAR | `MAP(array1, [array2, ...], LAMBDA)` | Lista mostra MAPEAR como nome; sintaxe documentada com MAP. Não verificado em célula viva. |
| 46 | REDUCE | REDUCE | `REDUCE(initial_value, array_or_range, LAMBDA)` |  |
| 47 | SCAN | SCAN | `SCAN(initial_value, array_or_range, LAMBDA)` |  |
| 48 | BYROW | BYROW | `BYROW(array_or_range, LAMBDA)` |  |
| 49 | BYCOL | BYCOL | `BYCOL(array_or_range, LAMBDA)` |  |
| 50 | MAKEARRAY | MAKEARRAY | `MAKEARRAY(rows, columns, LAMBDA)` |  |
| 51 | VLOOKUP | PROCV | `PROCV(chave_de_pesquisa; intervalo; indice; classificado)` |  |
| 52 | HLOOKUP | PROCH | `PROCH(chave_de_pesquisa; intervalo; indice; classificado)` |  |
| 53 | XLOOKUP | XLOOKUP | `XLOOKUP(search_key, lookup_range, result_range, missing_value, [match_mode], [search_mode])` | Não existe PROCX no Google Planilhas (PROCX é nome do Excel em português). |
| 54 | LOOKUP | PROC | `PROC(chave_de_pesquisa; intervalo_de_pesquisa; [intervalo_de_resultados])` |  |
| 55 | INDEX | ÍNDICE | `ÍNDICE(referencia; linha; coluna)` |  |
| 56 | MATCH | CORRESP | `CORRESP(chave_de_pesquisa; intervalo; tipo_de_pesquisa)` |  |
| 57 | INDIRECT | INDIRETO | `INDIRETO(referencia_a_celula_como_string)` | Volátil. |
| 58 | OFFSET | DESLOC | `DESLOC(referencia_da_celula; linhas_a_deslocar; colunas_a_deslocar; altura; largura)` | Volátil. |
| 59 | CHOOSE | ESCOLHER | `ESCOLHER(indice; opcao1; opcao2)` |  |
| 60 | ROW | LIN | `LIN(referencia_da_celula)` |  |
| 61 | ROWS | LINS | `LINS(intervalo)` |  |
| 62 | COLUMN | COL | `COL(referencia_da_celula)` |  |
| 63 | COLUMNS | COLS | `COLS(intervalo)` |  |
| 64 | ADDRESS | ENDEREÇO | `ENDEREÇO(linha; coluna; modo_absoluto_relativo; usar_notacao_a1)` |  |
| 65 | FILTER | FILTER | `FILTER(intervalo; condicao1; condicao2)` | Nunca traduz. |
| 66 | SORT | SORT | `SORT(intervalo; coluna_a_classificar; crescente; coluna_a_classificar2; crescente2)` | Nunca traduz. |
| 67 | SORTN | SORTN | `SORTN(intervalo; [n]; [modo_de_exibicao_de_empates]; [classificar_coluna1; e_crescente1]; ...)` |  |
| 68 | UNIQUE | UNIQUE | `UNIQUE(intervalo; [por_coluna]; [exatamente_uma_vez])` | Diferencia maiúsculas de minúsculas (o Excel não). |
| 69 | QUERY | QUERY | `QUERY(dados; consulta; cabecalhos)` | Nunca traduz. |
| 70 | ARRAYFORMULA | ARRAYFORMULA | `ARRAYFORMULA(formula_de_matriz)` | Nunca traduz. |
| 71 | TRANSPOSE | TRANSPOR | `TRANSPOR(matriz_ou_intervalo)` |  |
| 72 | FLATTEN | FLATTEN | `FLATTEN(intervalo1,[intervalo2,…])` |  |
| 73 | TOCOL | TOCOL | `TOCOL(matriz_ou_intervalo, [ignorar], [verificar_por_coluna])` |  |
| 74 | TOROW | TOROW | `TOROW(matriz_ou_intervalo, [ignorar], [verificar_por_coluna])` |  |
| 75 | HSTACK | HSTACK | `HSTACK(intervalo1; [intervalo2, …])` |  |
| 76 | VSTACK | VSTACK | `VSTACK(intervalo1; [intervalo2, …])` |  |
| 77 | CHOOSECOLS | CHOOSECOLS | `CHOOSECOLS(matriz, col_num1, [col_num2])` |  |
| 78 | CHOOSEROWS | CHOOSEROWS | `CHOOSEROWS(array, row_num1, [row_num2])` |  |
| 79 | WRAPROWS | WRAPROWS | `WRAPROWS(intervalo, contagem_de_agrupamentos, [preenchimento_com])` |  |
| 80 | IMPORTRANGE | IMPORTRANGE | `IMPORTRANGE(spreadsheet_url, range_string)` |  |
| 81 | IMPORTXML | IMPORTXML | `IMPORTXML(url, xpath_query)` |  |
| 82 | IMPORTHTML | IMPORTHTML | `IMPORTHTML(url, query, index)` |  |
| 83 | IMPORTDATA | IMPORTDATA | `IMPORTDATA(url)` |  |
| 84 | GOOGLEFINANCE | GOOGLEFINANCE | `GOOGLEFINANCE(codigo_da_acao; atributo; data_de_inicio; data_de_termino/numero_de_dias; intervalo)` |  |
| 85 | GOOGLETRANSLATE | GOOGLETRANSLATE | `GOOGLETRANSLATE(texto; idioma_original; idioma_de_destino)` |  |
| 86 | SPARKLINE | SPARKLINE | `SPARKLINE(dados; opcoes)` |  |
| 87 | IMAGE | IMAGE | `IMAGE(url; modo)` |  |
| 88 | HYPERLINK | HYPERLINK | `HYPERLINK(url, [link_label])` |  |
| 89 | CONCATENATE | CONCATENAR | `CONCATENAR(string1; string2)` |  |
| 90 | TEXTJOIN | TEXTJOIN | `TEXTJOIN(delimitador, ignorar_vazio, texto1, [texto2], …)` |  |
| 91 | JOIN | JOIN | `JOIN(delimitador; valor_ou_matriz1; valor_ou_matriz2)` |  |
| 92 | SPLIT | SPLIT | `SPLIT(texto; delimitador; [dividir_por_cada], [remover_texto_vazio])` |  |
| 93 | LEFT | ESQUERDA | `ESQUERDA(string; numero_de_caracteres)` |  |
| 94 | RIGHT | DIREITA | `DIREITA(string; numero_de_caracteres)` |  |
| 95 | MID | EXT.TEXTO | `EXT.TEXTO(string; iniciando_com; extrair_tamanho)` | EXT.TEXTO |
| 96 | LEN | NÚM.CARACT | `NÚM.CARACT(texto)` |  |
| 97 | TRIM | ARRUMAR | `ARRUMAR(texto)` | ARRUMAR (não ARRUMAR.ESPAÇOS). |
| 98 | UPPER | MAIÚSCULA | `MAIÚSCULA(texto)` |  |
| 99 | LOWER | MINÚSCULA | `MINÚSCULA(texto)` |  |
| 100 | PROPER | PRI.MAIÚSCULA | `PRI.MAIÚSCULA(texto_a_converter_em_maiusculas)` | PRI.MAIÚSCULA |
| 101 | SUBSTITUTE | SUBSTITUIR | `SUBSTITUIR(texto_a_pesquisar; pesquisar; substituir_por; numero_da_ocorrencia)` |  |
| 102 | REPLACE | MUDAR | `MUDAR(texto; posicao; tamanho; novo_texto)` | MUDAR (como no Excel). |
| 103 | FIND | PROCURAR | `PROCURAR(pesquisar; texto_a_pesquisar; iniciando_com)` |  |
| 104 | SEARCH | LOCALIZAR | `LOCALIZAR(pesquisar; texto_a_pesquisar; iniciando_com)` |  |
| 105 | TEXT | TEXTO | `TEXTO(numero; formato)` |  |
| 106 | VALUE | VALOR | `VALOR(texto)` |  |
| 107 | REGEXMATCH | REGEXMATCH | `REGEXMATCH(texto; expressao_regular)` |  |
| 108 | REGEXEXTRACT | REGEXEXTRACT | `REGEXEXTRACT(texto; expressao_regular)` |  |
| 109 | REGEXREPLACE | REGEXREPLACE | `REGEXREPLACE(texto; expressao_regular; substituicao)` |  |
| 110 | TODAY | HOJE | `HOJE()` | Volátil (1x/dia). |
| 111 | NOW | AGORA | `AGORA()` | Volátil. |
| 112 | DATE | DATA | `DATA(ano; mes; dia)` |  |
| 113 | DATEDIF | DATADIF | `DATADIF(data_de_inicio; data_de_termino; unidade)` |  |
| 114 | DAY | DIA | `DIA(data)` |  |
| 115 | MONTH | MÊS | `MÊS(data)` |  |
| 116 | YEAR | ANO | `ANO(data)` |  |
| 117 | WEEKDAY | WEEKDAY | `WEEKDAY(date; [type])` | Permanece em inglês na lista. |
| 118 | WEEKNUM | WEEKNUM | `WEEKNUM(data; [tipo])` |  |
| 119 | ISOWEEKNUM | NÚMSEMANAISO | `NÚMSEMANAISO(data)` |  |
| 120 | EDATE | DATAM | `DATAM(data_de_inicio)` |  |
| 121 | EOMONTH | FIMMÊS | `FIMMÊS(data_de_inicio; meses)` |  |
| 122 | NETWORKDAYS | DIATRABALHOTOTAL | `DIATRABALHOTOTAL(data_de_inicio; data_de_termino; feriados)` |  |
| 123 | WORKDAY | DIATRABALHO | `DIATRABALHO(data_de_inicio, numero_de_dias, [feriados])` |  |
| 124 | DATEVALUE | DATA.VALOR | `DATA.VALOR(string_de_data)` |  |
| 125 | TIMEVALUE | VALOR.TEMPO | `VALOR.TEMPO(string_de_hora)` |  |
| 126 | HOUR | HORA | `HORA(horario)` |  |
| 127 | MINUTE | MINUTO | `MINUTO(horario)` |  |
| 128 | ISBLANK | ÉCÉL.VAZIA | `ÉCÉL.VAZIA(valor)` |  |
| 129 | ISNUMBER | ÉNÚM | `ÉNÚM(valor)` |  |
| 130 | ISTEXT | ÉTEXTO | `ÉTEXTO(valor)` |  |
| 131 | ISERROR | ÉERROS | `ÉERROS(valor)` |  |
| 132 | ISNA | É.NÃO.DISP | `É.NÃO.DISP(valor)` |  |
| 133 | ISEMAIL | ISEMAIL | `ISEMAIL(valor)` |  |
| 134 | ISDATE | ISDATE | `ISDATE(valor)` |  |
| 135 | PMT | PGTO | `PGTO(taxa; numero_de_periodos; valor_atual; valor_futuro; fim_ou_inicio)` |  |
| 136 | FV | VF | `VF(taxa; numero_de_periodos; valor_do_pagamento; valor_atual; fim_ou_inicio)` |  |
| 137 | PV | VP | `VP(taxa; numero_de_periodos; valor_do_pagamento; valor_futuro; fim_ou_inicio)` |  |
| 138 | NPV | VPL | `VPL(desconto; fluxo_de_caixa1; fluxo_de_caixa2)` |  |
| 139 | IRR | TIR | `TIR(quantias_de_fluxos_de_caixa; taxa_estimada)` |  |
| 140 | RATE | TAXA | `TAXA(numero_de_periodos; pagamento_por_periodo; valor_atual; valor_futuro; fim_ou_inicio; taxa_estimada)` |  |
| 141 | EPOCHTODATE | EPOCHTODATE | `EPOCHTODATE(carimbo de data/hora, [unidade])` |  |
| 142 | SHEET | PLANILHA | `SHEET(value)` | Lançada em fevereiro de 2026. |
| 143 | SHEETS | PLANILHAS | `SHEETS(reference)` | Lançada em fevereiro de 2026. |
| 144 | AI | IA | `AI() ou Gemini()` | Também aceita =Gemini(). Exige plano com Gemini. |

---

## 3. Armadilhas e erros comuns que um modelo de linguagem comete

Formato: erro → por que está errado → correção. Certeza entre colchetes.

### 3.1 Localidade e sintaxe

1. **Escrever `=PROCV(A2,B:C,2,0)` para usuário brasileiro.** Na localidade Brasil o separador é `;` e a vírgula é decimal: `=PROCV(A2;B:C;2;0)`. [Forte]
2. **Escrever matriz literal `{1,2,3}` em pt-BR.** Colunas se separam com `\`: `={1\2\3}`; linhas com `;`. [Absoluta]
3. **Gerar Apps Script com nomes traduzidos**: `setFormula('=SOMA(A1:A10)')` dá `#NAME?`. Use `=SUM(A1:A10)`; e com mais de um argumento use `;` numa planilha pt-BR: `'=IF(A2="";"";B2*C2)'`. Ponto e vírgula é aceito em qualquer localidade, vírgula só nas de ponto decimal. Para tornar o script independente de localidade, o script construtor pode fixar a localidade no início (`ss.setSpreadsheetLocale('pt_BR')`) e então usar sempre `;`. [Forte]
4. **Supor que a localidade troca o idioma das funções.** São configurações separadas; o idioma segue a conta e a opção por usuário "Sempre usar nomes de função em inglês". Entregue as duas versões. [Absoluta]
5. **Usar `0.5` dentro de fórmula pt-BR.** É `0,5`. Dentro da string de uma QUERY, porém, números usam ponto (`"where C > 0.5"`). [Forte]
6. **Escrever formato numérico na notação brasileira** (`"#.##0,00"`) em `setNumberFormat` ou na Sheets API. O padrão usa sempre ponto decimal e vírgula de milhar (`"#,##0.00"`); a localidade só muda a exibição. Moeda: `'"R$" #,##0.00'`. Milhões: `0.0,,"M"`. [Absoluta para a regra; Forte para os exemplos]
7. **Usar `"dd/mm/aaaa"` em TEXTO ou em formato.** Use tokens em inglês: `"dd/mm/yyyy"`. [Absoluta para os tokens documentados; Indeterminado se `aaaa` também é aceito]
8. **Data dentro de QUERY sem a palavra-chave e formato ISO.** Certo: `"where A >= date '"&TEXT(H1;"yyyy-mm-dd")&"'"`. [Absoluta/Forte]
9. **`month()` na QUERY tratado como 1 a 12.** É 0 a 11. [Absoluta]

### 3.2 Funções que não existem ou se comportam diferente do Excel

10. **TEXTSPLIT** → use `SPLIT(texto; delimitador; FALSO; FALSO)` (lembrar que, por padrão, SPLIT separa por cada caractere do delimitador). [Absoluta]
11. **TEXTBEFORE / TEXTAFTER** → `REGEXEXTRACT(A2;"^(.*?)@")` e `REGEXEXTRACT(A2;"@(.*)$")`, ou `ESQUERDA(A2;PROCURAR("@";A2)-1)`. [Absoluta para a ausência]
12. **GROUPBY / PIVOTBY** → `QUERY(A1:D;"select B, sum(D) where B is not null group by B label sum(D) 'Total'";1)` ou tabela dinâmica. [Absoluta para a ausência]
13. **PROCX** (nome do Excel em português) → `XLOOKUP` (sem tradução no Google). [Absoluta]
14. **TRIMRANGE e o operador `A:.A`** → `FILTER(A2:A; A2:A<>"")` ou `TOCOL(A2:A; 1)`. [Absoluta para a ausência]
15. **SORTBY** → `SORT(intervalo; intervalo_chave; FALSO)` (SORT do Google já aceita um intervalo externo como chave). [Absoluta]
16. **TAKE / DROP / EXPAND** → evitar (situação indeterminada); usar `CHOOSEROWS`, `ARRAY_CONSTRAIN`, `SEQUENCE`. [Indeterminado/Absoluta]
17. **FILTER com terceiro argumento "se vazio"** (`=FILTER(A:A;B:B="x";"Nada")`) → no Google o terceiro argumento é outra **condição**; o resultado vira erro. Use `SEERRO(FILTER(...);"Nada")`. [Absoluta]
18. **SORT com `-1`/`1` como ordem e índice antes da ordem no estilo Excel** (`SORT(A2:C;2;-1)`) → no Google o terceiro argumento é VERDADEIRO/FALSO. `-1` é interpretado como verdadeiro. [Absoluta para a sintaxe; Fraca para a interpretação de -1]
19. **UNIQUE achando que ignora maiúsculas.** Diferencia. Para unificar: `UNIQUE(MINÚSCULA(A2:A))` ou `ARRAYFORMULA(PRI.MAIÚSCULA(...))`. [Fraca]
20. **Referências estruturadas no estilo Excel** (`Tabela1[@Valor]`, `[@Coluna]` de linha atual). O Google tem `Tabela[Coluna]`, `[#ALL]`, `[#HEADERS]`, `[#TOTALS]`, `[#DATA]`; referência à "linha atual" com `@` não está documentada. [Absoluta para o que existe; Indeterminado para `@`]
21. **CONCAT com vários argumentos.** No Google aceita só dois. Use `&`, `CONCATENAR` ou `TEXTJOIN`. [Absoluta]
22. **REGEX com lookahead `(?=...)`, lookbehind ou `\1`.** RE2 não suporta. [Forte]
23. **REGEXMATCH em número** (`=REGEXMATCH(A2;"^9")` com A2 numérico) → erro; use `REGEXMATCH(A2&"";"^9")`. [Absoluta]
24. **VLOOKUP sem o quarto argumento** → busca aproximada silenciosa. Sempre `FALSO`/`0`. Prefira XLOOKUP. [Forte]
25. **IMAGE com link do Google Drive ou SVG.** Não funciona. [Absoluta]
26. **IMPORTRANGE dependendo de AGORA ou ALEATÓRIO.** `#ERROR!`. HOJE é permitido. [Absoluta]
27. **AI aninhada** (`=SE(AI(...)="positivo";...)`) → não suportado; ponha a AI numa coluna e referencie a coluna. [Absoluta]
28. **Funções personalizadas que enviam e-mail ou escrevem em outras células.** Não podem; use menu, botão ou acionador instalável. [Absoluta]
29. **Supor que INDIRETO e DESLOC são voláteis como no Excel.** O Google só lista HOJE, AGORA, ALEATÓRIO, ALEATÓRIOENTRE (e RANDARRAY). [Absoluta para a lista; Indeterminado para o comportamento real]
30. **Dizer "coluna aberta A:A não pesa mais".** O artigo oficial de desempenho diz para preferir intervalos fechados em funções pesadas. Porém, em fórmulas de matriz que precisam crescer (`ARRAYFORMULA`, `FILTER` de cadastro), intervalo aberto como `A2:A` continua sendo o padrão prático. Equilíbrio: aberto onde a fórmula precisa acompanhar novos dados; fechado (ou Tabela) em agregações repetidas. [Absoluta + Forte]
31. **Formatação condicional referenciando outra aba diretamente.** Exige `INDIRECT`. Intervalo nomeado dentro da regra também costuma falhar. [Absoluta / Fraca]
32. **Fórmula de matriz espalhando sobre células preenchidas.** `#REF!`. Deixe a área livre. [Forte]
33. **Gráfico de funil "nativo".** Não existe; use barras empilhadas com série invisível. **Gráfico de indicador** existe (`scorecardChart` na API). [Forte]

