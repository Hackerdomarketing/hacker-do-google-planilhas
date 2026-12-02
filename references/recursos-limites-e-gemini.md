# Recursos do Google Planilhas, limites, desempenho e Gemini

> Fonte: estudo de domínio da skill (6 de outubro de 2026), com certeza graduada em cada item: [Absoluta] fonte oficial; [Forte] três ou mais fontes convergentes; [Fraca] evidência parcial; [Popular] repetido sem validação; [Indeterminado] exige teste numa planilha viva.

### 1.4 Recursos estruturais e de interface

**Tabelas (maio de 2024 em diante)**
- Formatar > Converter em tabela (ou Inserir > Tabela, ou Inserir > Tabela pré-pronta). Tipos de coluna: Número (número, porcentagem, moeda), Texto, Data (data, data e hora, hora), Lista suspensa, Caixa de seleção, Chips (pessoas, arquivo, finanças, local, classificação) e Nenhum (misto). Valor fora do tipo gera **aviso**, não bloqueio. [Absoluta: https://support.google.com/docs/answer/14239833]
- Nome da tabela: não pode ser VERDADEIRO/FALSO, parecer referência, começar com número, passar de 255 caracteres nem ter caractere especial além de sublinhado; espaço vira sublinhado nas fórmulas ("Tabela 1" → `Tabela_1`). [Absoluta]
- Referências estruturadas: `=SOMA(Vendas[Valor])`; especificadores `[#ALL]`, `[#HEADERS]`, `[#TOTALS]`, `[#DATA]`; intervalo de colunas `Tabela2[[#ALL];[Coluna 1]:[Coluna 2]]`; atualizam ao adicionar ou remover linhas. As funções documentadas em português usam a forma `nome_da_tabela!coluna` em exemplos para BigQuery (planilhas conectadas). [Absoluta: https://workspaceupdates.googleblog.com/2024/11/table-reference-improvements-in-google-sheets.html]
- Menu da tabela: renomear, ajustar intervalo, cor do cabeçalho, linhas de grade, cores alternadas, visualização condensada, rodapé, reverter para dados não formatados, excluir. Visualizações: visualização de filtro e "agrupar por" com agregações (média, contagem, vazio, preenchido, máximo, mínimo, porcentagem vazia, porcentagem preenchida, porcentagem única, soma, únicos). Visualizações temporárias somem ao recarregar se não forem salvas. [Absoluta]
- Notificações condicionais na tabela (e-mail quando um campo muda): até 20 regras por planilha (setembro de 2025), só edições Workspace (Business Standard e Plus, Enterprise, Education Plus, Enterprise Essentials). [Absoluta: https://workspaceupdates.googleblog.com/2025/09/up-to-20-conditional-notifications-google-sheets.html]
- Por código: Sheets API `addTable`, `updateTable`, `deleteTable`; o tipo DROPDOWN exige `dataValidationRule` com condição `ONE_OF_LIST`; RATINGS_CHIP e BOOLEAN nascem com 0 e FALSO; enum completo de tipos: `DOUBLE, CURRENCY, PERCENT, DATE, TIME, DATE_TIME, TEXT, BOOLEAN, DROPDOWN, FILES_CHIP, PEOPLE_CHIP, FINANCE_CHIP, PLACE_CHIP, RATINGS_CHIP`. Para inserir linhas dentro da tabela use `InsertRangeRequest`/`InsertDimensionRequest`. [Absoluta: https://developers.google.com/workspace/sheets/api/guides/tables e referência do recurso sheets] **Não existe** classe Table no SpreadsheetApp. [Absoluta por ausência]
- Gemini sugere converter intervalos em tabela (agosto de 2024); colar texto livre, lista ou JSON mostra o botão "Converter em tabela" com Gemini (abril de 2026). [Absoluta]

**Listas suspensas, caixas de seleção e validação**
- Inserir > Lista suspensa, ou digitar `@` e escolher "Listas suspensas". Origem: itens digitados ou intervalo. "Permitir várias seleções" **só funciona no estilo chip** e não funciona no celular; espaços nas pontas dos itens impedem a seleção múltipla. [Absoluta: https://support.google.com/docs/answer/186103]
- Apps Script: `requireValueInList(valores, mostrarSeta)`, `requireValueInRange(intervalo, mostrarSeta)`, `requireCheckbox()`, `requireCheckbox(marcado, desmarcado)`, `requireNumberBetween`, `requireDate…`, `requireFormulaSatisfied`, `setAllowInvalid(false)` para rejeitar, `setHelpText`. Caixas: `range.insertCheckboxes()`. [Absoluta: referência de DataValidationBuilder e Range] Escolher estilo chip versus seta ou ativar seleção múltipla por Apps Script: não encontrei método. [Fraca, por ausência]
- Sheets API: `DataValidationRule { condition, inputMessage, strict, showCustomUi }`; `showCustomUi` verdadeiro mostra a seta da lista. [Absoluta]

**Chips inteligentes**
- Tipos: pessoas, arquivos, eventos de agenda, locais, finanças, avaliação, listas suspensas, e chips de dados de terceiros por complementos. [Absoluta: lista de tipos de coluna das tabelas e enum da API]
- Pela API só se **escrevem** chips de pessoa (e-mail) e chips de link rico para **arquivos do Drive**; a escrita usa `chipRuns` com `@` como marcador no texto; exige escopo de Drive. Ler chips: `fields=sheets.data.rowData.values(chipRuns)`. [Absoluta: https://developers.google.com/workspace/sheets/api/guides/chips]
- Converter dados em chips de pessoas por menu (fevereiro de 2025). [Absoluta: blog de fevereiro de 2025]

**Intervalos nomeados e protegidos**
- Intervalos nomeados: Dados > Intervalos nomeados; por código `ss.setNamedRange('Nome', range)`. [Absoluta]
- Proteção: Dados > Proteger páginas e intervalos; modo "mostrar aviso" (`setWarningOnly(true)`) ou restringir editores (`removeEditors`, `addEditor`, `setDomainEdit(false)`). O dono e o executor do script sempre podem editar; proteção não é segurança contra leitura. [Absoluta para métodos: referência de Protection]

**Formatação condicional**
- Fórmula personalizada só referencia a mesma aba; **outra aba exige INDIRECT** (`=CONT.SE(INDIRECT("Cadastro!A:A");$A2)>0`). [Absoluta: https://support.google.com/docs/answer/78413]
- A fórmula é escrita para a primeira célula do intervalo e se desloca relativamente; trave colunas com `$`. Linha inteira: `=$B2="Sim"`. [Absoluta]
- Escalas de cor (gradiente) com mínimo, ponto médio e máximo. Por código: `setGradientMinpoint`, `setGradientMidpointWithValue`, `setGradientMaxpoint`. [Absoluta]
- Desempenho: aplicar formatação condicional em planilhas com mais de 1 milhão de células ficou até 60% mais rápido em abril de 2026. Muitas regras em intervalos grandes ainda pesam. [Absoluta para o ganho: https://workspaceupdates.googleblog.com/2026/04/faster-performance-and-doubled-cell-limits-in-Google-Sheets.html ; Popular para "muitas regras pesam"]
- Limite máximo de regras por aba: não encontrei número oficial. [Indeterminado]

**Cores alternadas (bandas)** — Formatar > Cores alternadas; uma faixa por intervalo, não pode sobrepor outra faixa; por código `range.applyRowBanding(SpreadsheetApp.BandingTheme.X, mostrarCabeçalho, mostrarRodapé)` com temas `LIGHT_GREY, CYAN, GREEN, YELLOW, ORANGE, BLUE, TEAL, GREY, BROWN, LIGHT_GREEN, INDIGO, PINK`; ajuste com `setHeaderRowColor`, `setFirstRowColor`, `setSecondRowColor`, `setFooterRowColor`. Tabelas trazem suas próprias cores alternadas. [Absoluta para métodos e temas; Forte para "não pode sobrepor"]

**Filtros, visualizações de filtro, segmentações**
- Filtro comum afeta todos; visualização de filtro é pessoal e pode ser salva e compartilhada por link. [Forte]
- Segmentação de dados (Dados > Adicionar uma segmentação): uma por coluna; aplica-se a **todos os gráficos e tabelas dinâmicas da mesma aba que usam o mesmo conjunto de dados**; **não afeta fórmulas**. [Absoluta: https://support.google.com/docs/answer/9245556] Por código: `sheet.insertSlicer(range, linha, coluna)`. [Absoluta]

**Tabelas dinâmicas**
- Campo calculado: fórmula com nomes de campo, por exemplo `=sum(Preço)/counta(Produto)`; nomes com espaço vão entre aspas simples; em setembro de 2026 ganhou editor dedicado com validação em tempo real. [Absoluta para a fórmula: https://support.google.com/docs/answer/1272900 ; Fraca para o editor dedicado: Softprom, setembro de 2026]
- Agrupamento: manual, por regra numérica (intervalo) e por data/hora (botão direito > Criar grupo de datas da tabela dinâmica). Desde agosto de 2026 os campos agrupados ficam salvos na barra lateral para reutilizar; desde setembro de 2026 dá para arrastar e reordenar manualmente linhas e colunas, e a ordem é preservada ao importar e exportar Excel. [Absoluta: posts de 25 de agosto e 22 de setembro de 2026]
- Filtro por condição aceita valor, referência (`=Página1!A1`) ou nome de campo. [Absoluta]

**Gráficos**
- Tipos oficiais: linha, combinado, área (empilhada, 100%, degraus), coluna (empilhada, 100%), barra (empilhada, 100%), pizza (rosca), dispersão (bolhas), histograma, ações (máxima-mínima-fechamento e abertura-máxima-mínima-fechamento), organograma, mapa de árvore, geográfico, cascata, radar, medidor, linha do tempo anotada e tabela. [Absoluta: https://support.google.com/docs/answer/190718]
- **Gráfico de indicador (scorecard)** existe no editor e na API (`scorecardChart`, com valor-chave, valor de referência e variação absoluta ou percentual), embora não apareça na página de tipos. [Forte: especificação da Sheets API, InfoInspired, Lido, The Bricks]
- **Gráfico de funil nativo não existe**; contorno: barras empilhadas com uma série invisível de deslocamento `(máximo - valor)/2`. [Forte: SpreadsheetPoint, InfoInspired, The Bricks; busca por ausência na lista oficial]
- Combinado: em julho de 2026 ganhou tipos "Coluna agrupada - Linha", "Coluna agrupada - Linha no eixo secundário" e "Combinado personalizado", e o eixo secundário passa a ser preservado ao importar Excel. Dispersão com várias séries X independentes desde julho de 2026. [Absoluta: posts de 20 e 29 de julho de 2026]
- Fontes personalizadas do Google Fonts em gráficos (setembro de 2026). [Fraca: Softprom]
- Gemini gera gráficos editáveis (junho de 2025). [Absoluta]
- Apps Script: `sheet.newChart()` com `Charts.ChartType` (`AREA, BAR, BUBBLE, CANDLESTICK, COLUMN, COMBO, GAUGE, GEO, HISTOGRAM, RADAR, LINE, ORG, PIE, SCATTER, SPARKLINE, STEPPED_AREA, TABLE, TIMELINE, TREEMAP, WATERFALL`), `addRange`, `setPosition(linha, coluna, deslocX, deslocY)`, `setOption`, `setNumHeaders`, `setMergeStrategy`. **Não há SCORECARD no enum do Apps Script**: use `addChart` da Sheets API. [Absoluta: https://developers.google.com/apps-script/reference/charts/chart-type]

**Outros recursos de interface**
- Caixas de seleção: Inserir > Caixa de seleção; valores personalizados possíveis. [Absoluta]
- Agrupamento de linhas e colunas: por código `range.shiftRowGroupDepth(1)`. [Absoluta]
- Congelar: `sheet.setFrozenRows(n)`, `setFrozenColumns(n)`. [Absoluta]
- Imagem na célula (Inserir > Imagem > Imagem na célula) versus imagem sobre as células; por código `SpreadsheetApp.newCellImage()` e `sheet.insertImage(...)`; `getUrl()` de imagens foi descontinuado em dezembro de 2024 (a URL de origem não é mais acessível). [Absoluta: notas de versão do Apps Script]
- Botões: desenho ou imagem com "Atribuir script" (nome da função); não funciona no aplicativo de celular. [Absoluta para atribuir: https://developers.google.com/apps-script/guides/menus ; Forte para "não funciona no celular"]
- Visualização de linha do tempo (Inserir > Linha do tempo): exige ao menos uma coluna de data; só planos pagos Business e Enterprise. [Fraca: Computerworld]
- Notas versus comentários, histórico de versões, versões nomeadas: não pesquisados nesta rodada. [Indeterminado — ver lacunas]
- Formulários Google ligados à planilha: gravam numa aba de respostas; acionador instalável "ao enviar formulário" com `e.namedValues` e `e.values`. [Absoluta: https://developers.google.com/apps-script/guides/triggers/events]

### 1.5 Gemini no Google Planilhas (estado em outubro de 2026)

- **Construir e editar planilhas inteiras** por linguagem natural (painel lateral "Build", entrada também via "Ajude-me a organizar"): cria abas, tabelas estilizadas, fórmulas, tabelas dinâmicas e gráficos, apresenta plano para aprovação; 70,48% de sucesso no conjunto SpreadsheetBench. Lançado em 22 de abril de 2026 só em inglês nos Estados Unidos; em 18 de junho de 2026 expandido para 28 idiomas, incluindo português. [Absoluta: https://workspaceupdates.googleblog.com/2026/04/build-and-edit-complex-spreadsheets-with-Gemini-in-Google-Sheets.html , https://workspaceupdates.googleblog.com/2026/06/expanded-language-support-for-gemini-in-sheets.html , https://support.google.com/docs/answer/16959434]
- Edição em várias etapas num único pedido (listas suspensas, colunas com fórmula, caixas, congelar, formatação condicional, tabelas dinâmicas, filtros) desde outubro de 2025; análise de várias tabelas na mesma aba e geração de fórmulas com XLOOKUP entre tabelas. [Absoluta: posts de 16 e 20 de outubro de 2025]
- **Preencher com Gemini** (arrastar ou selecionar vazio) desde abril de 2026, porta de entrada da função AI. [Absoluta]
- **Corrigir erros de fórmula com um clique** desde 22 de junho de 2026. [Absoluta]
- Gemini no aplicativo Android do Planilhas (setembro de 2026). [Fraca: Softprom]
- Limites de uso por usuário passaram a valer depois de 15 de julho de 2026. [Absoluta]
- Planos: Business Standard e Plus, Enterprise Standard e Plus, Google AI Pro e Ultra, Google AI Pro for Education, AI Expanded Access. [Absoluta]
- Implicação para a skill: quando o usuário tem Gemini, a skill pode entregar o "prompt para o Gemini" como alternativa de aplicação; mas a fidelidade a um projeto detalhado é menor do que um script construtor.

### 1.6 Limites e desempenho

- **Células**: 10 milhões por planilha (somando todas as abas) era o limite clássico; em 22 de abril de 2026 abriu-se beta de **20 milhões**; a página oficial "Arquivos que você pode armazenar no Drive" já diz "até 20 milhões de células ou 100 MB". Ver contradição C1. [Absoluta para as duas afirmações oficiais: https://workspaceupdates.googleblog.com/2026/04/faster-performance-and-doubled-cell-limits-in-Google-Sheets.html e https://support.google.com/drive/answer/37603]
- **Colunas**: 18 278 (coluna ZZZ). Não encontrei o número na página oficial atual. [Forte pela comunidade: Carly junho de 2026, Zapier, SpreadsheetPoint]
- Célula com mais de 50 000 caracteres é removida na conversão de Excel. [Absoluta]
- Planilhas conectadas (BigQuery): até 200 mil linhas em tabelas dinâmicas e até 500 mil linhas ou 5 milhões de células em extrações; desde novembro de 2025 dá para importar CSV de qualquer tamanho direto para o BigQuery pelo próprio Planilhas. [Absoluta]
- **Recálculo**: Arquivo > Configurações > Cálculo: "Ao alterar", "Ao alterar e a cada minuto", "Ao alterar e a cada hora" (enum do Apps Script `RecalculationInterval.ON_CHANGE`, `MINUTE`, `HOUR`; `ss.setRecalculationInterval`). **Modo de cálculo manual** desde 21 de setembro de 2026: só editores, não existe no aplicativo de celular, mostra faixa de aviso; botão "Calcular". [Absoluta: https://support.google.com/docs/answer/58515 e https://workspaceupdates.googleblog.com/2026/09/new-manual-calculation-setting-in-Google-Sheets.html]
- Cálculo iterativo (referências circulares controladas) existe na mesma tela. [Popular]
- **Funções voláteis oficialmente citadas**: HOJE, AGORA, ALEATÓRIO, ALEATÓRIOENTRE (e RANDARRAY na página de IMAGE). INDIRETO e DESLOC **não** são citados como voláteis pelo Google (são voláteis no Excel). [Absoluta para a lista citada; Indeterminado para o comportamento de INDIRETO e DESLOC no motor do Google]
- **Boas práticas oficiais**: referenciar dados na mesma planilha em vez de IMPORTRANGE; **usar intervalos fechados (`A1:B6`) em vez de abertos (`A:B`) em funções pesadas**, porque o Planilhas lê todas as linhas do intervalo aberto; referenciar AGORA/HOJE uma única vez em célula absoluta; evitar cadeias longas de referência (A3 depende de A2 que depende de A1) usando referência absoluta à origem. [Absoluta: https://support.google.com/docs/answer/12159115]
- **Mito parcial**: muitos tutoriais ainda dizem que coluna aberta "não importa mais". A documentação oficial atual diz que importa. [Absoluta]
- ARRAYFORMULA numa célula versus fórmula copiada em mil linhas: uma fórmula de matriz é geralmente mais leve para manter e não quebra com inserção de linhas; para lógica com ramificação por linha, BYROW é mais legível porém mais lento (medição informal: cerca de 0,8 s contra 1,3 s em modelo de 3 000 linhas). [Fraca: ModelMonkey — fonte com sinais de texto gerado por inteligência artificial; ver C12]
- QUERY versus FILTER: QUERY agrega e agrupa num só passo; FILTER é mais simples e preserva tipos mistos. Desempenho comparado: sem medição confiável encontrada. [Indeterminado]
- Diagnóstico de lentidão: barra de progresso verde no topo, contar fórmulas de importação, intervalos abertos, voláteis, formatação condicional em intervalos enormes, funções personalizadas por célula (cada uma é uma chamada ao servidor), e usar o novo modo manual para isolar. [Forte, composto de fontes oficiais desta seção]
- **Sheets API**: 300 leituras e 300 escritas por minuto por projeto, 60 por minuto por usuário por projeto; sem limite diário; requisição que passe de 180 segundos expira; carga recomendada até 2 MB; erro 429 exige recuo exponencial. [Absoluta: https://developers.google.com/workspace/sheets/api/limits]


### 1.8 Ferramentas de conexão e inteligência artificial externa

- **Servidor MCP do Google Planilhas** (Programa de Prévia para Desenvolvedores do Google Workspace): `serverUrl` `https://sheetsmcp.googleapis.com/mcp/v1`; ativar `sheets.googleapis.com` e `sheetsmcp.googleapis.com` num projeto do Google Cloud; OAuth com escopos `spreadsheets`, `spreadsheets.readonly`, `drive.file`, `drive.readonly`; ferramentas para ler valores e metadados, atualizar valores, **definir fórmulas**, inserir linhas e colunas e executar `batchUpdate` estrutural; documentado para Claude.ai e Claude Desktop em planos Pro, Max, Team e Enterprise (retorno `https://claude.ai/api/mcp/auth_callback`). [Absoluta: https://developers.google.com/workspace/sheets/api/guides/configure-mcp-server]
- Conector Google Drive (como o disponível neste ambiente): `create_file` envia conteúdo e, por padrão, converte para o tipo Google (um .xlsx vira Planilha Google). [Absoluta para este ambiente: descrição da ferramenta]
- Looker Studio, Connected Sheets com Looker (Apps Script desde setembro de 2024), previsão com BigQuery ML TimesFM (fevereiro de 2026), detecção de anomalias em planilhas conectadas (maio de 2026). [Absoluta para a existência via posts oficiais; detalhes não pesquisados]

