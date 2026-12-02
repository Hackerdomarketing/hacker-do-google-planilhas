# Rotas para criar e alterar planilhas, contradições e lacunas

> Fonte: estudo de domínio da skill (6 de outubro de 2026), com certeza graduada em cada item: [Absoluta] fonte oficial; [Forte] três ou mais fontes convergentes; [Fraca] evidência parcial; [Popular] repetido sem validação; [Indeterminado] exige teste numa planilha viva.


Data: 6 de outubro de 2026. Conta de teste: conta do usuário (localidade padrão português do Brasil). Os dois arquivos de teste foram enviados com conversão automática e depois movidos para a lixeira.

## Método

1. Gerar .xlsx com openpyxl, fórmulas escritas com nomes em inglês e vírgula como separador (formato interno do padrão Office Open XML).
2. Enviar ao Drive com `create_file` (tipo de conteúdo .xlsx, conversão padrão ligada).
3. Ler o resultado calculado com `read_file_content` (valores exibidos) e exportar de volta para .xlsx com `download_file_content` para ver como o Google guardou cada fórmula.

## Resultado (Verdade Absoluta para este ambiente: observado diretamente)

| Fórmula gravada no .xlsx | Resultado no Google Planilhas convertido |
|---|---|
| `=QUERY(Dados!A1:C6,"select B, sum(C) group by B",1)` | Calculou e espalhou a tabela agrupada correta |
| `=ARRAYFORMULA(IF(Dados!C2:C6="","",Dados!C2:C6*2))` | Calculou e espalhou |
| `=SPARKLINE(Dados!C2:C6)` e `=SPARKLINE({1,3,2,5})` | Fórmula preservada (FORMULATEXT devolve `=SPARKLINE({1\3\2\5})`, já convertida para a sintaxe de matriz do Brasil) |
| `=FILTER(...)`, `=SORT(...;1;FALSE)`, `=UNIQUE(...)` | Calcularam corretamente (contradiz o relato da SpreadsheetWeb de `#NAME?`, que tratava de fórmulas vindas do Excel com prefixo `_xlfn`) |
| `=LET(x,2,x*3)` | 6 |
| `=XLOOKUP(...)` | Correto |
| `={1,2;3,4}` (matriz literal no padrão do arquivo) | Espalhou 2 por 2 corretamente |
| `=SUMIFS`, `=IFERROR`, `=TEXT(data,"yyyy-mm")`, `=REGEXEXTRACT`, `=COUNTUNIQUE` | Corretos |
| `=TOCOL(...)`, `=VSTACK(...)`, `=BYROW(...,LAMBDA(r,r*10))` | Corretos |
| `=GOOGLEFINANCE("CURRENCY:USDBRL")` | Devolveu a cotação |
| `=SOMA(1,2)` (nome em português dentro do .xlsx) | `#NAME?` |
| `=IMAGE("https://...png")` | `#REF!` (provável pedido de "Permitir acesso" a dados externos; não confirmado) |
| Formato numérico `"R$" #,##0.00` | Exibido como `R$ 5,00` |
| Formato de data `dd/mm/yyyy` | Exibido como `01/09/2026` |

Na exportação de volta para .xlsx, o Google embrulha suas funções exclusivas em `IFERROR(__xludf.DUMMYFUNCTION("..."); valor)` e omite SPARKLINE; isso é só a exportação, não o estado da planilha Google.

## Conclusões para a skill

1. **A rota ".xlsx gerado + conversão pelo conector do Drive" funciona para as funções exclusivas do Google** (QUERY, ARRAYFORMULA, FILTER, SORT, UNIQUE, LET, LAMBDA e auxiliares, SPARKLINE, GOOGLEFINANCE, matrizes literais), desde que as fórmulas sejam gravadas **com nomes em inglês e vírgula** (o padrão do arquivo). A planilha convertida assume a localidade da conta (pt-BR) e passa a exibir `;` e `\` sozinha.
2. **Nunca gravar nomes em português no .xlsx** (`SOMA` vira `#NAME?`).
3. **O agente pode verificar o resultado** lendo a planilha convertida com `read_file_content` e procurando `#NAME?`, `#REF!`, `#ERROR!`, `#N/A`, `#DIV/0!`, `#VALUE!` — ciclo de construir, ler, corrigir.
4. Não verificado neste teste: validação de dados, formatação condicional, cores alternadas, gráficos e proteções após a conversão. Para esses, considerar a rota do script construtor (Apps Script) como complemento ou pedir ao usuário uma captura de tela.



