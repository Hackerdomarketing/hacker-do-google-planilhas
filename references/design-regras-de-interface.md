# Estudo: design de interface e facilidade de leitura de planilhas (foco em Google Planilhas)

Data da pesquisa: 6 de outubro de 2026.
Finalidade: base validada para uma skill de inteligência artificial que cria, remodela e redesenha **qualquer tipo de planilha no Google Planilhas**: planilhas operacionais de entrada de dados; controles (financeiro, estoque, clientes, tarefas); painéis de indicadores; relatórios para clientes; modelos de projeção. Três leitores simultâneos:

- **Dono do negócio**: precisa entender a situação em segundos.
- **Equipe operacional**: alimenta e usa diariamente (muitas vezes pelo celular).
- **Cliente leigo**: precisa confiar e entender sem treinamento.

Revisão de 6 de outubro de 2026 (segunda passagem): numeração dos princípios do ICAEW corrigida para a edição de 2024 (texto integral lido); conteúdo do SSRB recuperado por fonte acadêmica independente; regras de uso no celular adicionadas com documentação oficial; paleta recalculada (a cor de "atenção" foi rebaixada: não se distingue do laranja para daltônicos); divergência IBCS "azul = neutro" registrada; anatomia reescrita por tipo de planilha; exemplos generalizados para além de marketing.

---

## 0. Glossário de siglas e termos (todas as siglas usadas neste documento)

| Sigla ou termo | Significado |
|---|---|
| FAST Standard | Padrão de modelagem "Flexible, Appropriate, Structured, Transparent" (Flexível, Apropriado, Estruturado, Transparente), publicado pelo FAST Standard Organisation. Versão consultada: 02c, julho de 2019. |
| ICAEW | Institute of Chartered Accountants in England and Wales (Instituto dos Contadores Credenciados da Inglaterra e do País de Gales), autor dos "20 princípios para boa prática em planilhas". |
| SSRB | Spreadsheet Standards Review Board (Conselho de Revisão de Padrões de Planilhas), que mantém os "Best Practice Spreadsheet Modelling Standards" (Padrões de Modelagem de Planilhas de Melhor Prática), criados pela empresa australiana BPM Analytical Empowerment (primeira edição 2003; versão 4.1 em 2005; versão 6.0 em 2010). |
| Formato longo / dados arrumados ("tidy data") | Organização de Hadley Wickham (2014): cada variável é uma coluna, cada observação é uma linha, cada tipo de unidade observacional é uma tabela. |
| Razão dados-tinta ("data-ink ratio") | Conceito de Edward Tufte (The Visual Display of Quantitative Information, 1983): proporção da tinta de um gráfico que representa dados, dividida pela tinta total; quanto maior, melhor (dentro do razoável). |
| EuSpRIG | European Spreadsheet Risks Interest Group (Grupo Europeu de Interesse em Riscos de Planilhas). |
| IBCS | International Business Communication Standards (Padrões Internacionais de Comunicação Empresarial), versão 1.2. Regras organizadas na sigla SUCCESS: SAY (dizer a mensagem), UNIFY (unificar notação), CONDENSE (condensar), CHECK (verificar integridade visual), EXPRESS (expressar com o gráfico certo), SIMPLIFY (simplificar), STRUCTURE (estruturar). |
| AC, PY, PL, BU, FC (notação IBCS) | Actual (real), Previous Year (ano anterior), Plan (plano), Budget (orçamento), Forecast (previsão). Neste documento uso os nomes por extenso em português. |
| WCAG | Web Content Accessibility Guidelines (Diretrizes de Acessibilidade para Conteúdo Web), da W3C (World Wide Web Consortium, Consórcio da Rede Mundial). |
| Okabe-Ito | Paleta de 8 cores seguras para daltônicos criada por Masataka Okabe e Kei Ito (2008). |
| ColorBrewer | Conjunto de paletas de Cynthia Brewer e Mark Harrower (Universidade Estadual da Pensilvânia), com marcação de quais são seguras para daltônicos. |
| NN/g | Nielsen Norman Group, consultoria de pesquisa de usabilidade. |
| KPI | Key Performance Indicator (indicador-chave de desempenho). Neste texto: "indicador". |
| CPA, CPC, CPM, CTR, ROAS (aparecem só em exemplos de marketing) | Custo por aquisição; custo por clique; custo por mil impressões; taxa de cliques (cliques divididos por impressões); retorno sobre investimento em anúncios (receita dividida por investimento). |
| gid | "grid identifier", número único que o Google Planilhas dá a cada aba; aparece no endereço como `#gid=123456`. |
| ΔE (delta E) | Distância de cor perceptual no espaço CIELAB (espaço de cor da Comissão Internacional de Iluminação). Abaixo de aproximadamente 10 a 15, duas cores tendem a ser confundidas em uso prático. |

### Escala de certeza usada

- **Verdade Absoluta**: definição normativa, documentação oficial do fabricante ou cálculo matemático reproduzível feito nesta pesquisa.
- **Verdade Provável Forte**: várias fontes Ouro concordam, ou há evidência experimental replicada.
- **Verdade Provável Fraca**: uma fonte de autoridade ou opinião de especialista sem teste experimental; ou inferência razoável a partir de fontes fortes.
- **Verdade Popular sem Validação**: amplamente repetida, sem estudo ou norma que a sustente.
- **Indeterminado**: não foi possível verificar, ou as evidências se contradizem.

### Achado metodológico que governa todo o resto

