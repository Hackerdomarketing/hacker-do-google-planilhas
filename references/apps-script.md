# Google Apps Script: regras, armadilhas e código de referência

> Fonte: estudo de domínio da skill (6 de outubro de 2026), com certeza graduada em cada item: [Absoluta] fonte oficial; [Forte] três ou mais fontes convergentes; [Fraca] evidência parcial; [Popular] repetido sem validação; [Indeterminado] exige teste numa planilha viva.

### 1.7 Google Apps Script

**Estado da plataforma em 2026**
- Motor V8 obrigatório: o Rhino foi descontinuado em 20 de fevereiro de 2025 e **parou de executar em 31 de janeiro de 2026**. [Absoluta: notas de versão https://developers.google.com/apps-script/release-notes]
- Consentimento OAuth granular (o usuário pode aprovar só parte dos escopos) desde 8 de janeiro de 2025 no editor; métodos `ScriptApp.requireScopes`, `requireAllScopes`, `getAuthorizationInfo`, `AuthorizationInfo.getAuthorizedScopes`. Execuções podem falhar no meio se um escopo não foi concedido. [Absoluta]
- Apps Script virou **serviço principal do Google Workspace** (22 e 23 de junho de 2026), com proteção de dados e suporte técnico padrão. [Absoluta]
- Painel do Gemini no editor do Apps Script (beta, 3 de agosto de 2026); serviço avançado Vertex AI (12 de janeiro de 2026); regiões de dados (14 de setembro de 2026, exige V8). [Absoluta]
- Limite de 200 versões por projeto. [Absoluta]
- `Spreadsheet.getSheetById()` existe desde dezembro de 2024. [Absoluta]
- Administradores podem impor lista de domínios permitidos para `UrlFetchApp` (agosto de 2024). [Absoluta]

**Cotas e limites (por usuário, renovam 24 horas após a primeira requisição)** — conta gratuita / conta Workspace [Absoluta: https://developers.google.com/apps-script/guides/services/quotas]
- Tempo por execução de script: 6 min / 6 min. Função personalizada: 30 s / 30 s. Acionador simples: 30 s (guia de acionadores).
- Tempo total de acionadores por dia: 90 min / 6 h.
- Destinatários de e-mail por dia (MailApp/GmailApp): 100 / 1 500 (2 000 dentro do domínio); 50 destinatários por mensagem; corpo 200 KB / 400 KB; anexos 25 MB e 250 por mensagem; `MailApp.getRemainingDailyQuota()`.
- Chamadas UrlFetch por dia: 20 000 / 100 000; resposta até 50 MB; URL até 2 KB; até 100 cabeçalhos de 8 KB.
- Planilhas criadas por dia: 250 / 3 200; arquivos convertidos: 2 000 / 4 000.
- Propriedades: 50 000 / 500 000 leituras e escritas por dia; 9 KB por valor; 500 KB por repositório.
- Acionadores: 20 por usuário por script. Execuções simultâneas: 30 por usuário, 1 000 por script.
- Contas em período de teste têm limites menores até pagar 100 dólares acumulados e passar 60 dias.

**Acionadores**
- Simples: `onOpen(e)`, `onEdit(e)`, `onSelectionChange(e)`, `onInstall(e)`, `doGet(e)`, `doPost(e)`. Restrições: só scripts vinculados ao arquivo; não rodam em modo leitura ou comentário; **edições feitas por script ou pela API não disparam onEdit**; não acessam serviços que exigem autorização (não mandam e-mail); só modificam o próprio arquivo; 30 segundos. `onSelectionChange` descarta eventos intermediários quando a seleção muda várias vezes em menos de 2 segundos. [Absoluta: https://developers.google.com/apps-script/guides/triggers]
- `onEdit` também **não dispara** quando o valor muda por recálculo de fórmula, por IMPORTRANGE, por envio de formulário ou por outro script. [Forte: consequência direta da regra oficial somada a relatos em fóruns de AppSheet e Glide]
- Objeto de evento de edição: `e.range`, `e.value`, `e.oldValue` (só se a edição foi de **uma** célula), `e.source`, `e.user`, `e.authMode`. [Absoluta: https://developers.google.com/apps-script/guides/triggers/events]
- Instaláveis: abrir, editar, **alterar** (`onChange`, com `e.changeType` igual a `EDIT, INSERT_ROW, INSERT_COLUMN, REMOVE_ROW, REMOVE_COLUMN, INSERT_GRID, REMOVE_GRID, FORMAT, OTHER`), envio de formulário, por tempo, agenda. **Sempre rodam com a conta de quem os criou** (o e-mail sai da conta do criador); um usuário não vê acionadores instalados por outro. [Absoluta: https://developers.google.com/apps-script/guides/triggers/installable]
- Por tempo: de minuto em minuto até mensal; `everyMinutes(n)` aceita só 1, 5, 10, 15 ou 30; `atHour(9)` roda num horário aleatório entre 9h e 10h, depois mantém. Complemento de editor: no máximo de hora em hora. [Absoluta]

**Funções personalizadas** (`/** @customfunction */`)
- Nome diferente de qualquer função nativa, sem terminar em sublinhado, declarado como `function NOME()`; maiúsculas indiferentes. [Absoluta: https://developers.google.com/apps-script/guides/sheets/functions]
- 30 segundos ou `#ERROR!` "Exceeded maximum execution time". [Absoluta]
- **Nunca pedem autorização**; só usam serviços sem dados pessoais: Cache, HTML (gera mas não exibe), JDBC, Language, Lock, Maps (calcula, não mostra), Properties (getUserProperties devolve as do dono), Spreadsheet **somente leitura e sem abrir outras planilhas**, URL Fetch, Utilities, XML. Escrever em outras células, mandar e-mail ou abrir outra planilha: usar menu. [Absoluta]
- Argumentos devem ser determinísticos: AGORA ou ALEATÓRIO como argumento deixam "Carregando…" para sempre. Só recalcula quando um argumento referenciado muda; usar `getValue` dentro dela não cria dependência. [Absoluta]
- Intervalo chega como matriz bidimensional; devolver matriz bidimensional faz espalhar. Cada célula com a função é uma chamada separada ao servidor: projete para receber o intervalo inteiro de uma vez. [Absoluta]
- Data na planilha vira objeto `Date` no script; fusos diferentes entre planilha e script deslocam horas. [Absoluta]

**Operações em lote** — leitura e escrita alternadas são lentas; leia tudo com um `getValues()`, processe em memória, escreva com um `setValues()`. `setValues` exige matriz com dimensões exatas do intervalo. `getRangeList(['A1:D4','F1:H4'])` aplica formatação a vários intervalos da **mesma aba** de uma vez (`setBackground`, `setFontColor`, `setBorder`, `insertCheckboxes`, `clear`…). [Absoluta: https://developers.google.com/apps-script/guides/support/best-practices e referência de RangeList]
- Serviço avançado Sheets (`Sheets.Spreadsheets.batchUpdate(pedido, id)`, `Sheets.Spreadsheets.Values.batchUpdate`) precisa ser ativado (Editor > Serviços > Google Sheets API, ou `appsscript.json`); usa os mesmos objetos da API pública; é o único caminho para Tabelas, gráfico de indicador e propriedades que o SpreadsheetApp não expõe. [Absoluta: https://developers.google.com/apps-script/advanced/sheets]
- Bibliotecas aumentam o tempo de início; evitar em interfaces HTML com muitas chamadas `google.script.run`. [Absoluta]

**Interface**: menus só em scripts vinculados, normalmente criados em `onOpen`; um menu por nome; `Ui.alert`, `Ui.prompt`; `HtmlService.createHtmlOutputFromFile('Pagina')` com `showModalDialog(html, título)`, `showModelessDialog`, `showSidebar(html)` (barra lateral não suspende o script do servidor); cliente chama o servidor com `google.script.run.withSuccessHandler(f).funcao()`. [Absoluta: https://developers.google.com/apps-script/guides/menus e https://developers.google.com/apps-script/guides/dialogs]

**PropertiesService, CacheService, LockService**
- Propriedades: `getScriptProperties()` (todos), `getUserProperties()`, `getDocumentProperties()`; 9 KB por valor. Guardar chaves de API aqui, nunca no código. [Absoluta]
- Cache: `CacheService.getScriptCache()`; chave até 250 caracteres; valor até 100 KB; até 1 000 itens; expiração de 1 a 21 600 segundos (6 horas). [Absoluta: https://developers.google.com/apps-script/reference/cache/cache]
- Trava: `LockService.getScriptLock()` (qualquer usuário), `getDocumentLock()`, `getUserLock()`; `waitLock(ms)` ou `tryLock(ms)`; liberar com `releaseLock()`. Essencial em `doPost` e em acionadores concorrentes. [Absoluta]

**Escopos e tela de "aplicativo não verificado"**
- Comentário `@OnlyCurrentDoc` restringe ao arquivo atual. Escopos explícitos em `appsscript.json` (`oauthScopes`). [Absoluta: https://developers.google.com/apps-script/guides/services/authorization]
- Projetos usados **dentro do mesmo domínio Workspace são isentos** de verificação; projetos com escopos sensíveis acessados por usuários de fora mostram a tela "aplicativo não verificado" (o usuário clica em Avançado > Acessar) e têm limite de usuários não verificados; verificar exige site em domínio verificado, política de privacidade e projeto padrão do Google Cloud. [Absoluta: https://developers.google.com/apps-script/guides/client-verification] Para o script construtor que o próprio usuário cola na própria planilha, a tela aparece em conta gratuita, mas o usuário autoriza a si mesmo. [Forte]

**UrlFetchApp e aplicativo da web (webhooks)**
- `UrlFetchApp.fetch(url, {method:'post', contentType:'application/json', payload: JSON.stringify(obj), headers:{Authorization:'Bearer ' + token}, muteHttpExceptions:true})`; `fetchAll` para paralelizar. [Absoluta para a assinatura geral; Forte para o padrão]
- Aplicativo da web: precisa de `doGet` ou `doPost` que devolva `HtmlOutput` ou `TextOutput`; executar "como eu" ou "como o usuário"; acesso "Qualquer pessoa" para receber webhooks; corpo em `e.postData.contents` (texto), tipo em `e.postData.type`, parâmetros em `e.parameter` e `e.parameters`; nomes `c` e `sid` são reservados. [Absoluta: https://developers.google.com/apps-script/guides/web]
- **Não há acesso aos cabeçalhos da requisição** (assinaturas HMAC enviadas em cabeçalho por plataformas de pagamento não podem ser verificadas); contorno: segredo na URL (`?token=...`) e, quando a plataforma manda o token também no corpo, conferir no corpo. [Forte: Stack Overflow 47634044 e 41357834, fóruns Zoom e Smartsheet]
- Não é possível escolher o código de status HTTP da resposta (sempre 200 depois do redirecionamento). [Forte]
- A URL `/exec` responde 302 para `script.googleusercontent.com`; o remetente precisa seguir o redirecionamento; ao testar com curl use `-L` e **não** use `-X POST` (senão vira 405). [Forte: Justin Poehnelt, desenvolvedor do Google, dev.to julho de 2025] Alguns remetentes (Telegram) rejeitam o 302; relato de que devolver `HtmlService.createHtmlOutput('OK')` em vez de `ContentService` resolve. [Fraca: um blog de fevereiro de 2026]
- Toda alteração de código exige **nova versão da implantação** (Implantar > Gerenciar implantações > editar > Nova versão), ou a URL continua servindo o código antigo. [Forte]
- Concorrência: até 30 execuções simultâneas por usuário; use `LockService` ao gravar. [Absoluta para o limite]

**E-mail**: `MailApp.sendEmail({to, subject, htmlBody, attachments})` (escopo só de envio) versus `GmailApp` (lê e escreve na caixa; escopo amplo). Para notificações, MailApp pede menos permissão. [Forte]


### 3.3 Apps Script

34. **Ler ou escrever célula a célula num laço.** Use um `getValues()` e um `setValues()`; agrupe formatação com `getRangeList`. [Absoluta]
35. **`setValues` com matriz de dimensão diferente do intervalo.** Erro "The number of rows in the data does not match". Calcule o intervalo a partir de `dados.length` e `dados[0].length`. [Forte]
36. **Contar com `onEdit` para alterações feitas por fórmula, IMPORTRANGE, formulário ou outro script.** Não dispara. Para formulário use acionador instalável de envio; para mudanças estruturais, `onChange`; para mudanças externas, acionador por tempo. [Absoluta/Forte]
37. **Mandar e-mail em `onEdit` simples.** Não tem autorização. Use acionador instalável de edição (que roda como o criador). [Absoluta]
38. **`e.oldValue` em colagem de várias células.** Só existe para edição de uma célula. [Absoluta]
39. **`everyMinutes(2)` ou `everyMinutes(45)`.** Só 1, 5, 10, 15, 30. [Absoluta]
40. **Esperar pontualidade de `atHour(9)`.** Roda em algum minuto entre 9h e 10h. [Absoluta]
41. **Criar acionador instalável sem checar duplicado.** Cada execução de "instalar" cria mais um; limite de 20 por usuário por script. Apague antes com `ScriptApp.getProjectTriggers()`. [Absoluta para o limite; Forte para o padrão]
42. **Tentar validar assinatura de webhook pelo cabeçalho em `doPost`.** Os cabeçalhos não chegam. Use segredo na URL ou no corpo. [Forte]
43. **Esquecer de criar nova versão da implantação após editar o `doPost`.** A URL continua servindo a versão antiga. [Forte]
44. **Testar webhook com `curl -X POST` sem `-L`.** Recebe 302 ou 405 e conclui que o script está quebrado. [Forte]
45. **Usar `var`/Rhino-only, `for each`, `Logger` como único depurador.** V8 é obrigatório desde janeiro de 2026; use `const`, `let`, funções de seta, `console.log`. [Absoluta]
46. **Criar Tabela (Tables) com SpreadsheetApp.** Não há classe; use `Sheets.Spreadsheets.batchUpdate({requests:[{addTable:{...}}]}, id)` com o serviço avançado ativado. [Absoluta]
47. **Gráfico de indicador com `Charts.ChartType.SCORECARD`.** Não existe no enum; use `addChart` com `scorecardChart` pela Sheets API. [Absoluta]
48. **Escrever chips de pessoa com `setValue('@nome')`.** Não cria chip; pela API use `chipRuns` com `personProperties.email`. Pelo SpreadsheetApp não encontrei método. [Absoluta para a API; Fraca para a ausência no SpreadsheetApp]
49. **Achar que a função personalizada recalcula sozinha quando os dados mudam** em intervalos lidos por `getRange` dentro dela. Só recalcula quando um argumento referenciado muda. [Absoluta]
50. **Ignorar a tela de "aplicativo não verificado".** Avise o usuário de conta gratuita que ela vai aparecer no primeiro uso (Avançado > Acessar projeto) e que, por consentimento granular, ele precisa marcar todos os escopos. [Absoluta + Forte]
51. **Guardar chave de API no código.** Use `PropertiesService.getScriptProperties()`. [Forte]
52. **Concorrência no `doPost`.** Sem `LockService`, dois webhooks simultâneos podem gravar na mesma linha (`appendRow` é mais seguro que calcular a última linha manualmente, mas a trava ainda é recomendada). [Forte]
53. **Usar fontes de baixa qualidade sobre "novidades"**: um artigo de maio de 2026 afirma que `getRangeList` é novo de abril de 2026 e que os escopos `spreadsheets` e `drive` foram descontinuados. Ambos falsos: `getRangeList` existe há anos (está na referência e no Sheet e Spreadsheet), e as notas de versão não registram descontinuação desses escopos. [Absoluta para a refutação]


## 4. Trechos de código Apps Script de referência

Convenções verificadas: todos os métodos abaixo foram conferidos na referência oficial do Apps Script baixada em 6 de outubro de 2026 (Range, Sheet, Spreadsheet, RangeList, DataValidationBuilder, ConditionalFormatRuleBuilder, Protection, EmbeddedChartBuilder, Banding, BandingTheme, ClockTriggerBuilder, Cache, LockService) e na referência da Sheets API (AddTableRequest, ScorecardChartSpec). Motor V8. Fórmulas gravadas por script usam **nomes em inglês e `;`** (achado 0.3 item 2). Os trechos não foram executados numa planilha viva nesta pesquisa: rodar e testar antes de entregar como definitivo.

### 4.1 Leitura e escrita em lote (o padrão base)

```javascript
function recalcularComissoes() {
  const sh = SpreadsheetApp.getActive().getSheetByName('Vendas');
  const ultima = sh.getLastRow();
  if (ultima < 2) return;
  // Uma leitura: colunas A:E a partir da linha 2
  const dados = sh.getRange(2, 1, ultima - 1, 5).getValues();
  // Processamento em memória
  const saida = dados.map(([data, vendedor, produto, qtd, valor]) => {
    const total = (Number(qtd) || 0) * (Number(valor) || 0);
    return [total, total * 0.05];
  });
  // Uma escrita: dimensões exatas (linhas = saida.length, colunas = 2)
  sh.getRange(2, 6, saida.length, 2).setValues(saida);
  // Formatação em lote de vários blocos da mesma aba
  sh.getRangeList(['F2:F', 'G2:G']).setFontColor('#202124');
  sh.getRange('F2:G').setNumberFormat('"R$" #,##0.00'); // padrão sempre em notação en_US
}
```

### 4.2 Menu personalizado, alerta e barra lateral

```javascript
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Automação')
    .addItem('Recalcular comissões', 'recalcularComissoes')
    .addItem('Abrir painel lateral', 'abrirPainel')
    .addSeparator()
    .addSubMenu(SpreadsheetApp.getUi().createMenu('Instalação')
      .addItem('Instalar rotina diária', 'instalarRotinaDiaria'))
    .addToUi();
}

function abrirPainel() {
  const html = HtmlService.createHtmlOutput(
    '<div style="font-family:Arial;padding:12px">' +
    '<input id="n" placeholder="Nome do cliente">' +
    '<button onclick="google.script.run.withSuccessHandler(()=>google.script.host.close()).cadastrar(document.getElementById(\'n\').value)">Salvar</button>' +
    '</div>').setTitle('Cadastro rápido');
  SpreadsheetApp.getUi().showSidebar(html);
}

function cadastrar(nome) {
  const lock = LockService.getDocumentLock();
  lock.waitLock(10000);
  try {
    SpreadsheetApp.getActive().getSheetByName('Clientes').appendRow([new Date(), nome]);
  } finally {
    lock.releaseLock();
  }
}
```

### 4.3 Formatação condicional (linha inteira, escala de cores, regra com fórmula)

```javascript
function aplicarFormatacaoCondicional() {
  const sh = SpreadsheetApp.getActive().getSheetByName('Tarefas');
  const corpo = sh.getRange('A2:F1000');
  const regras = [];
  // Linha inteira verde quando a coluna F = "Concluído" (referência à primeira linha do intervalo, coluna travada)
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$F2="Concluído"')
    .setBackground('#E6F4EA').setFontColor('#137333')
    .setRanges([corpo]).build());
  // Atrasada: prazo (coluna E) antes de hoje e não concluída. Fórmula em inglês com ";" (planilha pt-BR)
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=AND($E2<>"";$E2<TODAY();$F2<>"Concluído")')
    .setBackground('#FCE8E6').setFontColor('#C5221F').setBold(true)
    .setRanges([corpo]).build());
  // Escala de três cores na coluna de valor
  regras.push(SpreadsheetApp.newConditionalFormatRule()
    .setGradientMinpoint('#F8D7DA')
    .setGradientMidpointWithValue('#FFFFFF', SpreadsheetApp.InterpolationType.PERCENTILE, '50')
    .setGradientMaxpoint('#D4EDDA')
    .setRanges([sh.getRange('D2:D1000')]).build());
  sh.setConditionalFormatRules(regras); // substitui todas as regras da aba
}
```

Observação: `setConditionalFormatRules` substitui as regras existentes; para acrescentar, leia `sh.getConditionalFormatRules()`, concatene e grave. Regra que olha outra aba: `'=COUNTIF(INDIRECT("Bloqueados!A:A");$A2)>0'`.

### 4.4 Validação de dados (lista, lista vinda de intervalo, caixa de seleção, data, e-mail)

```javascript
function aplicarValidacoes() {
  const ss = SpreadsheetApp.getActive();
  const sh = ss.getSheetByName('Tarefas');
  const status = SpreadsheetApp.newDataValidation()
    .requireValueInList(['A fazer', 'Fazendo', 'Concluído'], true) // true = mostrar seta
    .setAllowInvalid(false)                                     // rejeita valor fora da lista
    .setHelpText('Escolha um status da lista')
    .build();
  sh.getRange('F2:F1000').setDataValidation(status);

  const responsaveis = SpreadsheetApp.newDataValidation()
    .requireValueInRange(ss.getRange('Listas!A2:A50'), true)
    .setAllowInvalid(false).build();
  sh.getRange('C2:C1000').setDataValidation(responsaveis);

  const prazo = SpreadsheetApp.newDataValidation()
    .requireDate().setAllowInvalid(false).setHelpText('Digite uma data válida').build();
  sh.getRange('E2:E1000').setDataValidation(prazo);

  sh.getRange('G2:G1000').insertCheckboxes(); // caixa de seleção VERDADEIRO/FALSO

  const email = SpreadsheetApp.newDataValidation().requireTextIsEmail().setAllowInvalid(false).build();
  ss.getSheetByName('Clientes').getRange('C2:C').setDataValidation(email);
}
```

Limite conhecido: estilo "chip" e "seleção múltipla" não têm método documentado no SpreadsheetApp; na Sheets API a lista aparece com `showCustomUi: true`. [Fraca para a ausência]

### 4.5 Proteção (intervalo com aviso, aba inteira com exceções)

```javascript
function protegerEstrutura() {
  const ss = SpreadsheetApp.getActive();
  // Cabeçalho: só aviso (qualquer editor pode confirmar e editar)
  ss.getSheetByName('Tarefas').getRange('A1:G1').protect()
    .setDescription('Cabeçalho').setWarningOnly(true);

  // Aba de cálculos: bloqueada, só o executor do script edita
  const prot = ss.getSheetByName('Cálculos').protect().setDescription('Cálculos travados');
  const eu = Session.getEffectiveUser();
  prot.addEditor(eu);
  prot.removeEditors(prot.getEditors());
  if (prot.canDomainEdit()) prot.setDomainEdit(false);
  // Exceção: a área de premissas continua editável por todos
  prot.setUnprotectedRanges([ss.getSheetByName('Cálculos').getRange('B2:B10')]);
}
```

### 4.6 Gráfico incorporado (colunas) e gráfico de indicador pela Sheets API

```javascript
function criarGraficoColunas() {
  const sh = SpreadsheetApp.getActive().getSheetByName('Painel');
  const grafico = sh.newChart()
    .setChartType(Charts.ChartType.COLUMN)
    .addRange(sh.getRange('A4:B16'))          // categoria + valor, com cabeçalho
    .setNumHeaders(1)
    .setPosition(2, 5, 0, 0)                   // linha 2, coluna E
    .setOption('title', 'Receita por mês')
    .setOption('legend', {position: 'none'})
    .setOption('colors', ['#1A73E8'])
    .build();
  sh.insertChart(grafico);
}

// Exige: Editor > Serviços > Google Sheets API (serviço avançado "Sheets")
function criarIndicador() {
  const ss = SpreadsheetApp.getActive();
  const sheetId = ss.getSheetByName('Painel').getSheetId();
  const req = {
    addChart: {
      chart: {
        spec: {
          title: 'Receita do mês',
          scorecardChart: {
            keyValueData:     {sourceRange: {sources: [{sheetId, startRowIndex: 1, endRowIndex: 2, startColumnIndex: 1, endColumnIndex: 2}]}},
            baselineValueData:{sourceRange: {sources: [{sheetId, startRowIndex: 1, endRowIndex: 2, startColumnIndex: 2, endColumnIndex: 3}]}},
            aggregateType: 'SUM',
            baselineValueFormat: {comparisonType: 'PERCENTAGE_DIFFERENCE'}
          }
        },
        position: {overlayPosition: {anchorCell: {sheetId, rowIndex: 0, columnIndex: 9}}}
      }
    }
  };
  Sheets.Spreadsheets.batchUpdate({requests: [req]}, ss.getId());
}
```

### 4.7 Cores alternadas, congelamento, larguras, cor de aba, grade

```javascript
function acabamentoVisual(nomeAba, colunas) {
  const sh = SpreadsheetApp.getActive().getSheetByName(nomeAba);
  sh.getBandings().forEach(b => b.remove()); // faixas não podem se sobrepor
  const area = sh.getRange(1, 1, Math.max(sh.getLastRow(), 2), colunas);
  const faixa = area.applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, true, false);
  faixa.setHeaderRowColor('#1F3A5F').setFirstRowColor('#FFFFFF').setSecondRowColor('#F3F6FA');
  sh.getRange(1, 1, 1, colunas).setFontColor('#FFFFFF').setFontWeight('bold');
  sh.setFrozenRows(1);
  sh.setFrozenColumns(1);
  sh.setColumnWidths(1, colunas, 140);
  sh.setTabColor('#1F3A5F');
  sh.setHiddenGridlines(true);
}
```

### 4.8 Acionador por tempo (instalação idempotente) e acionador de envio de formulário

```javascript
function instalarRotinaDiaria() {
  ScriptApp.getProjectTriggers()
    .filter(t => ['rotinaDiaria', 'aoEnviarFormulario'].includes(t.getHandlerFunction()))
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('rotinaDiaria').timeBased().everyDays(1).atHour(7).create(); // roda entre 7h e 8h
  ScriptApp.newTrigger('aoEnviarFormulario').forSpreadsheet(SpreadsheetApp.getActive()).onFormSubmit().create();
}

function rotinaDiaria() {
  const sh = SpreadsheetApp.getActive().getSheetByName('Tarefas');
  const dados = sh.getRange(2, 1, Math.max(sh.getLastRow() - 1, 1), 6).getValues();
  const hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  const atrasadas = dados.filter(r => r[4] instanceof Date && r[4] < hoje && r[5] !== 'Concluído');
  if (atrasadas.length && MailApp.getRemainingDailyQuota() > 0) {
    MailApp.sendEmail({
      to: Session.getEffectiveUser().getEmail(),
      subject: `${atrasadas.length} tarefa(s) atrasada(s)`,
      htmlBody: atrasadas.map(r => `• ${r[0]} (responsável: ${r[2]})`).join('<br>')
    });
  }
}

function aoEnviarFormulario(e) {
  // e.namedValues: {'Pergunta': ['resposta']}; e.values: lista na ordem da aba; e.range: linha gravada
  const nome = (e.namedValues['Nome'] || [''])[0];
  e.range.offset(0, e.range.getNumColumns(), 1, 1).setValue('Novo: ' + nome);
}
```

### 4.9 Aplicativo da web `doPost` para receber webhook (por exemplo plataforma de pagamento)

```javascript
// Implantar > Nova implantação > Aplicativo da web; Executar como: Eu; Quem pode acessar: Qualquer pessoa.
// Após qualquer edição: Gerenciar implantações > editar > Nova versão (senão a URL serve o código antigo).
// Guardar o segredo: Configurações do projeto > Propriedades do script > WEBHOOK_TOKEN
function doPost(e) {
  const segredo = PropertiesService.getScriptProperties().getProperty('WEBHOOK_TOKEN');
  // Cabeçalhos HTTP NÃO ficam disponíveis no Apps Script: validar por parâmetro na URL (?token=...) ou campo do corpo
  if (!e || !e.parameter || e.parameter.token !== segredo) {
    return ContentService.createTextOutput(JSON.stringify({ok: false})).setMimeType(ContentService.MimeType.JSON);
  }
  let corpo = {};
  try { corpo = JSON.parse(e.postData.contents); } catch (err) { corpo = {bruto: e.postData && e.postData.contents}; }

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sh = SpreadsheetApp.openById('ID_DA_PLANILHA').getSheetByName('Webhooks');
    const id = String(corpo.id || corpo.transaction_id || '');
    // Idempotência: não gravar o mesmo evento duas vezes (plataformas reenviam)
    const ids = sh.getLastRow() > 1 ? sh.getRange(2, 2, sh.getLastRow() - 1, 1).getValues().flat().map(String) : [];
    if (id && ids.includes(id)) {
      return ContentService.createTextOutput(JSON.stringify({ok: true, duplicado: true})).setMimeType(ContentService.MimeType.JSON);
    }
    sh.appendRow([new Date(), id, corpo.status || '', corpo.amount || corpo.valor || '', e.postData.contents]);
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput(JSON.stringify({ok: true})).setMimeType(ContentService.MimeType.JSON);
}
// Teste: curl -L -H "Content-Type: application/json" -d '{"id":"t1","status":"paid"}' "URL_EXEC?token=SEGREDO"
// (com -L e sem -X POST; a resposta passa por um redirecionamento 302)
```

Limitações a declarar ao usuário: não verifica assinatura enviada em cabeçalho; não escolhe código de status; até 30 execuções simultâneas por usuário; tempo máximo de 6 minutos; se a plataforma não segue redirecionamento 302, o Apps Script não serve como receptor direto (usar intermediário como uma função de nuvem, ou testar a variante `HtmlService.createHtmlOutput('OK')` relatada para o Telegram).

### 4.10 Puxar dados de uma interface externa com cache

```javascript
function atualizarCotacoes() {
  const cache = CacheService.getScriptCache();
  let json = cache.get('cotacoes');
  if (!json) {
    const resp = UrlFetchApp.fetch('https://api.exemplo.com/cotacoes', {
      method: 'get',
      headers: {Authorization: 'Bearer ' + PropertiesService.getScriptProperties().getProperty('API_KEY')},
      muteHttpExceptions: true
    });
    if (resp.getResponseCode() !== 200) throw new Error('Falha ' + resp.getResponseCode() + ': ' + resp.getContentText().slice(0, 200));
    json = resp.getContentText();
    if (json.length < 100000) cache.put('cotacoes', json, 1800); // até 100 KB por chave, até 21600 s
  }
  const linhas = JSON.parse(json).map(c => [c.codigo, Number(c.preco), new Date()]);
  const sh = SpreadsheetApp.getActive().getSheetByName('Cotações');
  sh.getRange(2, 1, sh.getMaxRows() - 1, 3).clearContent();
  if (linhas.length) sh.getRange(2, 1, linhas.length, 3).setValues(linhas);
}
```

### 4.11 Função personalizada que trabalha com o intervalo inteiro

```javascript
/**
 * Extrai o domínio de uma lista de e-mails.
 * @param {string|Array<Array<string>>} emails Célula ou intervalo.
 * @return Domínio(s).
 * @customfunction
 */
function DOMINIO(emails) {
  const f = v => (typeof v === 'string' && v.includes('@')) ? v.split('@')[1].toLowerCase() : '';
  return Array.isArray(emails) ? emails.map(l => l.map(f)) : f(emails);
}
// Uso na planilha: =DOMINIO(C2:C)  (uma chamada para a coluna inteira, não uma por célula)
```

### 4.12 Tabela (Tables) com tipos de coluna pela Sheets API

```javascript
// Requer o serviço avançado "Sheets" ativado
function criarTabelaTarefas() {
  const ss = SpreadsheetApp.getActive();
  const sheetId = ss.getSheetByName('Tarefas').getSheetId();
  Sheets.Spreadsheets.batchUpdate({requests: [{
    addTable: {table: {
      name: 'Tarefas',
      range: {sheetId, startRowIndex: 0, endRowIndex: 200, startColumnIndex: 0, endColumnIndex: 6},
      columnProperties: [
        {columnIndex: 0, columnName: 'Tarefa', columnType: 'TEXT'},
        {columnIndex: 1, columnName: 'Responsável', columnType: 'PEOPLE_CHIP'},
        {columnIndex: 2, columnName: 'Início', columnType: 'DATE'},
        {columnIndex: 3, columnName: 'Prazo', columnType: 'DATE'},
        {columnIndex: 4, columnName: 'Custo', columnType: 'CURRENCY'},
        {columnIndex: 5, columnName: 'Status', columnType: 'DROPDOWN',
          dataValidationRule: {condition: {type: 'ONE_OF_LIST', values: [
            {userEnteredValue: 'A fazer'}, {userEnteredValue: 'Fazendo'}, {userEnteredValue: 'Concluído'}]}}}
      ]
    }}
  }]}, ss.getId());
}
// Depois, em fórmulas: =SUM(Tarefas[Custo])  ou em português  =SOMA(Tarefas[Custo])
```

### 4.13 Script construtor que monta uma planilha inteira (padrão para a skill)

O usuário cria uma planilha em branco, abre Extensões > Apps Script, apaga o conteúdo, cola o script, salva, escolhe `construirPlanilha` e clica em Executar; autoriza (tela de aplicativo não verificado em conta gratuita: Avançado > Acessar; marcar todos os escopos); volta à planilha.

```javascript
/** Script construtor: Controle Financeiro Mensal (exemplo). Idempotente: pode rodar de novo. */
const CFG = {
  locale: 'pt_BR',
  fuso: 'America/Sao_Paulo',
  cores: {primaria: '#1F3A5F', texto: '#202124', fundoAlt: '#F3F6FA', positivo: '#137333', negativo: '#C5221F'},
  categorias: ['Receita', 'Moradia', 'Alimentação', 'Transporte', 'Lazer', 'Outros']
};

function construirPlanilha() {
  const ss = SpreadsheetApp.getActive();
  ss.setSpreadsheetLocale(CFG.locale);        // fixa a localidade: fórmulas abaixo usam ";"
  ss.setSpreadsheetTimeZone(CFG.fuso);
  ss.rename('Controle Financeiro');

  const listas = recriarAba_(ss, 'Listas', ['Categoria', 'Tipo']);
  const lanc   = recriarAba_(ss, 'Lançamentos', ['Data', 'Descrição', 'Categoria', 'Tipo', 'Valor', 'Mês']);
  const painel = recriarAba_(ss, 'Painel', []);

  // 1. Listas
  const cats = CFG.categorias.map(c => [c, c === 'Receita' ? 'Entrada' : 'Saída']);
  listas.getRange(2, 1, cats.length, 2).setValues(cats);

  // 2. Lançamentos: formatos, validações, fórmula de matriz no cabeçalho da coluna F
  lanc.getRange('A2:A').setNumberFormat('dd/mm/yyyy');
  lanc.getRange('E2:E').setNumberFormat('"R$" #,##0.00;[Red]-"R$" #,##0.00');
  lanc.getRange('A2:A1000').setDataValidation(SpreadsheetApp.newDataValidation().requireDate().setAllowInvalid(false).build());
  lanc.getRange('C2:C1000').setDataValidation(SpreadsheetApp.newDataValidation()
    .requireValueInRange(listas.getRange('A2:A50'), true).setAllowInvalid(false).build());
  lanc.getRange('E2:E1000').setDataValidation(SpreadsheetApp.newDataValidation()
    .requireNumberGreaterThanOrEqualTo(0).setAllowInvalid(false).setHelpText('Valor positivo').build());
  // Fórmulas gravadas com nomes em inglês e ";" (localidade pt_BR fixada acima)
  lanc.getRange('D1').setFormula('={"Tipo"; ARRAYFORMULA(IF(C2:C=""; ""; IFERROR(VLOOKUP(C2:C; Listas!A:B; 2; FALSE); "")))}');
  lanc.getRange('F1').setFormula('={"Mês"; ARRAYFORMULA(IF(A2:A=""; ""; TEXT(A2:A; "yyyy-mm")))}');
  lanc.getRange('D2:D').setFontColor('#5F6368');
  lanc.getRange('F2:F').setFontColor('#5F6368');

  // 3. Painel: mês de referência + indicadores + resumo por categoria
  painel.getRange('A1').setValue('Painel financeiro').setFontSize(16).setFontWeight('bold').setFontColor(CFG.cores.primaria);
  painel.getRange('A3:B3').setValues([['Mês de referência', '']]);
  painel.getRange('B3').setFormula('=TEXT(TODAY(); "yyyy-mm")').setBackground('#FFF8E1');
  const kpis = [
    // Nome de aba com acento ou espaço: sempre entre aspas simples na fórmula
    ['Entradas', `=SUMIFS('Lançamentos'!E:E; 'Lançamentos'!D:D; "Entrada"; 'Lançamentos'!F:F; $B$3)`],
    ['Saídas',   `=SUMIFS('Lançamentos'!E:E; 'Lançamentos'!D:D; "Saída"; 'Lançamentos'!F:F; $B$3)`],
    ['Saldo',    '=B5-B6']
  ];
  painel.getRange(5, 1, kpis.length, 1).setValues(kpis.map(k => [k[0]]));
  painel.getRange(5, 2, kpis.length, 1).setFormulas(kpis.map(k => [k[1]]));
  painel.getRange('B5:B7').setNumberFormat('"R$" #,##0.00').setFontWeight('bold');
  painel.getRange('A9').setValue('Gastos por categoria no mês').setFontWeight('bold');
  painel.getRange('A10').setFormula(
    `=QUERY('Lançamentos'!A1:F; "select C, sum(E) where D = 'Saída' and F = '"&$B$3&"' group by C order by sum(E) desc label C 'Categoria', sum(E) 'Total'"; 1)`);
  painel.getRange('B11:B30').setNumberFormat('"R$" #,##0.00');
  painel.getRange('D5').setFormula('=SPARKLINE(B5:B6; {"charttype"\\"bar"; "color1"\\"#137333"; "color2"\\"#C5221F"})');

  // 4. Formatação condicional do saldo
  const saldo = painel.getRange('B7');
  painel.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().whenNumberLessThan(0).setFontColor(CFG.cores.negativo).setRanges([saldo]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(0).setFontColor(CFG.cores.positivo).setRanges([saldo]).build()
  ]);

  // 5. Gráfico de pizza do resumo
  painel.getCharts().forEach(c => painel.removeChart(c));
  painel.insertChart(painel.newChart().setChartType(Charts.ChartType.PIE)
    .addRange(painel.getRange('A10:B20')).setNumHeaders(1)
    .setPosition(9, 4, 0, 0).setOption('title', 'Saídas por categoria').setOption('pieHole', 0.5).build());

  // 6. Acabamento visual e proteção
  [listas, lanc].forEach(sh => acabamento_(sh, sh.getLastColumn()));
  painel.setHiddenGridlines(true).setColumnWidth(1, 220).setColumnWidth(2, 140);
  painel.getRange('A1:B30').protect().setDescription('Painel calculado').setWarningOnly(true);
  ss.setActiveSheet(lanc);
  SpreadsheetApp.getUi().alert('Planilha montada. Comece a lançar na aba "Lançamentos".');
}

function recriarAba_(ss, nome, cabecalho) {
  let sh = ss.getSheetByName(nome);
  if (sh) { sh.clear(); sh.clearConditionalFormatRules(); sh.getBandings().forEach(b => b.remove());
            sh.getRange(1, 1, sh.getMaxRows(), sh.getMaxColumns()).clearDataValidations(); }
  else { sh = ss.insertSheet(nome); }
  if (cabecalho.length) sh.getRange(1, 1, 1, cabecalho.length).setValues([cabecalho]);
  // Remove a aba padrão vazia, se ainda existir
  ['Página1', 'Sheet1'].forEach(n => { const p = ss.getSheetByName(n); if (p && ss.getSheets().length > 1) ss.deleteSheet(p); });
  return sh;
}

function acabamento_(sh, colunas) {
  const area = sh.getRange(1, 1, Math.max(sh.getMaxRows(), 2), Math.max(colunas, 1));
  area.applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, true, false)
      .setHeaderRowColor(CFG.cores.primaria).setFirstRowColor('#FFFFFF').setSecondRowColor(CFG.cores.fundoAlt);
  sh.getRange(1, 1, 1, colunas).setFontColor('#FFFFFF').setFontWeight('bold');
  sh.setFrozenRows(1);
  sh.setColumnWidths(1, colunas, 140);
  sh.setTabColor(CFG.cores.primaria);
}
```

Pontos de atenção do construtor:
- `setSpreadsheetLocale('pt_BR')` no início garante que `;` e `\` sejam os separadores corretos para todas as fórmulas que o script grava. [Absoluta para o método; Forte para o efeito]
- Dentro de `setFormula` em JavaScript a barra invertida da matriz precisa ser escapada (`\\`). [Forte]
- O QUERY usa `Col`/letras conforme a origem: aqui é intervalo direto, então letras. [Forte]
- Nome de aba com acento ou espaço vai entre aspas simples (`'Lançamentos'!E:E`); em JavaScript, crases (template literal) evitam escapar aspas. [Forte]
- Para Tabelas reais ou gráfico de indicador, acrescentar as chamadas das seções 4.12 e 4.6 (serviço avançado Sheets).

---