## Segunda bateria de testes (mesmo dia, cinco planilhas temporárias, todas enviadas para a lixeira depois)

| Achado | Evidência | Regra para a skill |
|---|---|---|
| **Intervalo aberto do Google (`A2:A`, `$B$2:$B`) gravado no .xlsx quebra** | `=ARRAYFORMULA(IF(A2:A="",...))` virou `#NAME?`; `=COUNTA(A2:A)` devolveu 1 em vez de 4 (erro silencioso) | No .xlsx use intervalo fechado (`A2:A5000`), coluna inteira (`A:A`, que funcionou) ou intervalo nomeado. O `kit_planilha.formula()` bloqueia. Depois de convertida, a planilha aceita intervalos abertos digitados normalmente. |
| **Nome de LET ou parâmetro de LAMBDA que parece célula quebra a fórmula** | `LET(...; a1; YEAR(...); ...)` deu erro nos blocos de histórico; trocado por `anoFim`, funcionou | Nunca use nomes como `a1`, `x2`, `ab12`, `r1c1`. O kit bloqueia. |
| **Intervalo nomeado maior que a grade é cortado na conversão** | Nome definido até a linha 40.000 numa aba com 21 linhas usadas: `ROWS(bFat)` = 999 | A grade convertida tem o maior entre 1.000 linhas e a última linha usada. Grave uma célula formatada na última linha usada pelos nomes (`kit_planilha.garantir_linhas`). |
| **Intervalos nomeados funcionam** | `SUMIFS(bInv; bData; ">="&...)` calculou certo | Pode usar `DefinedName` do openpyxl. |
| **Formato numérico da célula-âncora não se propaga para as células espalhadas** | Base com `ARRAYFORMULA`: só a linha 2 saiu como `R$ 800,00`; o resto saiu cru. Datas vindas de `DATE(...)` saíram formatadas como data automaticamente | Aplique o formato ao intervalo inteiro que o resultado vai ocupar. |
| **Data gravada pelo openpyxl sem formato aparece como `2025-02-01`** | Coluna de datas sem `number_format` | Sempre defina `dd/mm/yyyy` nas colunas de data. |
| **`TEXTJOIN` de lista vazia devolve texto vazio, não erro** | `IFERROR(TEXTJOIN(...);"nenhuma")` mostrou vazio | Use `LET(lista; TEXTJOIN(...); IF(lista=""; "nenhuma"; lista))`. |
| **Tamanho máximo prático do envio pelo conector** | Arquivo de 6 KB (8,4 mil caracteres em base64) enviado sem erro; arquivo de 14 KB (19 mil caracteres) falhou duas vezes por erro de transcrição e uma vez por bloqueio do filtro de segurança; uma tentativa com conferência por `cmp` antes do envio funcionou | Até cerca de 9 KB enxutos (`kit_planilha.preparar_para_drive`): envio direto. Acima disso: entregar o .xlsx para o usuário importar (Arquivo > Importar > Enviar, ou arrastar para o Google Drive) ou usar o script construtor. Nunca tentar "de memória": sempre ler o .b64 do disco e, se possível, conferir a transcrição com `cmp` antes de enviar. |
| **Ler a planilha convertida tem limite de linhas** | `read_file_content` mostra só as primeiras ~50 linhas de cada aba | Coloque uma aba **Verificações** no começo do arquivo (ou no topo da aba Início) com contagem de erros por aba e a lista de células com erro, para conferir tudo lendo só o topo. |

---

## Estudo original das rotas (antes do teste empírico; onde houver conflito, vale o teste acima)

### 3.4 Rota de criação

54. **Gravar QUERY, IMPORTRANGE, SPARKLINE, GOOGLEFINANCE num .xlsx gerado por openpyxl e prometer que "vai funcionar".** O openpyxl grava a fórmula como texto bruto sem valor em cache; o que acontece na conversão do Drive para estas funções não foi testado publicamente. [Indeterminado — ver seção 5]
55. **Usar `_xlfn.` em fórmulas para o Google.** Prefixo de compatibilidade do Excel; no Google não tem significado e, segundo o teste da SpreadsheetWeb, `_xlfn.TOCOL(...)` chega como erro após a conversão. Não usar. [Fraca]


