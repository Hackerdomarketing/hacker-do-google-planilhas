/**
 * Script construtor: modelo da skill hacker-do-google-planilhas (exemplo: Controle Financeiro Mensal).
 *
 * Como usar (instrução para o usuário):
 *   1. Crie uma planilha em branco no Google Planilhas.
 *   2. Extensões > Apps Script. Apague o conteúdo, cole este script e salve.
 *   3. Escolha a função construirPlanilha e clique em Executar.
 *   4. Autorize. Em conta gratuita aparece "aplicativo não verificado": Avançado > Acessar o projeto,
 *      e marque todas as permissões pedidas.
 *   5. Volte para a planilha.
 *
 * Regras para adaptar este modelo a outro caso:
 *   - Fórmulas gravadas por script: nomes em INGLÊS e separador PONTO E VÍRGULA (a localidade é fixada
 *     em pt_BR no início). Em JavaScript, a barra invertida de matriz literal precisa ser escrita "\\".
 *   - Nome de aba com acento ou espaço entre aspas simples: 'Lançamentos'!A:A.
 *   - Leitura e escrita em lote (getValues/setValues), nunca célula a célula.
 *   - Idempotente: rodar de novo recria as abas sem duplicar regras.
 *   - Certeza: métodos conferidos na referência oficial; o script completo não foi executado numa
 *     planilha viva durante a construção da skill. Na primeira execução, conferir o resultado.
 */

const CFG = {
  locale: 'pt_BR',
  fuso: 'America/Sao_Paulo',
  // Paleta do sistema de design da skill (contraste e daltonismo conferidos)
  cores: {primaria: '#1F3A5F', texto: '#1F2937', fundoAlt: '#F8F9FA', positivo: '#005A8C', negativo: '#B34700', entradaFundo: '#FFF2CC', entradaFonte: '#1155CC'},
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
  painel.getRange('B3').setFormula('=TEXT(TODAY(); "yyyy-mm")').setBackground(CFG.cores.entradaFundo).setFontColor(CFG.cores.entradaFonte);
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
  painel.getRange('D5').setFormula('=SPARKLINE(B5:B6; {"charttype"\\"bar"; "color1"\\"#005A8C"; "color2"\\"#B34700"})');

  // 4. Formatação condicional do saldo
  const saldo = painel.getRange('B7');
  painel.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().whenNumberLessThan(0).setFontColor(CFG.cores.negativo).setRanges([saldo]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThan(0).setFontColor(CFG.cores.positivo).setRanges([saldo]).build()
  ]);

  // 5. Gráfico de barras do resumo (barras ordenadas leem melhor que pizza)
  painel.getCharts().forEach(c => painel.removeChart(c));
  painel.insertChart(painel.newChart().setChartType(Charts.ChartType.BAR)
    .addRange(painel.getRange('A10:B20')).setNumHeaders(1)
    .setPosition(9, 4, 0, 0).setOption('title', 'Saídas por categoria').setOption('legend', {position: 'none'}).setOption('colors', [CFG.cores.primaria]).build());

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