Raymond Panko (Universidade do Havaí), em revisões publicadas pela EuSpRIG, mostra que: a taxa de erro por célula em estudos de laboratório é de aproximadamente 3,9% em média (14 estudos, 967 participantes) e de 1% a 2,5% em auditorias de campo; 94% de 85 planilhas operacionais inspecionadas tinham erros; revisão célula a célula por equipe de três pessoas pegou em média 83% dos erros contra 63% da revisão individual; e **"boas práticas de desenvolvimento" quase não têm validação experimental**. Consequência para a skill: as regras de design abaixo reduzem atrito e ambiguidade, mas nenhuma substitui verificações embutidas (aba de verificações) e revisão humana. Certeza: Verdade Provável Forte. Fontes: [Panko, "Spreadsheet Errors: What We Know" (arXiv 0802.3457)](https://arxiv.org/pdf/0802.3457); [Panko, "What We Don't Know About Spreadsheet Errors Today" (arXiv 1602.02601)](https://arxiv.org/pdf/1602.02601). Casos reais de prejuízo (JP Morgan 2013, Public Health England 2020/2021 com cerca de 16 mil casos de covid perdidos por limite de linhas, Reinhart-Rogoff 2013, Fannie Mae 2003 com ajuste de 1,2 bilhão de dólares): [EuSpRIG Horror Stories](https://eusprig.org/research-info/horror-stories/).

---

## PARTE 1. Regras operacionais numeradas por categoria

Formato de cada regra: **Regra** / Por quê / Como aplicar no Google Planilhas / Certeza / Fonte.

### Categoria A. Estrutura e modelagem (FAST, ICAEW, SSRB, EuSpRIG)

**A1. Separe entradas, cálculos e saídas em abas diferentes.**
- Por quê: cada tipo tem público e prioridade de design diferentes (o FAST fala em "motorista do modelo" e "mecânico do modelo"); misturar faz a aba ser ruim nos dois papéis.
- Como aplicar: abas de quatro classes (FAST 1.01-01): Fundação (entradas, premissas, listas), Cálculos ("motor"), Apresentação (painel, relatório) e Controle (verificações, índice, dicionário, histórico de versões). Nunca digite dados na aba de painel; nunca formate "bonito" a aba de cálculo (FAST 1.02-02: cálculo não precisa ser bonito).
- Certeza: Verdade Provável Forte (FAST, ICAEW 2024 princípio 9 "Structure workbooks with a clear flow of inputs, processes, and outputs", PwC, Operis e SSRB concordam; sem teste experimental de efeito).
- Fonte: [FAST Standard 02c, regras 1.01-01 e 1.02-02](https://www.stl-training.co.uk/download/forum/40296_FAST-Standard-02c-July-2019.pdf); [ICAEW, 20 princípios, edição 2024](https://www.icaew.com/technical/technology/excel-community/20-principles-for-good-spreadsheet-practice-2024-edition); [PwC Global Financial Modelling Guidelines](https://www.pwc.com.au/deals/assets/pwc-global-financial-modeling-guidelines-booklet-live.pdf).

**A2. Cada premissa aparece uma única vez; cada cálculo é feito uma única vez e depois apenas referenciado.**
- Por quê: duplicar cálculo cria versões divergentes da "verdade" quando uma é corrigida e a outra não.
- Como aplicar: metas, alíquotas, câmbio, benchmarks ficam na aba "Metas e premissas"; o painel só faz `=Cálculos!F12`, nunca recalcula. Se um número aparece em dois lugares, um deles deve ser vínculo simples.
- Certeza: Verdade Provável Forte.
- Fonte: FAST 1.01-07 "Calculate only once"; ICAEW 2024 princípio 15 "Refer to existing calculated results instead of reperforming the calculation" (recomenda LET e LAMBDA, disponíveis no Google Planilhas).

**A3. Nenhuma constante de negócio "chumbada" dentro de fórmula.**
- Por quê: o número fica invisível, não é atualizado e não é auditável. Panko registra erros de "hardwiring" (valores fixos digitados no lugar de fórmula) como classe frequente.
- Como aplicar: `=B5*Premissas!$C$3` em vez de `=B5*0,12`. Exceções permitidas pelo FAST 3.04-01: constantes universais (24 horas, 12 meses, 7 dias, 100, 1000 para mudar escala).
- Certeza: Verdade Provável Forte.
- Fonte: FAST 3.04-01; ICAEW 2024 princípio 14 "Avoid using fixed values within formulas".

**A4. Fórmula consistente ao longo da linha ou coluna (uma fórmula por linha/coluna).**
- Por quê: quebrar a consistência é a principal fonte de erro silencioso; o FAST chama de "um dos poucos princípios universalmente aceitos".
- Como aplicar: em tabelas de dados, todas as células de uma coluna calculada têm a mesma fórmula. No Google Planilhas, para colunas alimentadas por formulário ou conector, use uma única fórmula de matriz no cabeçalho (`=ARRAYFORMULA(...)` ou `=MAP(...)`) com nota "coluna calculada automaticamente, não editar". Se houver exceção temporária, marque a linha com fundo amarelo e o rótulo entre colchetes, como manda o FAST 3.02-02.
- Certeza: Verdade Provável Forte.
- Fonte: FAST 3.02-01 e 3.02-02; ICAEW 2024 princípio 12 "Keep formulas consistent across ranges" (cita fórmulas de matriz dinâmica como meio de impor consistência); [Operis, regra 2 de 10](https://www.operis.com/rule-2-of-10-consistency/).

**A5. Fórmulas curtas: "não maior que o polegar" e explicável em 24 segundos; nunca SE aninhado.**
- Por quê: o leitor e o revisor precisam entender a fórmula; fórmulas longas escondem erros.
- Como aplicar: quebre em colunas auxiliares nomeadas; troque SE aninhado por `IFS`/`SWITCH`, por tabela de consulta (`XLOOKUP`/`VLOOKUP` em uma aba de listas) ou por `INDEX`. Evite `INDIRECT` e `OFFSET` (FAST 4.01-03), exceto onde o Google Planilhas obriga (formatação condicional que lê outra aba).
- Certeza: Verdade Provável Fraca (regra de especialista; os limites "polegar" e "24 segundos" são heurísticos).
- Fonte: FAST 3.03-01, 3.03-02, 3.03-07, 4.01-03; ICAEW 2024 princípio 13 "Use the simplest features, functions, or formulas for the task" (etapas em várias células; quebras de linha dentro da fórmula).

**A6. Fluxo do cálculo: de cima para baixo e da esquerda para a direita; abas em ordem de fluxo, com exceção para entradas e resultados na frente.**
- Por quê: o olho e o rastreamento de precedentes seguem a ordem de leitura.
- Como aplicar: dentro de uma aba, um valor só depende de células acima ou à esquerda. Ordem de abas: ver Parte 3 (Início, Painel e Entradas na frente; motor e controle depois). FAST 1.02-01.1 permite agrupar abas de entrada e de resultados na frente.
- Certeza: Verdade Provável Forte.
- Fonte: FAST 2.01-04, 1.02-01 e 1.02-01.1.

**A7. Cada coluna tem um único propósito e um único tipo de dado.**
- Por quê: misturar tipos (número e texto, valor e observação) quebra soma, ordenação, filtro e gráfico.
- Como aplicar: uma informação por célula ("R$ 1.500 pago" vira duas colunas: Valor e Status). Use o recurso Tabelas do Google Planilhas (Formatar > Converter em tabela), que atribui tipo à coluna (número, data, lista suspensa, caixa de seleção) e sinaliza células fora do tipo.
- Certeza: Verdade Provável Forte.
- Fonte: FAST 2.01-01; [Broman e Woo, "Data Organization in Spreadsheets", The American Statistician, 2018](https://peerj.com/preprints/3183); [Google, Tabelas](https://support.google.com/docs/answer/14239833).

**A8. Dados de entrada em formato "longo" (uma linha por observação), nunca meses lado a lado.**
- Por quê: no formato "arrumado" (Hadley Wickham, "tidy data"), cada variável é uma coluna e cada observação uma linha. Meses como colunas são o problema número 1 listado por Wickham ("cabeçalhos de coluna são valores, não nomes de variável"): exigem nova coluna todo mês, quebram fórmulas, tabela dinâmica, filtro e gráfico.
- Como aplicar: aba de lançamentos com colunas Data | Item (produto, cliente, campanha) | Categoria | Quantidade | Valor (exemplo de vendas: Data | Produto | Vendedor | Quantidade | Valor; exemplo de marketing: Data | Campanha | Canal | Investimento | Cliques | Vendas). Visões com meses em colunas são produzidas por tabela dinâmica ou `QUERY ... PIVOT` em abas de apresentação.
- Certeza: Verdade Provável Forte.
- Fonte: [Wickham, "Tidy Data", Journal of Statistical Software, 2014](https://vita.had.co.nz/papers/tidy-data.pdf); Broman e Woo 2018 ("make it a rectangle"). Divergência com o FAST ver Parte 5.

**A9. Inclua verificações, controles e alertas desde o início, e mostre um alerta-mestre no topo do painel.**
- Por quê: a evidência de Panko é que o autor não enxerga os próprios erros; verificações automáticas tornam o erro visível ao leitor.
- Como aplicar: aba "Verificações" com testes do tipo "soma dos lançamentos = total do painel", "nenhuma data fora do período", "nenhum erro de fórmula": `=SUMPRODUCT(--ISERROR(Cálculos!A2:Z500))`. Uma célula-mestre `=IF(COUNTIF(Verificações!D:D;FALSE)=0;"Verificações: tudo certo";"Atenção: "&COUNTIF(Verificações!D:D;FALSE)&" verificação(ões) falhou")`, exibida na linha congelada do painel (FAST 2.03-05 manda o alerta-mestre ficar no painel congelado).
- Certeza: Verdade Provável Forte.
- Fonte: ICAEW 2024 princípio 17 "Build in checks, controls, and alerts from the outset" (resumo de verificações por aba e no nível do arquivo, com formatação condicional); FAST 2.03-05; PwC (células de verificação com cor distinta quando disparadas).

**A10. Proteja o que não deve ser editado; teste e revise com outra pessoa.**
- Por quê: Panko classifica proteção de células como "moderadamente eficaz" contra erros de digitação sobre fórmulas; inspeção em equipe pega cerca de 80% dos erros.
- Como aplicar: Dados > Proteger páginas e intervalos > proteger a aba inteira "exceto certas células" (as células de entrada). Para equipe interna, prefira "Mostrar um aviso" (não bloqueia, mas alerta); para cliente leigo com permissão de edição, "Restringir quem pode editar". Limitações oficiais: não é possível bloquear formatação e liberar entrada ao mesmo tempo; o proprietário sempre edita; proteção não é segurança (cópia, impressão e exportação continuam possíveis).
- Certeza: Verdade Absoluta (comportamento do produto) / Verdade Provável Forte (efeito sobre erros).
- Fonte: [Google, Proteger intervalos](https://support.google.com/docs/answer/1218656); ICAEW 2024 princípios 18 (teste com valores extremos e impossíveis; revisão por pares, porque a autorrevisão é enviesada) e 20 (proteger todas as fórmulas; proteção pode ser contornada por usuário competente); Panko 2008.

**A11. Documente dentro da planilha: aba "Início/Leia-me", legenda de cores, coluna de instruções nas entradas, unidade em toda linha.**
- Como aplicar: ICAEW 2024 princípio 7 (aba "Overview" ou "About" com responsável, finalidade, versão e convenções) e princípio 6 (projetar para quem tem conhecimento prévio limitado); FAST 2.05-05 (legenda de cores, abreviações e funções); FAST 2.04-02 (coluna dedicada de instruções/comentários nas abas de entrada); FAST 3.05-04 (designador de unidade em toda linha: "Investimento (R$)", "Taxa de conversão (%)").
- Certeza: Verdade Provável Forte.
- Fonte: FAST 02c; ICAEW.

**A12. Não use cor de fonte ou de fundo como dado.**
- Por quê: cor não é filtrável por fórmula, se perde em exportação, é invisível para leitor de tela e para daltônicos.
- Como aplicar: em vez de pintar a linha de amarelo para dizer "pendente", crie a coluna Status com lista suspensa; a cor vem depois, por formatação condicional baseada nessa coluna.
- Certeza: Verdade Provável Forte.
- Fonte: Broman e Woo 2018; [WCAG 2.1, critério 1.4.1 Uso de cor](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html).

**A13. Convenção de cores de fonte para células (verificada e com variações).**
- Achado verificado: **não existe uma convenção única**.
  - Convenção de bancos de investimento (difundida pelo Corporate Finance Institute e pela Training The Street): azul = valor digitado (entrada); preto = fórmula; verde = fórmula que referencia outra aba; vermelho = vínculo com arquivo externo. Fontes: [Corporate Finance Institute](https://corporatefinanceinstitute.com/resources/excel/study/cool-excel-spreadsheets); [Training The Street, "Formatting a Financial Model"](https://trainingthestreet.com/fmaamoc-article-2-formatting-a-financial-model/).
  - SSRB: separa "Padrão" (obrigatório) de "Convenção" (recomendada). É **padrão** que tipos diferentes de célula tenham aparência diferente e que a função de cada aba, de cada bloco e de cada célula seja visualmente identificável (fonte, cor, preenchimento); a **cor específica** da célula de entrada é apenas convenção. Fonte: [Grossman e Özlük, "Spreadsheets Grow Up", EuSpRIG 2010 (arXiv 1008.4174)](https://arxiv.org/pdf/1008.4174), que leu o SSRB versão 4.1.
  - ICAEW 2024 princípio 2: adotar convenções consistentes de formatação na organização, aplicadas por estilos e temas.
  - FAST 1.01-06: fonte **azul para importações** (vínculos que chegam de outra aba) e **vermelha para exportações** (linhas usadas em outra aba); o próprio FAST diz que a escolha da cor "não tem importância filosófica", o que importa é o protocolo compartilhado. Temporários: fundo amarelo e rótulo entre colchetes (FAST 3.02-02). Contrafluxos: sombreado cinza (FAST 2.01-05).
  - Operis: entradas com amarelo ou azul; PwC: entrada, fórmula, vínculo interno, vínculo externo, verificação, navegação e "em construção" cada um com estilo próprio, com legenda.
- Regra para a skill: para planilhas lidas por leigos, use **apenas dois estados visíveis**: (1) "Você preenche aqui" = fundo amarelo claro `#FFF2CC` + fonte azul `#1155CC` + borda fina cinza `#767676`; (2) "Calculado, não editar" = sem fundo, fonte grafite `#1F2937`. A distinção verde/vermelho de vínculos fica restrita às abas de cálculo, para quem mantém a planilha. Sempre publique a legenda na aba Início.
- Certeza: Verdade Popular sem Validação (nenhum estudo testou qual convenção reduz erro); consistência e legenda: Verdade Provável Forte.

**A14. Regras do SSRB que se somam às do FAST (conteúdo verificado por fonte independente).**
- (a) Uma aba de cálculo ou apresentação deve caber em **uma tela**; aba maior deve ser dividida em várias (o FAST não fixa isso para abas de cálculo). (b) Abas semelhantes agrupadas em "seções" abertas por uma aba de capa. (c) Proteger **todas** as células que não são de entrada. (d) Dado digitado uma vez e referenciado. (e) Uso intenso de intervalos nomeados com padrão de nome (o FAST, ao contrário, limita nomes a poucas variáveis globais). (f) Fórmula longa tolerada se cada função ficar em uma linha da barra de fórmulas (no Google: Ctrl+Enter dentro da fórmula insere quebra de linha). (g) Três visões do mesmo modelo: resumida, de impressão e expandida (no Google: agrupamento de linhas e colunas com +/−).
- Como aplicar: as regras (a), (c), (d) e (f) entram como padrão da skill; para (e), use nomes só para premissas globais (Dados > Intervalos nomeados), em linha com o FAST, porque nomes demais deixam as fórmulas longas.
- Certeza: Verdade Provável Fraca (o documento original não foi lido; o resumo acadêmico é de 2010, sobre a versão 4.1 de 2005; as três metodologias, segundo os autores, "compartilham muitas práticas").
- Fonte: [Grossman e Özlük 2010](https://arxiv.org/pdf/1008.4174).

**A15. Planilha certa para a tarefa certa.**
- ICAEW 2024 princípio 4: avalie se a planilha é a ferramenta adequada; texto vai para processador de texto, grandes volumes de registros vão para banco de dados, processos padronizados (contabilidade) vão para software dedicado. Para a skill: se a "planilha" é um formulário de cadastro com dezenas de usuários simultâneos, recomende Formulários Google alimentando uma aba de respostas (entrada controlada) e, acima de algumas centenas de milhares de linhas, banco de dados ou BigQuery com planilha conectada.
- Certeza: Verdade Provável Forte (norma profissional); limites numéricos: Verdade Provável Fraca.

**A16. Projetar para crescer sem intervenção manual.**
- ICAEW 2024 princípio 8: fórmulas devem continuar certas quando linhas novas entram no fim dos dados (intervalos abertos ou o recurso Tabelas). No Google: `=SUM(D2:D)` (intervalo aberto), referências de tabela `Tabela[Coluna]`, ou `ARRAYFORMULA` no cabeçalho; nunca `=SUM(D2:D187)` em base que cresce.
- Certeza: Verdade Provável Forte.

### Categoria B. Painéis de indicadores (Few, Tufte, IBCS, Knaflic)

**B1. Um painel cabe em uma tela, sem rolagem.**
- Definição de Stephen Few: "exibição visual das informações mais importantes necessárias para atingir um ou mais objetivos, consolidadas e organizadas em uma única tela para que possam ser monitoradas de relance". Exceder a tela é o erro número 1 da lista de 13 erros de Few.
- Como aplicar: desenhe a aba Painel para caber em 100% de zoom em um notebook de 1366 por 768 pixels (ainda comum no Brasil); detalhe vai para outras abas ligadas por link. Desligue linhas de grade (Ver > Mostrar > Linhas de grade). Esconda colunas à direita da área útil é aceitável (FAST 2.01-08.1 permite ocultar o que está fora da faixa útil).
- Certeza: Verdade Provável Forte (definição consolidada); o tamanho de tela de referência é Verdade Provável Fraca.
- Fonte: [Few, "Common Pitfalls in Dashboard Design"](https://www.perceptualedge.com/articles/Whitepapers/Common_Pitfalls.pdf).

**B2. Nenhum número sem contexto: todo indicador traz comparação (meta, período anterior ou ambos) e direção do que é "bom".**
- Por quê: erro número 2 de Few ("contexto inadequado"). Para o cliente leigo, "R$ 32,10" não diz nada; "R$ 32,10, 12% abaixo da meta de R$ 36,50" diz.
- Como aplicar: cartão de indicador com 4 linhas: rótulo; valor grande; comparação ("vs meta" e "vs mês anterior") com seta e cor de impacto; minigráfico de tendência (`SPARKLINE`). O gráfico "Visão geral" (scorecard) nativo do Google Planilhas mostra valor-chave e valor de referência com variação absoluta ou percentual.
- Certeza: Verdade Provável Forte (Few, IBCS EX 4 "Add comparisons", Knaflic).
- Fonte: Few 2006; [IBCS 1.2, EX 4](https://www.ibcs.com/wp-content/uploads/2026/06/IBCS_v1-2_2024-05-16.pdf); [Google, gráfico de visão geral](https://lido.app/tutorials/scorecard-charts-google-sheets).

**B3. Cor por impacto no negócio, não pelo sinal matemático.**
- Por quê: o IBCS 1.2 (regra UN 4.1, texto lido) colore variâncias por impacto no negócio: "impacto positivo verde, impacto negativo vermelho, impacto neutro azul; sem cor disponível, vermelho vira cinza-escuro, verde vira cinza-claro e azul vira cinza-médio; para leitores com deficiência de cor, troque verde por verde-azulado". Variação positiva sempre leva "+". Exemplos: custo subir é ruim; estoque parado subir é ruim; inadimplência cair é bom; despesa de marketing subir pode ser neutra. Colorir "subiu = verde" engana.
- Como aplicar: no dicionário de métricas, cada indicador tem o campo "Direção boa" (↑ melhor, ↓ melhor, neutro). A formatação condicional usa esse campo. Paleta padrão da skill: favorável `#005A8C` (azul), desfavorável `#B34700` (laranja-escuro), neutro `#6B7280` (cinza). **Atenção ao conflito com o IBCS**: no IBCS o azul significa "neutro"; se a organização já segue o IBCS, use o modo IBCS: favorável `#00704F` (verde-azulado), desfavorável `#B34700`, neutro `#005A8C`, sempre com sinal e seta. Nunca misture os dois modos no mesmo arquivo; a legenda da aba Início declara qual vale.
- Certeza: regra de impacto = Verdade Provável Forte (IBCS UN 4.1); paleta: Verdade Absoluta para os valores de contraste e simulação calculados (ver Parte 2); escolha do azul como favorável = Verdade Provável Fraca (decisão de acessibilidade desta pesquisa, apoiada em Okabe e Ito e em Few regra 8).
- Fonte: IBCS 1.2, UN 4.1 e UN 5.1.

**B4. Destaque só o que importa; cinza como padrão, cor só para destaque.**
- Por quê: se tudo é destacado, nada é (erro 10 de Few). Few: "use cores suaves e naturais para a maior parte da informação e cores fortes ou escuras para destacar o que requer atenção" (regra 5) e "use cores diferentes apenas quando corresponderem a diferenças de significado" (regra 4). Knaflic empurra eixos e rótulos para o fundo "pequenos e cinza para não competirem".
- Como aplicar: séries em cinza `#9CA3AF`/`#6B7280`, série em foco em `#0072B2`; no máximo uma cor de destaque por gráfico, além das cores de variação.
- Certeza: Verdade Provável Forte.
- Fonte: [Few, "Practical Rules for Using Color in Charts"](https://www.perceptualedge.com/articles/visual_business_intelligence/rules_for_using_color.pdf); [Knaflic, Storytelling with Data (blog)](https://www.storytellingwithdata.com/blog/2012/03/lessons-from-gmn); IBCS SI 2.2 "Avoid decorative colors".

**B5. Posição comunica importância: o mais importante no canto superior esquerdo.**
- Por quê: Few: "poucos aspectos do design visual destacam dados tão eficazmente quanto a localização"; o canto superior esquerdo é o lugar dos dados sempre importantes. Rastreamento ocular da NN/g confirma que as primeiras linhas e o lado esquerdo recebem mais fixações (padrão em F) em páginas de texto.
- Como aplicar: linha 1: título com mensagem + data da última atualização + alerta-mestre; linha de cartões com os 3 a 5 indicadores principais da esquerda para a direita por prioridade; abaixo, gráficos de tendência; por último, tabelas de detalhe.
- Certeza: Verdade Provável Forte para "topo e esquerda primeiro"; o padrão em Z para painéis é Verdade Popular sem Validação (ver C4).
- Fonte: [resenha de Information Dashboard Design (UXmatters)](https://uxmatters.com/mt/archives/2007/04/book-review-information-dashboard-design.php); [NN/g, padrão em F](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/).

**B6. Diga a mensagem primeiro: título que afirma, não que rotula.**
- Por quê: IBCS SA 3.2 "Say message first"; Knaflic: o título deve dizer o que o leitor deve concluir.
- Como aplicar: título gerado por fórmula: `="Custo por lead "&IF(C5<C6;"caiu ";"subiu ")&TEXT(ABS(C5/C6-1);"0%")&" em relação a "&TEXT(EDATE(HOJE;-1);"mmmm")`. Para o dono do negócio, a primeira frase do painel responde "está bom ou ruim?".
- Certeza: Verdade Provável Fraca (consenso de especialistas, sem teste isolado).
- Fonte: IBCS 1.2 SA 3.2.

**B7. Precisão adequada: no máximo 3 dígitos significativos em gráficos e 4 em tabelas; use mil/milhão.**
- Por quê: erro 3 de Few (precisão excessiva); IBCS SI 5.2: números com mais de três dígitos em gráficos e quatro em tabelas são difíceis de ler.
- Como aplicar: painel com "R$ 1,2 mi", "R$ 45,3 mil"; tabelas de detalhe com reais inteiros; centavos só em custos unitários (CPC, CPA). Formatos exatos na Parte 2.
- Certeza: Verdade Provável Forte.
- Fonte: Few 2006; IBCS SI 5.2 e UN 1.2.

**B8. Notação de cenário (IBCS) aplicada a gráficos de planilha.**
- Regra: real = preenchimento sólido escuro; ano anterior = sólido claro; plano/orçamento = apenas contorno (vazado); previsão = hachurado. Ordem de colunas em tabelas: ano anterior, real, plano. Tempo no eixo horizontal; categorias (canais, campanhas) no eixo vertical (barras horizontais).
- Como aplicar no Google Planilhas: real `#374151` sólido; ano anterior `#B8BEC6` sólido (ou `#8A9099` se precisar de contraste 3:1 contra o branco); meta como linha ou série com preenchimento transparente e borda `#374151` (Personalizar > Série > Opacidade de preenchimento 0%, cor da linha). Hachura não existe no editor de gráficos do Google: substitua a previsão por cor mais clara com rótulo "previsão".
- Certeza: Verdade Provável Forte como norma IBCS; a adaptação ao Google é Verdade Provável Fraca.
- Fonte: IBCS 1.2, UN 3.2, UN 3.3, UN 3.4, UN 4.1.

**B9. Elimine decoração: sem 3D, sombras, molduras, fundos coloridos, logotipos grandes, velocímetros, semáforos.**
- Fonte e certeza: Few erros 7, 11 e 12; Few regra de cor 9 ("evite efeitos visuais"); IBCS SI 1.1, SI 1.2 ("números e rótulos são mais fáceis de ler em preto sobre branco"), SI 2.1, EX 2.2 (substituir velocímetros), EX 2.5 (substituir semáforos, exceto para decisões sim/não). Verdade Provável Forte para 3D, sombras e velocímetros; para "minimalismo extremo" ver divergência na Parte 5.

**B10. Gráfico de bala (bullet graph) no lugar de velocímetro para "real versus meta".**
- Especificação de Few: barra do valor em preto, espessura cerca de 1/3 da altura; marcador da meta como traço perpendicular; faixas qualitativas ao fundo em tons de um único matiz (no máximo 5, idealmente 3; para 3 faixas: 40%, 25% e 10% de preto); escala começando em zero.
- Como aplicar no Google Planilhas: gráfico de barras com duas séries sobrepostas não é nativo; alternativa em célula: `=SPARKLINE({valor\meta};{"charttype"\"bar";"max"\faixa_maxima;"color1"\"#374151";"color2"\"#D1D5DB"})` (barra empilhada com valor e o que falta), mais a meta em texto ao lado.
- Certeza: Verdade Provável Forte (especificação publicada); a adaptação é Verdade Provável Fraca.
- Fonte: [Few, Bullet Graph Design Specification](https://www.perceptualedge.com/articles/misc/Bullet_Graph_Design_Spec.pdf).

**B11. Small multiples (pequenos múltiplos) com a mesma escala.**
- Por quê: Tufte e IBCS CO 5.1; IBCS CH 4.1 "use escala idêntica para a mesma unidade". Mais de 3 ou 4 linhas cruzadas viram "espaguete" (IBCS EX 2.4).
- Como aplicar: uma coluna de `SPARKLINE` por item (produto, filial, vendedor, campanha) com `ymin` e `ymax` fixos e iguais para todas (ver G2).
- Certeza: Verdade Provável Forte.
- Fonte: IBCS 1.2 CO 5.1, CH 4.1, EX 2.4.

**B11b. Razão dados-tinta (Tufte) aplicada à grade.**
- Regra: cada pixel de tinta que não representa dado precisa justificar sua existência: linhas de grade, bordas, fundos, rótulos repetidos, legendas que poderiam ser rótulos diretos, casas decimais inúteis.
- Como aplicar no Google Planilhas: Ver > Mostrar > desmarcar Linhas de grade nas abas de apresentação; no editor de gráfico, Personalizar > Linhas de grade e marcações > linhas principais `#E5E7EB` ou nenhuma; Legenda > "Nenhuma" quando houver rótulo direto; título do eixo removido se o título do gráfico já diz a unidade.
- Certeza: Verdade Provável Forte como princípio (Tufte, Few, IBCS SI); a versão extrema ("apagar tudo") é contestada (Parte 5).
- Fonte: Tufte, The Visual Display of Quantitative Information (1983); IBCS 1.2 SIMPLIFY.

**B12. Painel por audiência, não um painel para todos.**
- Por quê: FAST diz que cada classe de aba tem público diferente; IBCS SA 1.2 "Know target audience".
- Como aplicar: Painel do dono (3 a 5 indicadores de resultado: receita, margem, caixa, lucro, um indicador de risco como inadimplência ou ruptura de estoque); Relatório do cliente (os resultados que importam para ele, com explicações em linguagem simples e sem métricas internas); Painel operacional (métricas de execução por item: pedidos pendentes, prazos vencidos, giro de estoque, taxa de conversão por etapa; em marketing: CTR, CPC, CPM, frequência).
- Certeza: Verdade Provável Fraca (recomendação de especialistas, coerente com a teoria de carga cognitiva).

### Categoria C. Percepção e cognição aplicadas

**C1. Atributos pré-atentivos: use um único atributo para destacar.**
- Fato: tarefas feitas em menos de 200 a 250 milissegundos em telas com muitos elementos são consideradas pré-atentivas; atributos: matiz, luminosidade, tamanho, orientação, movimento, entre outros. Quando o alvo é definido pela **conjunção** de dois atributos (por exemplo, vermelho E negrito), a busca deixa de ser pré-atentiva e vira serial. A cor domina a forma.
- Como aplicar: para destacar um número fora da meta, mude só a cor (ou só o peso), nunca uma combinação que exija cruzar dois sinais. Não use cor para decorar, senão o destaque perde força.
- Certeza: Verdade Provável Forte.
- Fonte: [Healey e Enns, "Attention and Visual Memory in Visualization and Computer Graphics", IEEE Transactions on Visualization and Computer Graphics, 2012](https://www.csc2.ncsu.edu/faculty/healey/download/tvcg.11.pdf).

**C2. Ranking de precisão perceptual: posição numa escala comum > comprimento > ângulo > área > saturação de cor.**
- Como aplicar: comparações por barras alinhadas (posição/comprimento); evite pizza (ângulo/área) e escalas de cor quando o leitor precisa comparar valores exatos; escala de cor serve para achar padrões, não para ler valores.
- Certeza: Verdade Provável Forte (Cleveland e McGill 1984, replicado por Heer e Bostock 2010).
- Fonte: [notas de aula da Universidade da Colúmbia Britânica sobre percepção (Munzner)](https://www.cs.ubc.ca/~tmm/courses/533-07/slides/percep.pdf); [Universidade de Washington, CSE442](https://courses.cs.washington.edu/courses/cse442/25au/lectures/CSE442-Perception.pdf).

**C3. Lei de Hick: o tempo de decisão cresce com o número de opções.**
- Como aplicar: listas suspensas curtas (idealmente até 7 a 10 itens; acima disso, ordene alfabeticamente ou use lista dependente em dois níveis); menu da aba Início com no máximo 7 destinos agrupados; um único "próximo passo" destacado por aba de entrada.
- Certeza: a lei é Verdade Provável Forte (Hick 1952, Hyman 1953, para escolhas equiprováveis); os limites numéricos para planilhas são Verdade Popular sem Validação.
- Fonte: [Laws of UX, Lei de Hick](https://lawsofux.com/hicks-law/).

**C4. Padrões de leitura em F e em Z.**
- Fato: o padrão em F foi observado por rastreamento ocular da NN/g em 2006 e reconfirmado em 2017 para páginas com blocos de texto pouco formatados; a própria NN/g lista outros padrões (bolo em camadas, pontilhado, compromisso) e diz que o F aparece quando o design não guia o olhar. O padrão em Z para painéis não tem estudo de rastreamento equivalente encontrado nesta pesquisa.
- Como aplicar: rótulos com a palavra informativa no início ("Leads: 312", não "Total acumulado de leads gerados no mês: 312"); primeira linha e primeira coluna carregam o essencial.
- Certeza: F = Verdade Provável Forte para texto web; Z = Verdade Popular sem Validação.
- Fonte: [NN/g, F-Shaped Pattern](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/).

**C5. Carga cognitiva e memória de trabalho: 3 a 5 blocos por vez.**
- Fato: Cowan (2001) estima a capacidade da memória de trabalho em cerca de 4 blocos (mais ou menos 1), revisando o "7 mais ou menos 2" de Miller. A NN/g recomenda remover desordem visual, usar padrões familiares e transferir tarefas de memória para a interface.
- Como aplicar: 3 a 5 indicadores de manchete por painel; agrupe o resto em blocos rotulados (Gestalt de região comum); nunca obrigue o leitor a lembrar um número de outra aba para interpretar este (traga a meta para o lado do valor).
- Certeza: capacidade de memória = Verdade Provável Forte; "número ideal de indicadores por tela" = Verdade Provável Fraca (não há estudo que fixe o número; é inferência).
- Fonte: [Cowan, "The magical number 4 in short-term memory", Behavioral and Brain Sciences, 2001](https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf); [NN/g, Minimize Cognitive Load](https://www.nngroup.com/articles/minimize-cognitive-load/).

**C6. Gestalt em grades de células: proximidade, similaridade e região comum.**
- Fato: região comum (itens dentro de uma borda ou fundo) é percebida como grupo e **supera a proximidade**; a NN/g alerta contra bordas decorativas quando espaço em branco basta.
- Como aplicar: agrupe com espaço (coluna espaçadora estreita de 16 a 24 pixels, linha de altura extra) antes de usar borda; use fundo cinza muito claro `#F8F9FA` para delimitar um bloco (região comum) em vez de caixa com borda grossa; mesma cor e mesmo formato para o mesmo tipo de informação (similaridade).
- Certeza: Verdade Provável Forte.
- Fonte: [NN/g, Common Region](https://www.nngroup.com/articles/common-region/); Few (espaço em branco agrupa).

**C7. "Regra dos 5 segundos" é método de teste, não lei.**
- Fato: o teste de 5 segundos foi popularizado por Christine Perfetti em meados dos anos 2000 com base em experiência, sem validação rigorosa; estudo publicado na Smashing Magazine encontrou que 10 segundos funcionam melhor para interfaces complexas. Lindgaard (2006) mostrou que julgamentos estéticos de páginas se formam em cerca de 50 milissegundos e se correlacionam com avaliação após exposição longa.
- Como aplicar: critério de aceitação da skill: mostrar o painel por 5 a 10 segundos a alguém e perguntar "o mês está bom ou ruim? qual o principal problema?". Se não responder, o painel falhou.
- Certeza: utilidade como teste = Verdade Provável Fraca; "5 segundos" como limiar = Verdade Popular sem Validação.
- Fonte: [Smashing Magazine, Five-Second Testing](https://smashingmagazine.com/2023/12/five-second-testing-case-study); [Nature, sobre Lindgaard 2006](https://www.nature.com/news/2006/060109/full/news060109-13.html).

### Categoria D. Cores e acessibilidade

**D1. Contraste mínimo de texto: 4,5:1 (texto normal); 3:1 (texto grande: 18 pontos, ou 14 pontos em negrito).**
- Como aplicar: valide cada par texto/fundo com a fórmula de luminância relativa da W3C (a skill pode calcular). Valores calculados nesta pesquisa estão na Parte 2. Atenção: cinza `#6B7280` passa no branco (4,83) mas falha no cinza `#F3F4F6` (4,39).
- Certeza: Verdade Absoluta (norma).
- Fonte: [WCAG 2.1, 1.4.3 Contraste mínimo](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html).

**D2. Elementos gráficos necessários para entender (linhas de gráfico, barras, bordas que identificam campo de entrada) precisam de 3:1 contra as cores adjacentes; o arredondamento não é permitido (2,999 falha).**
- Consequência prática verificada: das cores Okabe-Ito sobre fundo branco, **laranja `#E69F00` (2,25), azul-céu `#56B4E9` (2,31) e amarelo `#F0E442` (1,32) falham 3:1** como linha fina; passam azul `#0072B2` (5,19), vermelhão `#D55E00` (3,87), verde-azulado `#009E73` (3,42) e roxo-avermelhado `#CC79A7` (3,06). A borda de célula de entrada precisa de cor como `#767676` (4,54 contra branco) para cumprir 3:1; o fundo amarelo `#FFF2CC` sozinho tem só 1,12:1 contra o branco.
- Certeza: Verdade Absoluta (norma + cálculo).
- Fonte: [WCAG 2.1, 1.4.11 Contraste não textual](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html).

**D3. Cor nunca é o único meio de transmitir informação.**
- Como aplicar: toda cor de status vem acompanhada de sinal (+/−), seta (▲▼), palavra ("acima da meta") ou ícone de texto. Em gráficos, rótulo direto na série em vez de legenda só por cor.
- Certeza: Verdade Absoluta (norma).
- Fonte: [WCAG 2.1, 1.4.1 Uso de cor](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html).

**D4. Daltonismo: cerca de 8% dos homens e 0,5% das mulheres (populações de origem europeia); a forma mais comum é a deuteranomalia (4,63% dos homens).**
- Variação: 1 em 12 homens caucasianos (8%), 1 em 20 asiáticos (5%), 1 em 25 africanos (4%) segundo Okabe e Ito. Tritanopia (azul-amarelo) é rara (cerca de 0,008%).
- Consequência: o eixo azul versus laranja é seguro para as formas comuns; vermelho versus verde não é.
- Prova calculada nesta pesquisa (simulação de Machado, Oliveira e Fernandes, 2009, severidade máxima): o par padrão do Google `#188038` (verde) e `#D93025` (vermelho) cai para ΔE 10,9 em protanopia e 26,5 em deuteranopia (quase indistinguíveis); o par recomendado `#005A8C` (azul) e `#B34700` (laranja-escuro) mantém ΔE 76,9 em protanopia, 92,2 em deuteranopia e 91,8 em tritanopia.
- Certeza: prevalência = Verdade Provável Forte; cálculo = Verdade Absoluta (reproduzível); limiar de confusão de ΔE = Verdade Provável Fraca.
- Fonte: [Okabe e Ito, Color Universal Design](https://jfly.uni-koeln.de/color/); [Colblindor, estatísticas](https://www.color-blindness.com/?p=143); Few regra 8 ("evite combinar vermelho e verde na mesma exibição"); IBCS UN 4.1.

**D5. Quantidade de cores: no máximo 1 cor de destaque + 2 cores semânticas (favorável/desfavorável) + tons de cinza por tela; categorias distintas no máximo 6 a 7.**
- Fato: leitores escolhem rapidamente entre até 7 cores de mesma luminância (Healey); ColorBrewer limita paletas qualitativas a 8 a 12 cores, sequenciais a 9, divergentes a 11.
- Certeza: o teto de 7 = Verdade Provável Forte; "1 + 2 + cinzas" = Verdade Provável Fraca (síntese de Few, IBCS e Knaflic).
- Fonte: Healey e Enns 2012; [documentação RColorBrewer](https://cran.ma.ic.ac.uk/web/packages/RColorBrewer/refman/RColorBrewer.html).

**D6. Escala sequencial de cor: um único matiz, do claro (valor baixo) ao escuro (valor alto); escala divergente só quando existe um ponto médio com significado (meta, zero).**
- Fonte: Few regra 6; ColorBrewer. Certeza: Verdade Provável Forte. Aplicação no Google em G4.

**D7. Fundo branco para dados; fundo colorido só em cabeçalhos e blocos.**
- IBCS SI 1.2: "números e rótulos são mais fáceis de ler em preto sobre branco". Few regra 1: mantenha o fundo consistente para que a mesma cor pareça a mesma.
- Cabeçalho de tabela escuro (`#1F3A5F` com texto branco, contraste 11,48) é aceitável e ajuda a separar cabeçalho do corpo (Schwabish regra 1), mas use em uma linha só; cabeçalhos escuros em todo bloco viram ruído.
- Certeza: Verdade Provável Forte para dados em branco; cabeçalho escuro = Verdade Provável Fraca (Few prefere cabeçalho em negrito com fio fino, sem fundo).

### Categoria E. Tipografia e formatação numérica

**E1. Números alinhados à direita; texto à esquerda; cabeçalho com o mesmo alinhamento da sua coluna; nunca centralizar números.**
- Fonte: Few (Show Me the Numbers); [Schwabish, "Ten Guidelines for Better Tables", Journal of Benefit-Cost Analysis, 2020](https://themockup.blog/posts/2020-09-04-10-table-rules-in-r/) (regras 3 e 4); IBCS SI 3.2 (alinhar à direita dispensa linhas verticais). Certeza: Verdade Provável Forte.

**E2. Separador de milhares sempre; casas decimais constantes dentro da mesma coluna.**
- Few: "3,50%, não 3,5%" na mesma coluna; vírgula/ponto a cada três dígitos. Certeza: Verdade Provável Forte.

**E3. Casas decimais por tipo de métrica (padrão recomendado).**
| Tipo | Painel (dono/cliente) | Tabela operacional |
|---|---|---|
| Moeda total (investimento, receita) | 0 casas, condensado (mil, mi) | 0 casas |
| Custo unitário (CPC, CPA, ticket) | 2 casas | 2 casas |
| CPM | 2 casas | 2 casas |
| Contagens (cliques, leads, vendas) | 0 casas, condensado acima de 10 mil | 0 casas |
| Porcentagem de taxa (CTR, conversão) | 1 casa | 2 casas para CTR, 1 para conversão |
| Variação percentual | 0 ou 1 casa com sinal | 1 casa com sinal |
| Multiplicador (ROAS) | 1 casa + "x" | 2 casas + "x" |
- Certeza: Verdade Provável Fraca (síntese de FAST 3.01-08 "faça os números parecerem o que são", Few, Schwabish regra 5 e IBCS SI 5.2; a tabela específica é recomendação desta pesquisa).

**E4. Números negativos: escolha um formato e use em todo o arquivo.**
- IBCS UN 1.2: os mais comuns são "-123" e "(123)"; use um só na organização; valores positivos não levam "+", exceto variações. Few e PwC preferem parênteses.
- Regra para a skill: para leigos, sinal de menos (o parêntese é convenção contábil que leigos não reconhecem); em variações, sinal explícito "+"/"−" e seta.
- Certeza: consistência = Verdade Provável Forte; escolha do sinal de menos para leigos = Verdade Provável Fraca.

**E5. Zero exibido como traço em relatórios (distingue zero de ausência e reduz ruído); célula vazia significa "sem dado", nunca zero.**
- Fonte: PwC ("formate zeros como traços"); Broman e Woo (não deixe significado implícito em células vazias). Certeza: Verdade Provável Fraca (PwC) / Verdade Provável Forte (não confundir vazio e zero).

**E6. Fonte com algarismos tabulares (todos os dígitos com a mesma largura) e de linha (mesma altura); não precisa ser monoespaçada.**
- Fato verificado nesta pesquisa (medição da largura de avanço dos dígitos 0 a 9 nos arquivos de fonte distribuídos pelo Google Fonts via Fontsource): **algarismos tabulares por padrão**: Roboto, Arimo (métrica idêntica à Arial, fonte padrão do Google Planilhas), Open Sans, Lato, Source Sans 3, IBM Plex Sans, Nunito, Roboto Mono. **Algarismos proporcionais por padrão (desalinham colunas de números)**: Inter, Montserrat, Poppins, Raleway, Work Sans. O Google Planilhas não permite ativar recursos OpenType (como algarismos tabulares) pela interface.
- Como aplicar: use Arial (padrão) ou Roboto em todas as abas; não use Montserrat, Poppins ou Inter em colunas numéricas, mesmo que a marca do cliente use essas fontes (podem ir em títulos). Fonte monoespaçada (Roboto Mono) só se precisar alinhar códigos; para números é desnecessária e gasta largura.
- Certeza: Verdade Absoluta (medição) para os arquivos testados; a necessidade de algarismos tabulares = Verdade Provável Forte.
- Fonte: [Guia de visualização de dados da União Europeia, fontes para números](https://data.europa.eu/apps/data-visualisation-guide/fonts-for-numbers); medição própria com fontTools.

**E7. Uma família tipográfica; negrito apenas para cabeçalhos, totais e o número-manchete; itálico evitado.**
- Fonte: Few (mesma fonte em toda a tabela; negrito com parcimônia; itálico reduz legibilidade); IBCS SI 2.3 ("guarde negrito e itálico para fazer distinções"). Certeza: Verdade Provável Forte.

**E8. Tamanhos: 10 pontos para dados (padrão do Google), 9 no mínimo absoluto; 11 a 12 para rótulos de cartão; 20 a 28 em negrito para o número-manchete; 14 a 18 para títulos.**
- Nota: a WCAG não define tamanho mínimo; IBCS CO 1.1 recomenda fontes pequenas (densidade), contra a tendência de cartões com números gigantes.
- Certeza: Verdade Provável Fraca (não há norma; é prática de especialistas).

**E9. Unidade no cabeçalho, não repetida em cada célula das tabelas densas.**
- Fonte: Schwabish regra 7 (remover repetição de unidade); FAST 3.05-04 e 3.05-09 (unidade em toda linha, no rótulo). Em cartões isolados do painel, inclua o símbolo ("R$ 1,2 mi").
- Certeza: Verdade Provável Forte.

### Categoria F. Navegação e usabilidade em planilhas com muitas abas

**F1. Aba Início (capa) com índice clicável.**
- Como aplicar: `=HYPERLINK("#gid=123456789";"Ir para o Painel")`, obtendo o número gid no endereço do navegador ao clicar na aba; ou Inserir > Link > "Páginas nesta planilha". Para intervalo: Inserir > Link > "Selecionar um intervalo de células" ou botão direito > "Ver mais ações da célula" > "Receber link para esta célula", que gera `#gid=...&range=A1`. O gid não muda ao renomear a aba; o link quebra se a aba for excluída. Coloque também um link "Voltar ao Início" na célula A1 de cada aba.
- Certeza: Verdade Provável Forte (documentação oficial cobre a interface; o uso de `#gid=` em `HYPERLINK` vem de fontes secundárias e é amplamente usado). Se a planilha é copiada inteira (Arquivo > Fazer uma cópia), a preservação dos gid é Verdade Provável Fraca: a skill deve gerar os links por script ou revalidar.
- Fonte: [Google, links em planilhas](https://support.google.com/docs/answer/45893); [The Bricks, link para aba específica](https://www.thebricks.com/resources/how-to-link-to-a-specific-tab-in-google-sheets); FAST 2.06-01 (forneça índice), FAST 1.01-05 (multiplique links de navegação).

**F2. Nomes de abas curtos, sem siglas, no imperativo ou substantivo claro, prefixados por ordem.**
- Exemplo: "0 Início", "1 Painel", "2 Relatório do cliente", "3 Lançamentos diários", "4 Metas e premissas", "5 Cálculos", "6 Dados importados", "7 Verificações", "8 Dicionário de métricas", "9 Histórico de alterações".
- Certeza: Verdade Provável Fraca (prática recomendada; o número inicial garante a ordem quando alguém reordena).

**F3. Cor de aba por classe funcional, explicada na legenda.**
- PwC: "cada aba deve ser colorida para diferenciar entradas, cálculos e saídas". Sugestão: Apresentação `#005A8C`, Entrada `#BF9000`, Cálculo `#6B7280`, Controle `#1F2937`. A cor da aba no Google aparece só como faixa fina; o nome deve carregar o significado sozinho (WCAG 1.4.1).
- Certeza: Verdade Provável Fraca.

**F4. Congele cabeçalhos e a coluna de rótulos; o alerta-mestre e a data de referência ficam na área congelada.**
- Como aplicar: Ver > Congelar > 1 linha (ou até a linha de cabeçalho) e 1 coluna. FAST 2.03-02 e 2.03-05.
- Certeza: Verdade Provável Forte.

**F5. Não esconda; agrupe.**
- FAST 2.01-08: "não esconda nada" (exceto colunas fora da faixa útil); PwC: "evite esconder linhas ou colunas; se necessário, agrupe e recolha". No Google: selecione linhas/colunas > botão direito > "Agrupar" (mostra o controle +/−, o leitor sabe que existe algo ali).
- Exceção para cliente leigo: ver divergência na Parte 5.
- Certeza: Verdade Provável Forte.

**F6. Validação de dados e listas suspensas em toda entrada categórica; rejeitar entrada inválida em dados críticos.**
- Como aplicar: Dados > Validação de dados > "Menu suspenso (de um intervalo)" apontando para a aba de listas; Opções avançadas > "Rejeitar a entrada" para campos que alimentam cálculos (canal, campanha, status) e "Mostrar um aviso" para campos livres; preencha o "texto de ajuda" ("Escolha o canal; se não existir, peça ao gestor"). Datas: critério "é uma data válida". Números: "maior ou igual a 0". Estilo "ícone/chip" para status.
- Certeza: Verdade Absoluta (recurso) / Verdade Provável Forte (redução de erros: Broman e Woo recomendam validação; Panko lista validação e redigitação como moderadamente eficazes).
- Fonte: [Google, validação de dados](https://support.google.com/docs/answer/186103); Broman e Woo 2018.

**F7. Células de entrada visualmente distintas, com três sinais redundantes.**
- Fundo `#FFF2CC` + fonte azul `#1155CC` (contraste 5,89) + borda `#767676`, e o cabeçalho da coluna diz "(preencher)". Três sinais porque cor sozinha falha em WCAG 1.4.1 e o fundo amarelo sozinho tem contraste 1,12 contra o branco.
- Certeza: Verdade Provável Forte (norma de acessibilidade + convenção FAST/PwC).

**F8. Estados vazios explícitos.**
- Regra: quando não há dados, o painel mostra "Sem lançamentos para outubro ainda" em cinza `#4B5563`, não zero, não "#DIV/0!", não célula em branco ambígua.
- Como aplicar: `=IF(COUNT(Lançamentos!D:D)=0;"Sem dados no período";SUM(...))` ou `=IF(B5=0;"–";C5/B5)` para divisões.
- Certeza: Verdade Provável Fraca (prática de design de interface; coerente com Few "contexto" e Broman e Woo).

**F9. Erros: trate o esperado, nunca esconda o inesperado.**
- Fato: `IFERROR` (SEERRO) mascara todos os tipos de erro, inclusive referências quebradas; a própria documentação do Google alerta.
- Como aplicar: para busca que pode não achar, use `IFNA` (SENÃODISP), que só captura "não encontrado"; para divisão, teste o denominador; reserve `IFERROR` para células de apresentação, **e** mantenha na aba Verificações a contagem de erros das abas de cálculo (A9). Mensagem amigável específica ("Campanha não cadastrada na aba Listas") em vez de vazio.
- Certeza: Verdade Absoluta (comportamento) / Verdade Provável Forte (risco, pela evidência de Panko de que erros invisíveis persistem).
- Fonte: [Google, IFERROR](https://support.google.com/docs/answer/3093304).

**F10. Dicionário de métricas e notas nas células.**
- Como aplicar: aba com colunas Métrica | Definição em linguagem simples | Fórmula | Fonte do dado | Frequência de atualização | Direção boa (↑/↓/neutro) | Responsável | Meta. No painel, Inserir > Nota no rótulo de cada indicador com a definição de uma linha (nota aparece ao passar o mouse; comentário é para conversa).
- Certeza: Verdade Provável Forte (Broman e Woo: dicionário de dados; FAST 2.05-02: o modelo deve explicar a si mesmo).

**F11. Data da última atualização visível no topo.**
- `="Dados até "&TEXT(MAX(Lançamentos!A:A);"dd/mm/yyyy")`. Gera confiança no cliente leigo e evita decisão com dado velho.
- Certeza: Verdade Provável Fraca (prática; coerente com IBCS UN 2.2, que pede período explícito no título).

**F12. Use o recurso Tabelas do Google para abas de entrada.**
- Converte o intervalo em tabela com tipo por coluna, listas suspensas, faixas alternadas, filtros por visualização e referências por nome (`=SUM(Lancamentos[Investimento])`), que se ajustam quando linhas entram.
- Certeza: Verdade Absoluta (recurso).
- Fonte: [Google, Tabelas](https://support.google.com/docs/answer/14239833).

**F13. Uso no celular (aplicativo Google Planilhas para Android e iPhone): o que funciona e o que quebra.**
| Recurso | No aplicativo | Consequência de design | Fonte e certeza |
|---|---|---|---|
| Botões (desenho ou imagem com script atribuído) | **Não executa**: "a execução do script só é disparada ao clicar na imagem ou desenho em um navegador; o script não executa se clicado no celular" | Não dependa de botões para a equipe que usa celular. Substitua por caixa de seleção ou lista suspensa + gatilho `onEdit` (funciona porque é edição de célula) | [Google Apps Script, menus e botões](https://developers.google.com/apps-script/guides/menus) — Verdade Absoluta |
| Menus personalizados e barras laterais de script | Não aparecem (dependem da interface web) | Toda ação crítica precisa de caminho alternativo por célula | Verdade Provável Forte (documentação descreve só a interface web; relatos de usuários concordam) |
| Gatilhos simples (`onEdit`) | Não rodam em modo somente leitura; limite de 30 segundos | Ação por caixa de seleção serve só para quem tem permissão de edição | [Google, gatilhos](https://developers.google.com/apps-script/guides/triggers) — Absoluta; execução a partir do aplicativo: Provável Forte (relatos convergentes) |
| Proteger páginas e intervalos | **Não é possível criar** no Android: "para proteger uma página ou intervalo, use o Google Planilhas em um computador" (as proteções criadas no computador continuam valendo) | Configure proteção no computador antes de entregar | [Google, proteger (Android)](https://support.google.com/docs/answer/1218656?co=GENIE.Platform%3DAndroid) — Absoluta |
| Visualizações de filtro | "Disponíveis apenas no computador"; filtros comuns funcionam | Não baseie a experiência do celular em visualizações de filtro; crie abas de visão por pessoa (`FILTER`/`QUERY`) | [Google, filtros (Android)](https://support.google.com/docs/answer/3540681?co=GENIE.Platform%3DAndroid) — Absoluta |
| Validação de dados e lista suspensa | Funciona, inclusive "Rejeitar a entrada" | Lista suspensa é o principal controle de qualidade no celular | [Google, validação (Android)](https://support.google.com/docs/answer/186103?co=GENIE.Platform%3DAndroid) — Absoluta |
| Caixas de seleção | Funcionam | Bom substituto de botão e de "Sim/Não" | [Google, caixas de seleção](https://support.google.com/docs/answer/7684717) — Absoluta |
| Formatação condicional | Cria e edita (cor única, escala de cor, fórmula personalizada) | Status por cor continua visível | [Google, formatação condicional (Android)](https://support.google.com/docs/answer/78413?co=GENIE.Platform%3DAndroid) — Absoluta |
| Gráficos | Cria e edita | Gráficos do painel aparecem, mas painéis largos exigem rolagem lateral | [Google, gráficos (Android)](https://support.google.com/docs/answer/63824?co=GENIE.Platform%3DAndroid) — Absoluta |
| Sheets canvas (painéis por linguagem natural, agosto de 2026) | Só na web, só com conta em inglês | Não usar para equipe de campo | [Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/08/use-google-sheets-canvas-to-visualize-data.html) — Absoluta |
| Links internos `#gid=` | Comportamento no aplicativo não documentado | Ofereça também a navegação pela lista de abas; teste no aparelho | Indeterminado |
- Regras de design para celular derivadas: (1) aba de entrada estreita: as colunas que a equipe preenche ficam **à esquerda**, nas primeiras 3 a 5 colunas, com a primeira coluna congelada; colunas calculadas à direita ou em outra aba; (2) uma aba "Lançar (celular)" por função, com poucas colunas, se a base principal for larga; (3) células de entrada com lista suspensa, caixa de seleção ou data, para evitar teclado; (4) para entrada de muitos campos no celular, prefira Formulários Google, que gravam numa aba de respostas (entrada com validação e sem risco de apagar fórmula); (5) painel para celular em coluna única (cartões empilhados verticalmente), não em grade larga. Certeza das regras derivadas: Verdade Provável Fraca (inferência a partir dos limites documentados).

### Categoria G. Visualizações em células e gráficos

**G1. `SPARKLINE`: tipos e opções (sintaxe oficial).**
- Tipos: `"line"` (padrão), `"bar"` (barra empilhada), `"column"`, `"winloss"` (ganho/perda).
- Opções: linha: `xmin`, `xmax`, `ymin`, `ymax`, `color`, `linewidth`; coluna e ganho/perda: `color`, `highcolor`, `lowcolor`, `firstcolor`, `lastcolor`, `negcolor`, `axis`, `axiscolor`, `ymin`, `ymax`; barra: `max`, `color1`, `color2`; comuns: `empty` ("zero"/"ignore"), `nan` ("convert"/"ignore"), `rtl`.
- Sintaxe no local Brasil (vírgula decimal): argumentos separados por ";" e, dentro de matriz literal, colunas separadas por "\" e linhas por ";". Exemplo de tendência: `=SPARKLINE(C2:N2;{"charttype"\"line";"color"\"#374151";"linewidth"\1,5;"ymin"\0;"ymax"\MAX($C$2:$N$30)})`.
- Ganho/perda (dias acima/abaixo da meta): `=SPARKLINE(ARRAYFORMULA(C2:N2-Metas!$B$2);{"charttype"\"winloss";"color"\"#005A8C";"negcolor"\"#B34700"})`.
- Certeza: Verdade Absoluta.
- Fonte: [Google, SPARKLINE](https://support.google.com/docs/answer/3093289); [Google, separador de matriz em locais com vírgula decimal](https://support.google.com/docs/answer/6208276).

**G2. Minigráficos comparáveis precisam de escala fixa e igual.**
- Por quê: sem `ymin`/`ymax`, cada minigráfico se autoescala e uma variação de 1% parece igual a uma de 80% (IBCS CH 4.1, CH 1.1).
- Como aplicar: sempre `"ymin"\0` (ou o mínimo global) e `"ymax"\MAX(intervalo inteiro)`.
- Certeza: Verdade Provável Forte.

**G3. Barras de dados com `REPT`.**
- `=REPT("█";ROUND(B2/MAX($B$2:$B$20)*20;0))` com fonte da coluna em cor `#9CA3AF` (ou `#0072B2` para a linha em foco), alinhada à esquerda. Mantenha escala comum (divisão pelo máximo da coluna) e o número ao lado. Alternativa: `SPARKLINE` tipo `"bar"` com `"max"` fixo.
- Certeza: Verdade Provável Fraca (técnica de praticantes; respeita o princípio de comprimento numa escala comum, que é Verdade Provável Forte).

**G4. Formatação condicional: cores com limiares de negócio, não mínimo/máximo do intervalo.**
- Fato: a escala de cor do Google usa por padrão mínimo e máximo do próprio intervalo; o pior valor sempre fica "vermelho" mesmo que todos estejam ótimos, e o resultado muda quando um único valor atípico entra. Regras são avaliadas na ordem listada; a primeira verdadeira vence. Referência a outra aba em fórmula personalizada exige `INDIRECT`.
- Como aplicar: na escala de cor, troque "Valor mínimo/máximo" por "Número" (meta, meta × 0,8) ou por percentil; prefira regras de cor única com fórmula personalizada `=$F2>INDIRECT("Metas!B3")`. Escala sequencial de um só matiz (branco `#FFFFFF` → `#9EC5E6` → `#005A8C`); divergente só com ponto médio = meta (laranja `#B34700` ← branco → azul `#005A8C`). Nunca a escala vermelho-amarelo-verde padrão.
- Certeza: comportamento = Verdade Absoluta; recomendação = Verdade Provável Forte (Few regra 6; IBCS CH).
- Fonte: [Google, formatação condicional](https://support.google.com/docs/answer/78413).

**G5. Ícones: o Google Planilhas não tem conjuntos de ícones na formatação condicional.**
- Alternativas: (a) formato de número com setas: `"▲ "0.0%;"▼ "0.0%;"● "0.0%` (a seção negativa exibe o valor sem sinal; a seta carrega o sinal); (b) coluna com fórmula `=IF(F2>=G2;"▲";"▼")` colorida por formatação condicional; (c) `IMAGE()` com ícones hospedados (frágil; evitar).
- Certeza: ausência do recurso = Verdade Provável Forte (duas fontes independentes); exibição sem sinal na seção negativa = Verdade Provável Fraca (comportamento herdado do Excel, testar).
- Fonte: [Tabgraf](https://tabgraf.com/blog/apply-conditional-formatting-icons-google-sheets); [Automate Excel](https://www.automateexcel.com/how-to/custom-icon-sets/).

**G6. Gráfico certo para cada pergunta.**
| Pergunta | Gráfico recomendado no Google Planilhas | Evitar |
|---|---|---|
| Como evoluiu no tempo? | Linha (muitos pontos) ou colunas (poucos períodos); tempo no eixo horizontal | Barras horizontais para tempo |
| Quem é maior? (produtos, filiais, vendedores, canais) | Barras horizontais ordenadas do maior para o menor | Pizza, colunas com rótulos inclinados |
| Real versus meta | Bala (ver B10) ou barras com marcador da meta; cartão "Visão geral" | Velocímetro (gráfico de medidor do Google), semáforo |
| Composição (parte do todo) | Barra empilhada 100% única, ou barras ordenadas com porcentagem | Pizza com mais de 3 fatias, rosca, 3D |
| Funil (etapas) | Barras horizontais alinhadas à esquerda, em ordem de etapa, com taxa de passagem entre etapas como rótulo | Funil desenhado por área, pirâmide |
| Relação entre duas métricas | Dispersão | Linha dupla com dois eixos verticais (engana) |
| Variação contra meta ou período | Barras de variação coloridas por impacto (IBCS) | Linhas sobrepostas sem a variação explícita |
- Certeza: Verdade Provável Forte (Few erro 5; IBCS EX 1, EX 2.1 a EX 2.5; Knaflic).
- Observação Google: não existe gráfico de funil nativo; a alternativa honesta é barra horizontal comum. O "funil centralizado" por barra empilhada com série invisível é possível, mas o IBCS EX 2.3 considera formas de funil enganosas quando a área não corresponde ao valor.

**G7. Por que pizza e 3D são evitados.**
- Pizza: o olho compara mal ângulo e área (Cleveland e McGill); permite só análise unidimensional (IBCS EX 2.1); Knaflic: "não use pizza". Exceção aceita: mostrar a ideia de "todo dividido" com 2 ou 3 partes e rótulos diretos.
- 3D: distorce comprimento e área, não acrescenta dado (Few regra 9; IBCS SI 2.1).
- Certeza: Verdade Provável Forte.
- Fonte: [Knaflic, "Death to pie charts"](https://www.storytellingwithdata.com/blog/2011/07/death-to-pie-charts); IBCS 1.2.

**G8. Eixo de valor começa em zero em barras e colunas.**
- IBCS CH 1.1 (exceção: dados indexados com pequenas variações em torno de 100%). Em linhas, eixo truncado é tolerado se indicado. Certeza: Verdade Provável Forte.

**G9. Rótulos de dados no lugar de linhas de grade e eixo, quando há poucos pontos; rótulos só para extremos e pontos importantes quando há muitos.**
- IBCS SI 3.1, SI 5.1, SI 5.3. No Google: Personalizar > Série > Rótulos de dados; Linhas de grade > cor `#E5E7EB` ou nenhuma. Certeza: Verdade Provável Forte.

**G10. Novidades de 2026 relevantes (registrar, não depender).**
- Fonte "Datatype" (disponível em "Mais fontes"): transforma texto como `{l:20,30,70,50}` em minigráfico de linha, `{b:...}` em barras, `{p:...}` em pizza; valores de 0 a 100, até 20 pontos. Útil em cartões; exige normalizar para 0 a 100 (Ben Collins, agosto de 2026).
- "Sheets canvas" (agosto de 2026): painéis interativos gerados por linguagem natural sobre a planilha, com leitura e escrita; disponível em edições Business Standard/Plus, Enterprise e assinaturas Google AI Pro/Ultra. Não substitui as abas de painel para clientes sem esse plano.
- Limite de células dobrado para 20 milhões (abril de 2026, programa beta).
- Certeza: Verdade Provável Forte (anúncios oficiais e autor reconhecido), mas a disponibilidade varia por conta.
- Fonte: [Ben Collins, Datatype](https://www.benlcollins.com/?p=21735); [Google Workspace Updates, Sheets canvas](https://workspaceupdates.googleblog.com/2026/08/use-google-sheets-canvas-to-visualize-data.html); [Google Workspace Updates, 20 milhões de células](https://workspaceupdates.googleblog.com/2026/04/faster-performance-and-doubled-cell-limits-in-Google-Sheets.html).

### Categoria H. Tabelas legíveis (Few, Schwabish)

**H1. Delimite linhas e colunas primeiro com espaço em branco, depois com faixas alternadas suaves, e só por último com fios finos.**
- Few: espaço em branco é o meio preferido; proporção de cerca de 1:1 entre a altura do texto e o espaço vertical entre linhas; faixas alternadas em cinza claro quando o espaço é limitado; grades completas fragmentam e distraem; fios só para separar cabeçalho e rodapé.
- Como aplicar: desligue linhas de grade nas abas de apresentação; Formatar > Cores alternadas com cabeçalho `#1F3A5F`/texto branco (ou sem fundo e negrito com borda inferior `#9CA3AF`) e faixa `#F8F9FA`; altura de linha 24 a 26 pixels para texto de 10 pontos.
- Certeza: Verdade Provável Forte.
- Fonte: [Few, Show Me the Numbers, capítulo 8](https://fenix.iseg.ulisboa.pt/downloadFile/1407508027555973/Few_2012_Chpt-8.pdf); Schwabish regras 1, 2, 6 e 9.

**H2. Ordem de colunas: rótulos categóricos à esquerda, números à direita, coluna calculada logo à direita das colunas de origem, comparáveis lado a lado; ordenação com significado (tempo cronológico; desempenho em ranking; alfabética só para consulta).**
- Fonte: Few cap. 8. Certeza: Verdade Provável Forte.

**H3. Destaque de valores atípicos e totais visualmente distintos (fundo sutil ou fio), totais à esquerda ou acima quando importam (FAST 3.01-07 coloca totais à esquerda, onde ficam visíveis).**
- Certeza: Verdade Provável Fraca (FAST e Few divergem na posição; ver Parte 5).

---