## 5. Comparação das rotas pelas quais uma inteligência artificial cria uma planilha Google formatada

### 5.1 Rota A: gerar .xlsx com openpyxl e enviar ao Drive convertendo para Planilhas

O que foi verificado localmente (openpyxl 3.1.5, 6 de outubro de 2026): o openpyxl grava qualquer texto de fórmula literalmente na marca `<f>` do arquivo, sem valor calculado em cache e sem prefixo. `=QUERY(...)`, `=ARRAYFORMULA(...)`, `=SPARKLINE(...)`, `=FILTER(...)`, `=LET(...)` saem exatamente como escritos (nomes em inglês, separador vírgula, que é o formato interno do OOXML). Validação de lista sai como `<dataValidation type="list">` e formatação condicional por fórmula como `<cfRule type="expression">`. [Absoluta: teste executado nesta pesquisa]

O que acontece na conversão do Drive:
- Formatos de célula, larguras, mesclagens, abas, cores: preservados na prática. [Forte: GPT for Work, SpreadsheetWeb, The Bricks]
- Validação de lista e formatação condicional básica: preservadas; regras complexas com fórmula às vezes precisam ser refeitas. [Fraca: GPT for Work, sem teste controlado]
- Gráficos: convertem; estilos detalhados, temas, efeitos 3D podem mudar; desde julho de 2026 combinados com eixo secundário e dispersão com várias séries X são preservados. [Absoluta para as melhorias de 2026; Fraca para o resto]
- Tabelas dinâmicas: convertem; desde agosto e setembro de 2026 grupos e ordem personalizada são preservados. [Absoluta]
- Tabelas do Excel (`Table1`) e funções do Excel que **o conversor reconhece** (XLOOKUP, por exemplo) são traduzidas para forma nativa, com referências estruturadas reescritas como `$C$4:$C$18` e embrulhadas em `ARRAY_CONSTRAIN(ARRAYFORMULA(...); linhas; colunas)` dimensionado pelo valor em cache. Funções que o conversor **não** traduz chegam no formato do Excel e dão `#NAME?` (FILTER e SORT com intervalos comuns, no teste) ou `#ERROR!` (TOCOL, CHOOSECOLS, WRAPROWS com referência de tabela, chegam como `_xlfn.TOCOL(...)`). UNIQUE recalculado sob as regras do Google pode ser cortado pelo `ARRAY_CONSTRAIN` e perder linhas sem erro. [Fraca: um único teste controlado, SpreadsheetWeb, 1 de julho de 2026]
- Funções exclusivas do Google gravadas por openpyxl (QUERY, ARRAYFORMULA, IMPORTRANGE, SPARKLINE, GOOGLEFINANCE): **não encontrei relato nem teste público** do resultado. Indício indireto: quando o próprio Google exporta para .xlsx, ele embrulha essas funções em `IFERROR(__xludf.DUMMYFUNCTION("QUERY(...)"); valor_em_cache)` e, na reimportação, o Google reconhece o embrulho e restaura a fórmula original. Isso sugere que o importador do Google entende pelo menos esse formato; não prova que entende a fórmula "nua" vinda do openpyxl. [Indeterminado; indício: SpreadsheetWeb e GRID sobre DUMMYFUNCTION]
- O que certamente **não** existe em .xlsx e portanto se perde: Apps Script (menus, acionadores, botões com script), Tabelas do Google com tipos de coluna e chips, chips inteligentes, listas suspensas em estilo chip com seleção múltipla, notificações condicionais, segmentações de dados como objeto do Google, gráfico de indicador, visualizações de filtro com nome, proteções com editores específicos (o .xlsx só tem proteção por senha de folha). [Forte, por estrutura do formato]
- Célula com mais de 50 000 caracteres é removida. [Absoluta]

Veredito: boa para "dados + formatação + validação simples + gráficos comuns + fórmulas universais" (SOMA, SOMASES, XLOOKUP, ÍNDICE/CORRESP, SE). Ruim para o que torna uma planilha Google forte (QUERY, ARRAYFORMULA, matrizes dinâmicas, Tabelas, chips, automação). Se usar: grave apenas fórmulas compatíveis com Excel; deixe as exclusivas do Google para um script de pós-processamento ou para o usuário colar.

### 5.2 Rota B: script construtor colado em Extensões > Apps Script

- Fidelidade: total sobre tudo que o SpreadsheetApp expõe (abas, valores, fórmulas, formatos numéricos, validações, formatação condicional, bandas, congelamento, larguras, cores, proteções, intervalos nomeados, gráficos incorporados, filtros, segmentações, agrupamento de linhas, caixas, imagens, menus, acionadores). Com o serviço avançado Sheets, também Tabelas, gráfico de indicador, chips de pessoa e arquivo, e qualquer pedido de `batchUpdate`. [Absoluta para as capacidades]
- Fórmulas: com `setSpreadsheetLocale('pt_BR')` no início, gravar nomes em inglês com `;` (contradição C2 explica o porquê). O usuário verá os nomes em português se a conta dele estiver em português.
- Custo para o usuário: copiar, colar, executar, passar pela tela de autorização (e de aplicativo não verificado em conta gratuita), marcar todos os escopos. Seis minutos de tempo máximo por execução (sobra para qualquer planilha razoável).
- Riscos: erro de execução no meio deixa a planilha parcialmente montada (mitigação: construtor idempotente, como na seção 4.13); o modelo não vê o resultado (mitigação: o script termina com `alert` ou grava uma aba "Leia-me" com checagens; o usuário pode mandar captura de tela).
- Veredito: **melhor rota padrão para a skill** quando não há acesso direto à conta.

### 5.3 Rota C: Sheets API `batchUpdate` (ou o servidor MCP oficial do Planilhas)

- Fidelidade: a maior possível; 74 tipos de pedido no `batchUpdate` (entre eles `AddTableRequest`, `AddChartRequest`, `AddBandingRequest`, `AddConditionalFormatRuleRequest`, `SetDataValidationRequest`, `AddProtectedRangeRequest`, `AddSlicerRequest`, `AddFilterViewRequest`, `AddDimensionGroupRequest`, `UpdateCellsRequest` com `chipRuns`, `RepeatCellRequest`, `UpdateSpreadsheetPropertiesRequest` para localidade e fuso). Não cria menus, acionadores nem funções personalizadas (isso exige Apps Script). [Absoluta: referência de pedidos]
- Acesso: precisa de projeto do Google Cloud com OAuth, ou o **servidor MCP oficial** (`https://sheetsmcp.googleapis.com/mcp/v1`, em Prévia para Desenvolvedores) conectado ao Claude, que já expõe leitura, escrita, fórmulas, inserção de linhas e `batchUpdate` estrutural. [Absoluta]
- Cotas: 60 escritas por minuto por usuário; tudo em um `batchUpdate` conta como uma escrita; até 180 segundos por pedido. [Absoluta]
- Vantagem decisiva: o agente **lê o resultado** (`spreadsheets.get` com `effectiveValue`, erros de fórmula) e corrige em ciclo.
- Veredito: **melhor rota quando disponível** (servidor MCP do Planilhas ou credencial de API). Mesmos cuidados de fórmula: nomes em inglês e separador da localidade (a observação do Stack Overflow 80005626 cita que o serviço avançado se comporta igual ao SpreadsheetApp).

### 5.4 Rota D (complementar): Gemini no próprio Planilhas

Quando o usuário tem plano com Gemini, o painel "Build" cria a planilha inteira a partir de instruções em português (desde junho de 2026) e mostra o plano antes de executar. A skill pode entregar um prompt detalhado como alternativa. Fidelidade a um projeto específico é menor e não reprodutível. [Absoluta para a existência]

### 5.5 Rota E (híbrida, conector do Drive deste ambiente)

O conector do Google Drive disponível converte uploads para o tipo Google por padrão (um .xlsx enviado vira Planilha Google). Combinação recomendada quando não há MCP do Planilhas: subir .xlsx gerado com dados, formatos e fórmulas universais (rota A), e entregar junto um script de pós-processamento curto (rota B) que aplica QUERY, ARRAYFORMULA, Tabelas, chips, menus e acionadores. [Forte, por composição]

### 5.6 Matriz de fidelidade

| Recurso | A: .xlsx (openpyxl) + conversão | B: script construtor | C: Sheets API / MCP |
|---|---|---|---|
| Valores, formatos numéricos, fontes, cores, bordas, larguras, mesclas | Sim [Forte] | Sim | Sim |
| Fórmulas universais (SOMA, SE, PROCV, XLOOKUP, SOMASES) | Sim, com risco de embrulho ARRAY_CONSTRAIN em matrizes [Fraca] | Sim | Sim |
| QUERY, ARRAYFORMULA, SPARKLINE, IMPORTRANGE, GOOGLEFINANCE | Indeterminado | Sim | Sim |
| FILTER, SORT, UNIQUE, TOCOL, CHOOSECOLS | Risco de #NAME?/#ERROR! [Fraca] | Sim | Sim |
| Validação de lista | Sim (seta; sem estilo chip) [Fraca] | Sim | Sim |
| Formatação condicional | Básica sim; complexa às vezes [Fraca] | Sim | Sim |
| Cores alternadas (bandas do Google) | Não (vira formatação estática) [Popular] | Sim | Sim |
| Gráficos comuns | Sim, estilo pode mudar | Sim | Sim |
| Gráfico de indicador | Não | Só via serviço avançado | Sim |
| Tabelas do Google com tipos de coluna | Não (tabela do Excel vira intervalo) [Fraca] | Só via serviço avançado | Sim |
| Chips (pessoa, arquivo) | Não | Só via serviço avançado | Sim |
| Proteção com editores específicos | Não | Sim | Sim |
| Menus, botões, acionadores, funções personalizadas | Não | Sim | Não (exige Apps Script) |
| O agente vê o resultado e corrige | Parcial (pode ler o arquivo convertido) | Não | Sim |
| Esforço do usuário | Abrir o arquivo | Colar e executar, autorizar | Conectar uma vez |

---

## 6. Contradições encontradas

**C1. Limite de células: 10 milhões ou 20 milhões?**
- Post oficial de 22 de abril de 2026: 20 milhões é **beta** com inscrição por formulário, liberado em ondas. https://workspaceupdates.googleblog.com/2026/04/faster-performance-and-doubled-cell-limits-in-Google-Sheets.html
- Página oficial de limites do Drive (baixada em 6 de outubro de 2026): "até 20 milhões de células ou 100 MB" sem ressalva. https://support.google.com/drive/answer/37603
- Revendedor Softprom (10 de setembro de 2026): aplicado automaticamente a todos os clientes Workspace em setembro de 2026.
- Blog Carly (17 de junho de 2026) e muitos tutoriais: 10 milhões.
- Posição para a skill: projetar para caber em **10 milhões**; mencionar que contas podem ter 20 milhões. [Indeterminado quanto à disponibilidade geral para contas gratuitas]

**C2. Como `setFormula` lida com localidade.**
- Stack Overflow 80005626 (pt-BR, setembro de 2026): nomes em inglês obrigatórios; separador **deve** seguir a localidade (`;`); vírgula falha com números literais.
- Outra resposta na mesma pergunta: `;` funciona em qualquer localidade; vírgula só nas de ponto decimal (compatível com a anterior).
- Terceira resposta (pontuação negativa): `setFormula` espera nomes traduzidos e `setFormulaR1C1` seria independente. Contradiz as duas primeiras e o relato empírico; descartar.
- Documentação oficial: silenciosa ("a fórmula deve estar em notação A1").
- Posição: nomes em inglês, `;`, e fixar a localidade no início do construtor. [Forte]

**C3. Nomes em português na lista oficial versus artigos.**
- A tabela oficial em português mostra `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `XLOOKUP`, `WEEKDAY`, `NETWORKDAYS`, `EOMONTH` em inglês; os artigos de ajuda em português das três primeiras mostram `SOMASES`, `CONT.SES` (título "COUNT.SES") e `MÉDIASES`, e alguns exemplos misturam nomes em inglês com `;`.
- A tabela mostra `MAPEAR` para MAP, mas a sintaxe segue `MAP(...)`; e `PLANILHA`/`PLANILHAS` para SHEET/SHEETS com sintaxe em inglês.
- Há células da tabela com texto trocado pelo nome da categoria ("lógico" no lugar de SEERRO, "estatística" no lugar de CONT.NÚM).
- Posição: a tradução oficial está incompleta e com erros de edição; para estes nomes a resposta é [Indeterminado] sem teste numa célula viva. Mitigação: a skill entrega a versão em inglês junto (que sempre funciona se o usuário marcar "Sempre usar nomes de função em inglês", e que é a forma interna).

**C4. Frequência de atualização do IMPORTRANGE.**
- Página de localidade e cálculo: IMPORTRANGE recalcula a cada 30 minutos. https://support.google.com/docs/answer/58515
- Página do IMPORTRANGE: verifica atualizações de hora em hora enquanto o documento está aberto; reabrir o documento não força recarga; e também diz que qualquer atualização na origem faz os destinos abertos recarregarem. https://support.google.com/docs/answer/3093340
- Posição: tratar como "quase em tempo real quando a origem muda, com verificação periódica de 30 a 60 minutos". [Indeterminado no detalhe]

**C5. SHEETS aceita argumento?**
- Blog oficial de fevereiro de 2026: "não aceita argumentos; fórmulas com argumento dão erro".
- Artigo de ajuda de SHEETS e a tabela oficial: `SHEETS([referência])` com argumento opcional.
- Posição: usar `=SHEETS()` sem argumento. [Indeterminado para o argumento]

**C6. TAKE e DROP.** SpreadsheetWeb (teste de julho de 2026): funcionam se digitados. InfoInspired (atualizado em setembro de 2026): DROP não existe. Lista oficial: ausentes. [Indeterminado]

**C7. Intervalos abertos (`A:A`) prejudicam desempenho?** Documentação oficial: sim, preferir fechados. Parte da comunidade: o motor ignora o final vazio. Posição: seguir a documentação em agregações repetidas, usar abertos onde a fórmula precisa crescer. [Absoluta para a recomendação oficial]

**C8. INDIRETO e DESLOC voláteis?** No Excel, sim. Na documentação do Google, não citados. Comunidade majoritariamente diz "trate como voláteis por segurança". [Indeterminado]

**C9. Gráfico de indicador.** Não aparece na página oficial de tipos de gráfico; existe no editor (tutoriais) e na Sheets API (`scorecardChart`). Não existe no enum `Charts.ChartType` do Apps Script. [Forte para a existência]

**C10. Ajude-me a organizar.** Em 2024 era geração de modelo de tabela; em 2026 a mesma entrada leva ao construtor completo de planilhas ("Build"). Matérias de abril de 2026 usam os dois nomes. [Forte]

**C11. Webhook com `ContentService` versus `HtmlService`.** Documentação oficial e a maioria dos exemplos usam `ContentService` para JSON. Um blog de fevereiro de 2026 afirma que `ContentService` causa 302 rejeitado pelo Telegram e que `HtmlService` resolve. O 302 acontece de qualquer forma na URL `/exec` (Justin Poehnelt). [Fraca para a alegação do blog]

**C12. Qualidade de fontes "novidades de 2026".** Um artigo (ModelMonkey, maio de 2026) afirma: `getRangeList` novo em abril de 2026, limite de cache ampliado, escopos `spreadsheets` e `drive` descontinuados para o terceiro trimestre de 2026. Nada disso aparece nas notas de versão oficiais; `getRangeList` é antigo. Fonte classificada como não confiável. [Absoluta para a refutação]

**C13. Funções no Google: "algumas continuam em inglês" versus tabela traduzida.** O blog de 2015 avisa que algumas funções continuam em inglês; a tabela atual em português lista dezenas em inglês (QUERY, FILTER, SORT, UNIQUE, ARRAYFORMULA, IFS, SWITCH, SEQUENCE, LET, LAMBDA, XLOOKUP, TEXTJOIN, MAXIFS, MINIFS, COUNTUNIQUE, ISBETWEEN). Não é contradição real: confirma que funções lançadas depois de 2015 em geral não ganharam tradução. [Forte]

---

## 7. Lacunas (o que não consegui validar e como fechar)

1. **Digitar nome em inglês numa interface em português converte automaticamente?** Não encontrei fonte oficial nem teste. Indício fraco e ambíguo: no Web Applications 151528 um usuário atribuiu um erro de análise ao uso de nomes ingleses numa planilha com localidade do seu país, mas o erro pode ter sido de separador. A existência da opção por usuário sugere que, desmarcada, os nomes ingleses podem não ser aceitos. [Indeterminado] Fechar com teste: conta em português, opção desmarcada, digitar `=SUM(1;2)`.
2. **Destino das funções exclusivas do Google gravadas em .xlsx pelo openpyxl após a conversão do Drive** (QUERY, ARRAYFORMULA, SPARKLINE, IMPORTRANGE, GOOGLEFINANCE, matrizes literais). Fechar com teste: gerar o arquivo da seção 5.1 e enviar com conversão (exige permissão para criar arquivo no Drive do usuário; não fiz sem autorização).
3. **Se TEXTO e formatos aceitam tokens portugueses** (`aaaa`) e **se o padrão numérico dentro de TEXTO segue a notação en_US ou a local** numa planilha pt-BR.
4. **Lista exata das funções que permanecem em inglês na interface pt-BR**: a tabela oficial está inconsistente (C3).
5. **Limites sem número oficial**: regras de formatação condicional por aba, itens máximos numa lista suspensa, número de IMPORTRANGE por planilha (o limite antigo de 50 foi removido em 2017 segundo a comunidade, sem confirmação atual), tamanho máximo da string de uma QUERY.
6. **INDIRETO e DESLOC: comportamento de recálculo** no motor do Google.
7. **Referência à linha atual em Tabelas** (`Tabela[@Coluna]`): não documentada.
8. **Apps Script para estilo chip e seleção múltipla em listas suspensas**: sem método encontrado.
9. **Notas versus comentários, histórico de versões e versões nomeadas, Formulários (detalhes de mapeamento de respostas), Looker Studio, Connected Sheets em profundidade, modelos**: não pesquisados nesta rodada por prioridade.
10. **Visualização de linha do tempo**: disponibilidade por plano apoiada só em Computerworld.
11. **Detalhes do servidor MCP do Planilhas**: nomes exatos das ferramentas, se exige o Programa de Prévia para contas pessoais, cotas próprias.
12. **Situação de disponibilidade de 20 milhões de células para contas gratuitas** (C1).
13. **Desempenho comparado QUERY versus FILTER e ARRAYFORMULA versus BYROW**: só medições informais de fonte fraca.

---

## 8. Fontes principais (Ouro primeiro)

Oficiais do Google (Ouro):
- Lista de funções: https://support.google.com/docs/table/25273 (inglês e ?hl=pt-BR)
- Localidade, idioma das funções, recálculo, cálculo manual: https://support.google.com/docs/answer/58515
- Matrizes e barra invertida: https://support.google.com/docs/answer/6208276
- ARRAYFORMULA https://support.google.com/docs/answer/3093275 ; QUERY https://support.google.com/docs/answer/3093343 ; FILTER https://support.google.com/docs/answer/3093197 ; SORT https://support.google.com/docs/answer/3093150 ; UNIQUE https://support.google.com/docs/answer/10522653 ; XLOOKUP https://support.google.com/docs/answer/12405947 ; XMATCH https://support.google.com/docs/answer/12406049 ; LET https://support.google.com/docs/answer/13190535 ; LAMBDA https://support.google.com/docs/answer/12508718 ; MAP https://support.google.com/docs/answer/12568985 ; REDUCE https://support.google.com/docs/answer/12568597 ; TOCOL https://support.google.com/docs/answer/13187258 ; CHOOSECOLS https://support.google.com/docs/answer/13197914 ; VSTACK https://support.google.com/docs/answer/13191461 ; HSTACK https://support.google.com/docs/answer/13190756 ; EPOCHTODATE https://support.google.com/docs/answer/13193461 ; MARGINOFERROR https://support.google.com/docs/answer/12487850 ; COUNTUNIQUEIFS https://support.google.com/docs/answer/9584429 ; SHEETS https://support.google.com/docs/answer/16865347 ; IMPORTRANGE https://support.google.com/docs/answer/3093340 ; SPARKLINE https://support.google.com/docs/answer/3093289 ; IMAGE https://support.google.com/docs/answer/3093333 ; GOOGLEFINANCE https://support.google.com/docs/answer/3093281 ; REGEXEXTRACT https://support.google.com/docs/answer/3098244 ; SPLIT https://support.google.com/docs/answer/3094136 ; TEXT https://support.google.com/docs/answer/3094139 ; função AI https://support.google.com/docs/answer/15877199
- Funções nomeadas https://support.google.com/docs/answer/12504534 ; Tabelas https://support.google.com/docs/answer/14239833 ; validação e listas https://support.google.com/docs/answer/186103 ; formatação condicional https://support.google.com/docs/answer/78413 ; segmentações https://support.google.com/docs/answer/9245556 ; tabelas dinâmicas https://support.google.com/docs/answer/1272900 e https://support.google.com/docs/answer/7572895 ; tipos de gráfico https://support.google.com/docs/answer/190718 ; desempenho https://support.google.com/docs/answer/12159115 ; construir com Gemini https://support.google.com/docs/answer/16959434 ; limites do Drive https://support.google.com/drive/answer/37603
- Apps Script: cotas https://developers.google.com/apps-script/guides/services/quotas ; acionadores https://developers.google.com/apps-script/guides/triggers ; instaláveis https://developers.google.com/apps-script/guides/triggers/installable ; eventos https://developers.google.com/apps-script/guides/triggers/events ; funções personalizadas https://developers.google.com/apps-script/guides/sheets/functions ; aplicativo da web https://developers.google.com/apps-script/guides/web ; boas práticas https://developers.google.com/apps-script/guides/support/best-practices ; menus https://developers.google.com/apps-script/guides/menus ; caixas de diálogo https://developers.google.com/apps-script/guides/dialogs ; autorização https://developers.google.com/apps-script/guides/services/authorization ; verificação https://developers.google.com/apps-script/guides/client-verification ; serviço avançado Sheets https://developers.google.com/apps-script/advanced/sheets ; notas de versão https://developers.google.com/apps-script/release-notes ; referência Range, Sheet, Spreadsheet, RangeList, DataValidationBuilder, ConditionalFormatRuleBuilder, Protection, EmbeddedChartBuilder, BandingTheme, ClockTriggerBuilder, Cache, LockService, ChartType em https://developers.google.com/apps-script/reference/
- Sheets API: tabelas https://developers.google.com/workspace/sheets/api/guides/tables ; chips https://developers.google.com/workspace/sheets/api/guides/chips ; formatos https://developers.google.com/workspace/sheets/api/guides/formats ; limites https://developers.google.com/workspace/sheets/api/limits ; pedidos https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/request ; gráficos https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/charts ; servidor MCP https://developers.google.com/workspace/sheets/api/guides/configure-mcp-server
- Linguagem de consulta: https://developers.google.com/chart/interactive/docs/querylanguage
- Blog oficial Google Workspace Updates: Tabelas (maio de 2024), referências de tabela (novembro de 2024), consentimento granular (janeiro de 2025), ISEMAIL/ISURL (agosto de 2025), AI em mais idiomas (setembro de 2025), 20 notificações condicionais (setembro de 2025), AI com Pesquisa Google (outubro de 2025), edição em várias etapas e várias tabelas (outubro de 2025), CSV para BigQuery (novembro de 2025), SHEET e SHEETS (fevereiro de 2026), construir planilhas com Gemini, Preencher com Gemini, colar e converter, desempenho e 20 milhões (abril de 2026), Gemini em 28 idiomas e correção de erros (junho de 2026), Apps Script serviço principal (junho de 2026), gráficos combinados e dispersão (julho de 2026), grupos de tabela dinâmica (agosto de 2026), ordem manual em tabela dinâmica, cálculo manual, regiões de dados do Apps Script (setembro de 2026), funções na língua do usuário (dezembro de 2015). Todos em https://workspaceupdates.googleblog.com/

Comunidade (Prata e Bronze):
- Stack Overflow 80005626 (setFormula em pt-BR), 47634044 e 41357834 (cabeçalhos em doPost); Web Applications Stack Exchange 155128, 158358, 99938, 151528.
- SpreadsheetWeb: conversão Excel e Google, teste de julho de 2026 https://spreadsheetweb.com/excel-google-sheets-conversion-what-happens/ ; DUMMYFUNCTION https://spreadsheetweb.com/google-sheets-excel-dummyfunction/
- GRID sobre DUMMYFUNCTION: https://docs.grid.is/apiary/explain/gsdv/
- InfoInspired (localidade, QUERY com datas, ARRAYFORMULA, formatação condicional com INDIRECT, DROP).
- Better Sheets (separadores de localidade); sheets.wiki (limites de cálculo de lambdas, ARRAYFORMULA).
- Justin Poehnelt (dev.to) sobre curl e 302 em aplicativos da web.
- Carly, Zapier, SpreadsheetPoint (limite de colunas); Computerworld (linha do tempo); Softprom (resumo de setembro de 2026); GPT for Work (conversão Excel).
