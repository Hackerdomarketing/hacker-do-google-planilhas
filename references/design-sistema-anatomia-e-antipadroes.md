# Sistema de design, anatomia por tipo de planilha, antipadrões e divergências

> Fonte: estudo de domínio da skill (6 de outubro de 2026), com certeza graduada em cada item: [Absoluta] fonte oficial; [Forte] três ou mais fontes convergentes; [Fraca] evidência parcial; [Popular] repetido sem validação; [Indeterminado] exige teste numa planilha viva.

## PARTE 2. Sistema de design recomendado para planilhas

Todos os contrastes abaixo foram calculados nesta pesquisa com a fórmula de luminância relativa da WCAG 2.x; as simulações de daltonismo usam as matrizes de Machado, Oliveira e Fernandes (2009) em severidade máxima. Script reproduzível mantido no rascunho da sessão.

### 2.1 Paleta (códigos hexadecimais validados)

**Texto e neutros**
| Função | Hexadecimal | Contraste sobre branco | Contraste sobre `#F3F4F6` | Uso |
|---|---|---|---|---|
| Texto principal | `#1F2937` | 14,68 | 13,34 | Números, rótulos, títulos |
| Texto secundário | `#4B5563` | 7,56 | 6,87 | Subtítulos, notas, estados vazios |
| Texto terciário | `#6B7280` | 4,83 | 4,39 (falha) | Só sobre branco: fontes, rodapés |
| Cinza de série de fundo | `#9CA3AF` | 2,54 | — | Barras e linhas de contexto (não texto; abaixo de 3:1, então sempre com rótulo) |
| Cinza de série de contexto com contraste | `#8A9099` | 3,22 | — | Ano anterior, séries de comparação que precisam ser lidas sozinhas |
| Fio divisório | `#D1D5DB` | 1,47 | — | Bordas decorativas finas (não carregam informação) |
| Grade de gráfico | `#E5E7EB` | 1,24 | — | Linhas de grade quando indispensáveis |
| Fundo de página | `#FFFFFF` | — | — | Todas as abas de dados |
| Faixa alternada / bloco | `#F8F9FA` | texto `#1F2937`: 13,93 | — | Zebra e região comum |
| Fundo de tela do painel (opcional) | `#F3F4F6` | — | — | Só com cartões brancos por cima e texto `#4B5563` ou mais escuro |

**Cabeçalhos**
| Função | Hexadecimal | Texto branco sobre ele |
|---|---|---|
| Cabeçalho de tabela (padrão) | `#1F3A5F` (marinho) | 11,48 |
| Cabeçalho alternativo neutro | `#374151` (grafite) | 10,31 |
| Faixa de título de seção (clara) | `#E8EEF5` | texto `#1F2937`: 12,57 |

**Semântica de desempenho (seguras para daltonismo)**
| Função | Hexadecimal | Contraste sobre branco | Fundo claro correspondente | Texto `#1F2937` sobre o fundo |
|---|---|---|---|---|
| Favorável / acima da meta | `#005A8C` (azul) | 7,39 | `#E1EEF8` | 12,43 (e o próprio azul 6,26) |
| Desfavorável / abaixo da meta | `#B34700` (laranja-escuro) | 5,50 | `#FDE7D4` | 12,27 (e o próprio laranja 4,60) |
| Neutro / sem meta | `#6B7280` | 4,83 | `#F3F4F6` | 13,34 |
| Atenção (faixa intermediária, se indispensável) | `#8A6100` (âmbar escuro) — **só com símbolo** | 5,54 | `#FFF2CC` | 13,16 |
| Variante verde-azulada (cliente exige "verde") | `#00704F` | 6,12 | `#E6F4EA` | 12,93 |

Distâncias perceptuais simuladas do par favorável/desfavorável `#005A8C` × `#B34700`: protanopia ΔE 76,9; deuteranopia ΔE 92,2; tritanopia ΔE 91,8 (excelente). Par `#00704F` × `#B34700`: protanopia 30,5; deuteranopia 46,7 (aceitável, exige seta/sinal). Par padrão do Google `#188038` × `#D93025`: protanopia 10,9 (reprovado). Os fundos claros `#E1EEF8` × `#FDE7D4` ficam com ΔE 17 a 20 sob simulação: distinguíveis, mas fracos; por isso status por fundo sempre leva texto ou seta.

**Achado da segunda passagem sobre o terceiro estado ("atenção")**: o âmbar `#8A6100` contra o laranja `#B34700` cai para ΔE 4,8 em protanopia e 4,2 em deuteranopia, ou seja, **indistinguível** para a maioria dos daltônicos. Foram testados 11 candidatos (roxos, vinhos, marrons, âmbares, cinzas): nenhum ficou acima de ΔE 20 contra o azul e contra o laranja ao mesmo tempo nas três simulações. Conclusão: com azul e laranja já ocupados, **não existe um terceiro matiz seguro**; a escala de três estados (bom / atenção / ruim) deve ser codificada por **símbolo + texto** (▲ / ● / ▼, ou "acima", "perto", "abaixo"), com a cor apenas como reforço. Alternativa: dois estados de cor (favorável/desfavorável) + intensidade (fundo claro para "perto da meta", texto forte para "longe da meta"). Certeza: Verdade Absoluta (cálculo com matrizes de Machado e colaboradores, 2009, severidade total; reprodutível).

**Entrada de dados**
| Função | Hexadecimal | Observação |
|---|---|---|
| Fundo de célula de entrada | `#FFF2CC` | Contraste com branco 1,12: não identifica sozinho |
| Fonte de célula de entrada | `#1155CC` | 5,89 sobre `#FFF2CC` |
| Borda de célula de entrada | `#767676` | 4,54 contra branco e 4,07 contra o amarelo: cumpre 3:1 (WCAG 1.4.11) |
| Célula com erro de validação (por formatação condicional) | fundo `#FDE7D4`, fonte `#B34700` | 4,60 |

**Destaque e gráficos categóricos (ordem de uso sobre fundo branco)**
1. `#0072B2` azul (5,19) — série em foco.
2. `#D55E00` vermelhão (3,87).
3. `#009E73` verde-azulado (3,42).
4. `#CC79A7` roxo-avermelhado (3,06).
5. `#000000` / `#374151`.
6. Somente com rótulo direto ou em barras grossas: `#E69F00` (2,25), `#56B4E9` (2,31). Nunca `#F0E442` (1,32) sobre branco.
Fonte das cores: paleta Okabe-Ito (Okabe e Ito, 2008; difundida por Bang Wong, Nature Methods, 2011), códigos conferidos em [Concept Viz](https://conceptviz.app/blog/okabe-ito-palette-hex-codes-complete-reference).

**Notação de cenário (gráficos)**: real `#374151` sólido; ano anterior `#8A9099` sólido; meta/plano sem preenchimento com borda `#374151`; previsão `#B8BEC6` com rótulo "previsão".

**Cores de aba**: Apresentação `#005A8C`; Entrada `#BF9000`; Cálculo `#6B7280`; Controle e documentação `#1F2937`.

Certeza da paleta: contrastes e simulações = Verdade Absoluta (cálculo); escolha estética = Verdade Provável Fraca.

### 2.2 Tipografia

- Família: Arial (padrão do Google Planilhas) ou Roboto em todo o arquivo; algarismos tabulares confirmados. Títulos podem usar a fonte da marca **somente** se não houver números alinhados em coluna nela (Montserrat, Poppins, Inter, Raleway e Work Sans têm algarismos proporcionais).
- Tamanhos: dados 10; rótulos de cartão 10 a 11 em `#4B5563`; número-manchete 22 a 28 negrito `#1F2937`; variação no cartão 10 a 11 colorida; título da aba 16 a 18 negrito; subtítulo/período 10 a 11 `#4B5563`; notas e fonte 9 `#6B7280` sobre branco.
- Peso: negrito só em cabeçalho, total e manchete. Sem itálico, sem sublinhado (exceto links).
- Alinhamento: números à direita; texto à esquerda; cabeçalho acompanha a coluna; nada centralizado em tabelas (exceção: indicadores de status de um caractere, como ▲ ou ✓).
- Quebra de texto: Formatar > Quebra de texto > "Ajustar" nos cabeçalhos longos; "Cortar" em colunas de observação longas dentro de tabelas de dados (evita linhas gigantes).

### 2.3 Espaçamentos (pixels no Google Planilhas; padrão do produto: coluna 100, linha 21)

| Elemento | Medida |
|---|---|
| Coluna A do painel (margem) | 16 a 24 |
| Coluna espaçadora entre blocos do painel | 16 a 24 |
| Coluna de rótulo | 180 a 240 |
| Coluna numérica | 90 a 110 |
| Coluna de minigráfico | 120 a 160 |
| Linha de dados (texto 10) | 24 a 26 (proporção de Few de cerca de 1:1 entre texto de aproximadamente 13 pixels e espaço) |
| Linha de cabeçalho de tabela | 28 a 32 |
| Linha do número-manchete do cartão | 40 a 52 |
| Linha espaçadora entre seções do painel | 12 a 16 |
| Área útil do painel | testar em zoom 100% em tela de 1366 × 768: cerca de 11 a 12 colunas de 100 pixels e 25 a 28 linhas de 21 pixels visíveis |
Certeza: Verdade Provável Fraca (derivado de Few; área útil depende do navegador e da barra de ferramentas — medir).
Regra: linhas e colunas espaçadoras só existem em abas de apresentação; nunca dentro de tabelas de dados (ver antipadrão 4.5).

### 2.4 Formatos numéricos personalizados exatos (Google Planilhas, local "Brasil")

Fato crítico verificado na documentação oficial em português: no padrão de formato, **o ponto (.) é o separador decimal e a vírgula (,) é o separador de milhar; "a localidade da planilha determina qual caractere é usado"** na exibição. Ou seja, com Arquivo > Configurações > Localidade = Brasil, o padrão é digitado em notação americana e exibido em notação brasileira. A vírgula ao final dos dígitos divide por mil (uma vírgula) ou por milhão (duas). No máximo **duas condições** entre colchetes; a terceira seção vale para todo o resto; seções: positivo;negativo;zero;texto.
**Correção ao exemplo do pedido**: `[>=1000000]0,0,,"M"` está errado no Google Planilhas (a vírgula entre os zeros seria separador de milhar); o correto é `[>=1000000]0.0,,"M"`, que exibe "1,2M" no local Brasil.
Certeza: Verdade Provável Forte (documentação oficial; não testado em planilha viva nesta pesquisa — a skill deve conferir com uma célula de teste, por exemplo 1234567,891).
Fontes: [Google, formatar números (português)](https://support.google.com/docs/answer/56470?hl=pt-BR); [Google, padrões de formato (desenvolvedores)](https://developers.google.com/workspace/sheets/api/guides/formats?hl=pt-br); [Google, configurar localidade](https://support.google.com/docs/answer/58515); [Sheetwhiz, limite de duas condições](https://www.sheetwhiz.com/post/google-sheets-custom-number-format-guide).

| Uso | Formato a digitar | Exibição esperada (local Brasil) |
|---|---|---|
| Moeda com centavos | `"R$ "#,##0.00;-"R$ "#,##0.00;"R$ 0,00"` | R$ 1.234,56 / -R$ 1.234,56 |
| Moeda inteira (tabelas) | `"R$ "#,##0;-"R$ "#,##0;"–"` | R$ 1.235 / -R$ 1.235 / – |
| Moeda condensada (painel, valores positivos) | `[>=1000000]"R$ "0.0,,"mi";[>=1000]"R$ "0.0,"mil";"R$ "0` | R$ 1,2 mi / R$ 45,3 mil / R$ 850 |
| Moeda em mil fixo (quando pode haver negativo) | `"R$ "#,##0.0,"mil";-"R$ "#,##0.0,"mil";"–"` | R$ 45,3 mil / -R$ 12,0 mil |
| Custo unitário (CPC, CPA, CPM, ticket) | `"R$ "#,##0.00` | R$ 32,10 |
| Contagem | `#,##0;-#,##0;"–"` | 12.345 / – |
| Contagem condensada | `[>=1000000]0.0,,"mi";[>=1000]0.0,"mil";0` | 1,2 mi / 12,3 mil / 850 |
| Taxa (conversão) | `0.0%` | 12,5% |
| Taxa fina (CTR) | `0.00%` | 1,27% |
| Variação percentual com sinal | `+0.0%;-0.0%;0.0%` | +12,5% / -3,2% |
| Variação com seta | `"▲ "0.0%;"▼ "0.0%;"● "0.0%` | ▲ 12,5% / ▼ 3,2% |
| Variação em pontos percentuais | `+0.0" pontos";-0.0" pontos";"0 pontos"` | +1,3 pontos |
| Multiplicador (retorno sobre investimento em anúncios) | `0.00"x"` | 3,25x |
| Data completa | `dd/mm/yyyy` | 06/10/2026 |
| Data curta de eixo | `dd/mm` | 06/10 |
| Mês de eixo | `mmm/yy` | out/26 (abreviação do mês conforme local; conferir) |
| Duração acumulada | `[h]:mm` | 37:30 |

Limitações registradas:
- Valores negativos em formato condensado com duas condições caem na terceira seção e perdem a abreviação; para métricas que podem ser negativas use o formato de escala fixa ("mil").
- Cores dentro do formato numérico aceitam só nomes em inglês (`[Red]`, `[Blue]`...) ou `[Color1]` a `[Color56]`; não aceitam hexadecimal. As cores puras têm contraste ruim (vermelho puro `#FF0000` = 4,00 sobre branco, verde puro `#00FF00` = 1,37). **Não colora pelo formato numérico; colora por formatação condicional com hexadecimal da paleta.** O hexadecimal exato de `[Green]` no Google não foi confirmado: Indeterminado.
- Formato numérico não atua em célula vazia: placeholder ("digite aqui") precisa de texto de ajuda da validação ou nota.
- Funções no local Brasil usam ";" entre argumentos; matrizes literais usam "\" entre colunas e ";" entre linhas.
- Contas com idioma português podem exibir nomes de função traduzidos (SEERRO, SENÃODISP, MÁXIMO, PROCV); a skill deve saber os dois nomes. Comportamento exato da opção de idioma das funções: Verdade Provável Fraca.

---

## PARTE 3. Anatomia de uma planilha bem projetada, por tipo

Princípio comum a todos os tipos: classes do FAST (Fundação = entradas e listas; Cálculos; Apresentação; Controle) + exceção FAST 1.02-01.1 (entradas e resultados na frente) + ICAEW 2024 princípio 9 (fluxo claro entrada → processamento → saída) + o leitor certo em cada aba. Certeza das anatomias: Verdade Provável Fraca como composição (cada componente tem base Forte nas fontes da Parte 1; a combinação é síntese desta pesquisa).

### 3.0 Esqueleto comum (vale para qualquer tipo)

| Ordem | Aba | Classe | Conteúdo mínimo |
|---|---|---|---|
| 0 | Início | Controle | Para que serve (1 frase); responsável e contato; "dados até" (fórmula); alerta-mestre das verificações; índice com links e uma linha sobre cada aba; legenda de cores e símbolos ("amarelo com borda = você preenche"; azul = favorável; laranja = desfavorável; ▲ ● ▼); modo de cor declarado (padrão ou IBCS); versão. |
| última−2 | Verificações | Controle | Testes (descrição, esperado, obtido, VERDADEIRO/FALSO), contagem de erros de fórmula, totais conferidos entre abas, duplicidades, datas fora do período. |
| última−1 | Dicionário | Controle | Campo ou métrica, definição em linguagem simples, fórmula, unidade, fonte do dado, frequência, direção boa, responsável. |
| última | Histórico de alterações | Controle | Data, autor, o que mudou, por quê, versão (combinar com Arquivo > Histórico de versões > Nomear versão). |
- Toda aba: célula A1 com "← Início"; linha 1 com nome por extenso + a pergunta que a aba responde; linha de cabeçalho congelada.
- Planilha pequena (até 3 abas de conteúdo): Início pode virar um cabeçalho no topo da aba principal; Dicionário e Histórico podem ser blocos da aba Início. Nunca fundir entrada com apresentação (FAST 1.02-02).

### 3.1 Planilha operacional de entrada de dados (registro diário: pedidos, atendimentos, ponto, apontamentos de produção)

Leitor principal: equipe operacional, muitas vezes no celular. Objetivo de design: **digitar certo, rápido, sem quebrar nada**.
| Aba | Papel | Regras de design |
|---|---|---|
| Lançamentos | Base em formato longo: uma linha por evento | Recurso Tabelas (tipo por coluna); colunas de preenchimento à esquerda na ordem em que a informação chega; Data primeiro; listas suspensas com "Rejeitar a entrada" em toda coluna categórica; caixas de seleção para sim/não; texto de ajuda na validação; colunas calculadas à direita, de fórmula única no cabeçalho, protegidas com aviso; zebra suave; grade visível (é aba de entrada); sem linhas em branco; sem mesclas; coluna "Observações" por último. |
| Listas | Fonte das listas suspensas | Uma coluna por lista, com cabeçalho; ordenadas; listas dependentes em dois níveis quando passam de 10 a 15 itens. |
| Resumo do dia / da semana | Retorno imediato para quem digita | 3 a 5 números (quantos lançamentos hoje, pendências, erros de validação) para a equipe enxergar o próprio trabalho. |
- Específico: se várias pessoas digitam ao mesmo tempo ou pelo celular, avaliar Formulários Google como porta de entrada (A15, F13). Coluna "Lançado por" e "Lançado em" preenchidas por formulário ou por script, não à mão.

### 3.2 Planilha de controle (financeiro, estoque, clientes, tarefas)

Leitor principal: gestor e equipe; secundário: dono. Objetivo: **saber a situação de cada item e o que fazer agora**.
| Aba | Papel | Regras de design |
|---|---|---|
| Cadastro (clientes, produtos, contas) | Uma linha por entidade, com identificador único | Identificador na coluna A, congelada; status com lista suspensa; datas como datas; sem cor manual. |
| Movimentações | Formato longo: uma linha por movimento (entrada/saída, pagamento, mudança de etapa) | Liga ao cadastro pelo identificador (lista suspensa vinda do cadastro); valor sempre positivo + coluna "Tipo" (entrada/saída), ou sinal consistente declarado no dicionário. |
| Posição atual | Saldo por item calculado (`SUMIFS`, `QUERY`) | Ordenada pelo que exige ação (vencidos primeiro, estoque abaixo do mínimo primeiro); coluna "Situação" com texto + símbolo + cor; coluna "Próxima ação". |
| Premissas | Estoque mínimo, prazos, categorias, metas | Cada valor uma vez, com unidade e data. |
| Visão do dono | 3 a 5 números e uma lista "precisa de atenção" | Ver 3.3. |
- Específicos por domínio (exemplos de colunas mínimas): financeiro — Data, Descrição, Categoria, Conta, Tipo, Valor, Vencimento, Pago em, Situação; estoque — Data, Produto (código), Tipo de movimento, Quantidade, Custo unitário, Local; clientes — Identificador, Nome, Etapa, Responsável, Último contato, Próximo passo, Data do próximo passo; tarefas — Tarefa, Responsável, Prazo, Situação, Prioridade, Concluída em. Certeza: Verdade Provável Fraca (padrões de modelagem de dados, Broman e Woo; exemplos desta pesquisa).

### 3.3 Painel de indicadores

Leitor principal: dono do negócio. Objetivo: **responder "está bom ou ruim, e onde" em até 5 a 10 segundos** (C7).
Layout em grade (uma tela de 1366 × 768 em zoom 100%):
| Faixa | Linhas aproximadas | Conteúdo |
|---|---|---|
| Cabeçalho (congelado) | 1 a 3 | Título-mensagem gerado por fórmula; período; "dados até"; alerta-mestre; seletor de período (única célula editável, em estilo de entrada). |
| Cartões | 4 a 8 | 3 a 5 cartões da esquerda para a direita por prioridade: rótulo (11, `#4B5563`), valor (22 a 28 negrito), comparação com meta e com período anterior (seta + sinal + cor), minigráfico de 12 períodos com escala fixa. |
| Tendência | 9 a 20 | 1 ou 2 gráficos de linha ou colunas (real vs. meta vs. ano anterior na notação IBCS). |
| Ranking / exceções | 21 a 30 | Tabela "onde está o problema": itens ordenados pelo desvio, barras `REPT` ou `SPARKLINE` tipo barra com escala comum, situação com símbolo. |
- Sem entrada de dados, linhas de grade desligadas, colunas fora da área útil ocultas (FAST 2.01-08.1), nenhuma fórmula pesada (só vínculos com Cálculos), coluna A estreita como margem.
- Versão celular: mesma informação em uma coluna (cartões empilhados), em aba própria "Painel (celular)".

### 3.4 Relatório para cliente

Leitor principal: cliente leigo. Objetivo: **confiar e entender sem treinamento**.
| Bloco (de cima para baixo) | Conteúdo |
|---|---|
| Identificação | Nome do cliente, período, data de emissão, "dados até", responsável. |
| Resumo em linguagem simples | 3 frases geradas por fórmula ou escritas: o que aconteceu, por quê, o que faremos. |
| 3 a 5 números principais | Cartões como no painel, com rótulos sem siglas (sigla entre parênteses e nota com a definição). |
| Um gráfico de tendência | Com anotação no ponto relevante. |
| Detalhe | Tabela curta (até 10 a 15 linhas), ordenada por importância. |
| Glossário e metodologia | Definições, fonte dos dados, o que não está incluído. |
- Entregar em **arquivo separado** alimentado por `IMPORTRANGE`, com acesso de leitor, contendo só abas de apresentação (não expõe custos internos, margens nem abas operacionais; evita ocultar abas, que o cliente pode reexibir se tiver edição).
- Visual: fundo branco, uma cor de destaque, sem jargão, números condensados, zero como traço, estado vazio explícito. Um elemento memorável com significado é permitido (Parte 5, minimalismo).
- Impressão/PDF: Arquivo > Imprimir > ajustar à largura, orientação paisagem, repetir linhas congeladas, cabeçalho com nome e data. Certeza: Verdade Provável Fraca.

### 3.5 Modelo de projeção (orçamento, fluxo de caixa projetado, viabilidade)

Leitor principal: dono e analista. Objetivo: **mudar premissas e ver o efeito com segurança**. Aqui o FAST se aplica de forma integral.
| Aba | Papel | Regras de design |
|---|---|---|
| Premissas | Todas as entradas, uma vez cada, com unidade, fonte, data e faixa plausível | Estilo de entrada; validação com mínimo e máximo plausíveis; coluna de comentário (FAST 2.04-02); cenários lado a lado (pessimista, base, otimista) com seletor de cenário. |
| Linha do tempo | Períodos nas colunas, idênticos em todas as abas de cálculo (mesma coluna = mesmo mês em todas as abas) | Aqui períodos em colunas são corretos (FAST 2.01-07; visão derivada, ver Parte 5). |
| Cálculos | Blocos por tema (receita, custos, caixa), fluxo da esquerda para a direita e de cima para baixo | Fórmula única por linha, copiada da primeira à última coluna; total na esquerda (FAST 3.01-07); vínculos de outras abas em verde (convenção de modelagem); sem formatação decorativa. |
| Resultados | Demonstrativo e indicadores-chave | Painel conforme 3.3; sensibilidade (tabela de duas entradas ou cenários). |
| Verificações | Balanço fecha, caixa não negativo, soma por cenário confere | Alerta-mestre no topo dos Resultados. |
- Específico: não esconda premissas dentro de fórmulas (A3); identifique premissas incertas com faixa e não com precisão falsa (FAST: evitar "precisão espúria").

---

## PARTE 4. Antipadrões com correção

| Número | Antipadrão | Por que prejudica | Correção | Certeza / fonte |
|---|---|---|---|---|
| 4.1 | Células mescladas | Quebram seleção de colunas, ordenação, filtro, cópia, fórmulas de intervalo e leitores de tela; ao mesclar, só o valor do canto superior esquerdo sobrevive; o Google não tem "centralizar na seleção". | Título longo à esquerda na primeira célula, deixando o texto transbordar para células vazias à direita; cabeçalhos agrupadores como linha própria com fundo `#E8EEF5`; mesclagem horizontal só em títulos de aba de apresentação, fora de qualquer intervalo de dados; nunca mesclagem vertical. | Forte. FAST 4.02-02; PwC; [Universidade de Michigan, acessibilidade](https://teamdynamix.umich.edu/TDClient/30/Portal/KB/ArticleDet?ID=13766) |
| 4.2 | Excesso de cores ("árvore de Natal") | Nada se destaca; cores sem significado criam padrões falsos; daltônicos perdem informação. | Neutros + 1 cor de destaque + par favorável/desfavorável; cada cor com significado na legenda. | Forte. Few regras 3 e 4; IBCS SI 2.2 |
| 4.3 | Vermelho/verde puro e semáforo | 8% dos homens não distinguem; semáforo tem pouca informação por área. | Azul `#005A8C` / laranja `#B34700` + seta e sinal; bala ou barra contra meta. | Forte. Few regra 8; IBCS EX 2.5; WCAG 1.4.1 |
| 4.4 | Bordas pesadas e grade completa | Fragmentam a leitura e competem com os dados. | Grade desligada em apresentação; espaço em branco, faixas `#F8F9FA`, fio fino `#D1D5DB` só sob o cabeçalho e sobre o total. | Forte. Few cap. 8; Schwabish regra 2; IBCS SI 3.2 |
| 4.5 | Linhas ou colunas em branco como separador dentro de dados | Interrompem intervalos contínuos: filtro, ordenação, tabela dinâmica, `QUERY`, atalhos Ctrl+seta e referências por tabela param na linha vazia. | Separar por altura de linha, borda superior fina ou agrupamento; em dados, nenhuma linha vazia; espaçadores só em painel. | Provável Forte. Broman e Woo ("faça um retângulo"); FAST 2.01-08.1 (Ctrl+seta) |
| 4.6 | Dados e relatório na mesma aba | Design ruim para os dois usos; usuário digita sobre o relatório; impossível proteger um sem travar o outro. | Abas separadas (Parte 3). | Forte. FAST 1.02-02; ICAEW 2024 princípio 9 |
| 4.7 | Meses (ou dias) lado a lado como colunas na base de dados | Coluna nova todo mês, fórmulas que precisam ser estendidas, gráficos e filtros que não funcionam. | Formato longo (Data como coluna); visão mensal via tabela dinâmica ou `QUERY ... PIVOT`. | Forte. Wickham 2014 |
| 4.8 | Constantes dentro de fórmulas (`*0,12`, `/30`) | Premissa invisível; atualização esquecida. | Aba de premissas e referência absoluta. | Forte. FAST 3.04-01; ICAEW 2024 princípio 14 |
| 4.9 | `IFERROR` (SEERRO) envolvendo tudo, devolvendo vazio ou zero | Esconde referências quebradas e erros reais; zero falso entra em somas e médias. | `IFNA` para buscas; teste do denominador; mensagem específica; contagem de erros na aba Verificações. | Forte. Google IFERROR; Panko |
| 4.10 | Cor como dado (linha amarela = "pago") | Não filtra, não soma, some na exportação, inacessível. | Coluna de status com lista suspensa; cor por formatação condicional derivada. | Forte. Broman e Woo; WCAG 1.4.1 |
| 4.11 | Várias informações numa célula ("R$ 1.500 – pago dia 3") | Impossível calcular e filtrar. | Uma informação por coluna. | Forte. Broman e Woo |
| 4.12 | Números como texto ("1.500,00" digitado com apóstrofo, "R$" digitado) | Não somam; ordenação alfabética. | Valor numérico puro + formato de número; validação "número maior ou igual a 0". | Absoluta (comportamento) |
| 4.13 | Números centralizados ou com casas decimais variando na coluna | Impede comparar ordem de grandeza. | Alinhar à direita, casas fixas por coluna. | Forte. Few; Schwabish |
| 4.14 | Precisão excessiva no painel (R$ 1.234.567,89) | Lentidão de leitura, foco no irrelevante. | Condensar (R$ 1,2 mi). | Forte. Few erro 3; IBCS SI 5.2 |
| 4.15 | Número sem comparação | Leitor não sabe se é bom. | Meta + período anterior + direção. | Forte. Few erro 2 |
| 4.16 | Pizza com muitas fatias, rosca, 3D, velocímetro, funil por área | Codificação perceptual imprecisa ou distorcida. | Barras ordenadas, bala, barras de funil alinhadas. | Forte. IBCS EX 2; Few |
| 4.17 | Escala de cor padrão vermelho-amarelo-verde com mínimo/máximo automáticos | Pinta de vermelho o "pior" mesmo quando tudo está bom; inacessível. | Limiar fixo de negócio; um matiz; divergente só com ponto médio igual à meta. | Forte. Few regra 6; comportamento do Google |
| 4.18 | Minigráficos com escala automática por linha | Pequenas variações parecem enormes; comparação entre linhas falsa. | `ymin`/`ymax` comuns. | Forte. IBCS CH 4.1 |
| 4.19 | Abas ocultas com lógica essencial; linhas ocultas sem aviso | Leitor e revisor não sabem que existem; erros ficam fora da inspeção. | Agrupar com +/−; aba de cálculos visível e protegida; para cliente, arquivo separado. | Forte. FAST 2.01-08; PwC |
| 4.20 | Sem legenda, sem dicionário, sem data de atualização | Interpretações divergentes; desconfiança do cliente. | Aba Início, dicionário, "dados até". | Forte. ICAEW 7; FAST 2.05-02 e 2.05-05 |
| 4.21 | Fórmulas inconsistentes na mesma coluna (uma linha "corrigida à mão") | Erro silencioso clássico. | Fórmula única por coluna (ou de matriz no cabeçalho); exceção marcada em amarelo entre colchetes. | Forte. FAST 3.02-01/02 |
| 4.22 | Fonte de marca com algarismos proporcionais em colunas numéricas (Montserrat, Poppins, Inter) | Colunas não alinham; comparação de magnitude pior. | Arial ou Roboto nos números. | Absoluta (medição) / Forte |
| 4.23 | Texto cinza claro "elegante" (`#9CA3AF`, `#B0B0B0`) | Contraste abaixo de 4,5:1. | `#4B5563` para texto secundário. | Absoluta. WCAG 1.4.3 |
| 4.24 | Fundo colorido ou com imagem atrás de números | Reduz legibilidade e altera percepção das cores. | Fundo branco. | Forte. IBCS SI 1.2; Few regra 1 |
| 4.25 | Lista suspensa enorme e sem ordem | Lei de Hick; erro de escolha. | Listas curtas, ordenadas, dependentes em dois níveis. | Provável Fraca |
| 4.26 | Rótulos com siglas sem explicação ("CPA", "ROAS") para cliente leigo | Exclui o leitor leigo. | Rótulo em linguagem simples + sigla entre parênteses + nota com definição. | Provável Fraca (IBCS UN 1.1 pede termos e abreviações unificados) |
| 4.27 | Totais e subtotais misturados com os dados (linha "Total março" no meio da base) | Soma o total junto com os itens (dupla contagem); quebra filtro, ordenação, tabela dinâmica e `QUERY`; a linha de total vira "registro". | Base só com registros; totais em aba de apresentação (`SUMIFS`, tabela dinâmica) ou numa linha de total **acima** do cabeçalho / no rodapé da Tabela do Google, fora do intervalo de dados. | Forte. Wickham 2014 (cada linha é uma observação); Broman e Woo 2018 |
| 4.28 | Botões de desenho com script como única forma de executar ações | Não funcionam no aplicativo de celular. | Caixa de seleção ou lista suspensa + `onEdit`; menu personalizado só para o computador. | Absoluta. Google Apps Script, menus |
| 4.29 | Escala de três cores (bom / atenção / ruim) só por cor | Âmbar e laranja ficam indistinguíveis para daltônicos (ΔE abaixo de 5 na simulação). | Símbolo + texto (▲ ● ▼, "acima / perto / abaixo") com a cor como reforço. | Absoluta (cálculo); WCAG 1.4.1 |
| 4.30 | Ocultar abas ou colunas sensíveis no arquivo que o cliente edita | Quem tem permissão de edição reexibe com dois cliques; ocultar não é proteção. | Arquivo separado para o cliente com `IMPORTRANGE` e acesso de leitor. | Forte. Google (proteção não é medida de segurança); ICAEW 2024 princípio 20 |
| 4.31 | Intervalo fechado em base que cresce (`=SUM(D2:D187)`) | Linhas novas ficam fora da conta sem aviso. | Intervalo aberto `D2:D`, referência de Tabela ou `ARRAYFORMULA`. | Forte. ICAEW 2024 princípio 8 |

---

## PARTE 5. Divergências entre autores e qual posição aplicar

| Tema | Posição A | Posição B | Aplicar quando |
|---|---|---|---|
| Minimalismo / "tinta de dados" | Tufte, Few, IBCS: maximizar a razão dados-tinta, eliminar toda decoração. | Bateman e colaboradores (2010, 20 participantes): gráficos embelezados não pioraram a interpretação e melhoraram a lembrança após 2 a 3 semanas; Parsons e Shukla (2020): praticantes relatam "movimento corretivo" contra o minimalismo extremo. | Painel operacional e do dono: minimalismo (monitoramento diário, leitura rápida). Relatório do cliente: permitido um elemento memorável com significado (título-mensagem forte, anotação no gráfico, ícone de canal), nunca 3D, sombra ou decoração que distorça dados. Certeza da divergência: Verdade Provável Forte que ela existe; a evidência pró-embelezamento é Fraca (amostra pequena). Fontes: [Bateman et al., "Useful Junk?"](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf); [Parsons e Shukla 2020](https://ar5iv.labs.arxiv.org/html/2009.02634). |
| Tempo em colunas | FAST 2.01-07: apresentar informação horizontalmente (períodos nas colunas), padrão de modelos financeiros. | Wickham, Broman e Woo: base de dados em formato longo; meses como colunas é bagunça. | Abas de entrada e dados importados: formato longo. Abas de cálculo de projeção e de apresentação: períodos nas colunas são aceitáveis (são visões derivadas). |
| Esconder | FAST 2.01-08 e PwC: não esconder; agrupar. | Usabilidade para leigo: menos abas visíveis = menos carga cognitiva (Hick, NN/g). | Interno: agrupar, não ocultar. Cliente leigo: entregar arquivo separado só com abas de apresentação (via `IMPORTRANGE`), em vez de ocultar abas no arquivo operacional. |
| Cor de fonte por tipo de célula | Bancos: azul entrada, preto fórmula, verde outra aba, vermelho externo. | FAST: azul importação, vermelho exportação; Operis: amarelo ou azul para entrada; PwC: estilos próprios com legenda. | Para leigos: só dois estados (entrada amarela com fonte azul; calculado sem fundo). Para mantenedores em abas de cálculo: convenção dos bancos, por ser a mais difundida. Sempre com legenda. |
| Linhas de grade | Few: espaço em branco primeiro, faixas depois, fios por último; IBCS SI 3.1: trocar grade por rótulos. | Recurso Tabelas do Google aplica faixas e grade automaticamente; usuários de entrada precisam ver os limites das células. | Entrada: manter grade padrão ou fios claros. Apresentação: grade desligada. |
| Fundo | IBCS SI 1.2: preto sobre branco, nenhum fundo colorido. | Design de painéis contemporâneo: tela cinza clara com cartões brancos (região comum, NN/g). | Tabelas: branco. Painel: tela `#F3F4F6` com cartões brancos é aceitável se todo texto sobre o cinza tiver contraste mínimo de 4,5:1 (usar `#4B5563` ou mais escuro). |
| Vermelho e verde em variações | IBCS UN 4.1: verde = impacto positivo, vermelho = negativo, **azul = neutro** (com troca para verde-azulado para quem tem deficiência de cor). | Few regra 8: evitar vermelho e verde na mesma exibição; Okabe e Ito: azul e laranja (aqui o azul vira "favorável", colidindo com o "neutro" do IBCS). | Padrão da skill: azul favorável / laranja desfavorável / cinza neutro. Organização que já segue IBCS: verde-azulado `#00704F` / laranja `#B34700` / azul `#005A8C` neutro, com seta e sinal obrigatórios. Declarar o modo na legenda. |
| SSRB e FAST sobre nomes e tamanho de fórmula | SSRB: uso intenso de intervalos nomeados; fórmula longa aceita se quebrada em linhas. | FAST: nomes só para poucas variáveis globais; fórmula "não maior que o polegar". | Nomes só para premissas globais; fórmulas curtas; quando inevitável, quebrar em linhas (Ctrl+Enter) ou usar `LET`. |
| Tamanho da aba | SSRB: toda aba numa tela; dividir as maiores. | FAST: aba de cálculo pode ser longa, desde que consistente e com linha do tempo idêntica. | Painel e relatório: uma tela (Few, SSRB). Cálculo: longo é aceitável, com agrupamento por bloco. |
| Negativos | Few, PwC: parênteses. | IBCS: "-123" ou "(123)", desde que consistente. | Leigos: sinal de menos. Relatório para contador: parênteses. |
| Tamanho de fonte | IBCS CO 1.1: fontes pequenas para densidade de informação. | Prática de painéis de cartões: número-manchete grande para leitura em segundos. | Manchete grande só para 3 a 5 indicadores do dono; tabelas e operacional em 10. |
| Totais | FAST 3.01-07: totais à esquerda, onde são visíveis. | Few e convenção contábil: totais à direita ou abaixo. | Painéis com muitas colunas de período: total à esquerda (visível sem rolar). Tabelas curtas: total abaixo/à direita. |
| Fórmulas de matriz | FAST 3.03-09: não construir fórmulas de matriz (contexto Excel). | No Google, `ARRAYFORMULA`/`MAP` no cabeçalho garantem consistência em bases que crescem por formulário ou conector. | Usar fórmula de matriz no cabeçalho em bases de dados que crescem sozinhas, com nota explicando; fórmulas simples por célula em abas de cálculo pequenas. |
| Pizza | Knaflic: nunca. | IBCS: substituir, com exceções (mapas); praticantes: aceitável para 2 ou 3 partes de um todo. | Evitar por padrão; aceitável com no máximo 3 fatias e rótulos diretos quando a mensagem é "parte do todo". |
| Estudo do IBCS | Estudo da Universidade Técnica de Munique (90 participantes): 46% mais rápido, 61% menos erros com relatórios conformes ao IBCS. | Estudo único, divulgado por entidade interessada no padrão. | Usar como indício, não como prova (Verdade Provável Fraca). [Resumo do estudo](https://www.ibcs.com/wp-content/uploads/2020/01/blueforte_IBCS-study_Mgmt-Summary_2019_ENG.pdf) |

---

## PARTE 6. Lacunas

1. **SSRB (Best Practice Spreadsheet Modelling Standards)**: os sites ssrb.org e bestpracticemodelling.com recusaram conexão em 6 de outubro de 2026 e as cópias em repositórios de documentos estavam indisponíveis. O conteúdo da regra A14 vem do resumo acadêmico de Grossman e Özlük (2010) sobre a versão 4.1 de 2005; as versões 6.0 em diante (2010+) não foram lidas. Regras literais de cor do SSRB: Indeterminado (os autores dizem que a cor da entrada é "convenção", não "padrão").
2. **ICAEW 2024**: texto integral lido nesta segunda passagem; numeração atualizada. A edição de 2024 trocou e reagrupou princípios em relação à de 2014 (por exemplo, a de 2014 tinha "Never embed in a formula anything that might change" como 14; a de 2024 diz "Avoid using fixed values within formulas"); citações antigas que usem a numeração de 2014 podem não bater.
3. **Formato numérico com localidade Brasil**: a regra "ponto no padrão = decimal da localidade" vem da documentação oficial, mas não foi testada numa planilha viva nesta pesquisa; também não confirmei o hexadecimal das cores nomeadas (`[Green]`, `[Red]`) no Google nem a abreviação de mês exibida por `mmm` em português. A skill deve criar uma célula de teste ao aplicar formatos.
4. **Comportamento do sinal na seção negativa** de formatos com setas no Google (se exibe ou não o sinal de menos junto da seta): Verdade Provável Fraca, testar.
5. **Preservação do gid** ao duplicar arquivo ou aba: não documentado oficialmente; testar ou regenerar links por script.
6. **Número ideal de indicadores por tela e "regra dos 5 segundos"**: não existe estudo que fixe um número; as recomendações (3 a 5 manchetes) são inferências de memória de trabalho (Cowan) e de prática de especialistas.
7. **Padrão em Z** em painéis: nenhuma evidência de rastreamento ocular encontrada; tratar como popular.
8. **Efeito das convenções de cor de célula sobre a taxa de erro**: Panko afirma que boas práticas de desenvolvimento não foram validadas experimentalmente; nenhum estudo comparou convenções de cor.
9. **Tamanho mínimo de fonte em planilhas**: nenhuma norma; WCAG não fixa tamanho mínimo; 9 a 10 pontos é prática.
10. **Estilos de célula**: o FAST 4.02-01 manda usar estilos de formatação definidos; o Google Planilhas não tem estilos de célula nomeados como o Excel. Alternativas: temas de tabela, "Pintar formatação", ou script (Apps Script) que aplica o sistema de design — a skill deve ter essa rotina.
11. **Leitores de tela no Google Planilhas** (acessibilidade além de cor e contraste): não aprofundado; mesclas e cabeçalhos são os pontos conhecidos.
12. **Cleveland e McGill 1984**: citado por fontes secundárias acadêmicas (notas de aula de universidades), não pelo artigo original.
13. **Simulação de daltonismo**: usei matrizes de Machado e colaboradores em severidade total; formas anômalas (mais comuns) são mais brandas, então os resultados são conservadores. O limiar de ΔE para "confundível" é aproximado.
14. **Recursos novos de 2026** (Datatype, Sheets canvas, limite de 20 milhões de células): disponibilidade varia por plano e região; não testados. Sheets canvas está restrito à web e a contas em inglês no lançamento.
15. **Aplicativo de celular**: a documentação oficial confirma o que não funciona (botões com script, proteção, visualizações de filtro), mas não há lista oficial completa de paridade de recursos; congelar, agrupar e links `#gid=` no aplicativo não foram confirmados em documentação. Testar no aparelho.
16. **Terceiro estado de cor seguro para daltônicos**: com azul e laranja ocupados, nenhum dos 11 matizes testados se distinguiu dos dois em todas as simulações; não foi encontrada fonte que proponha uma solução de três cores com azul/laranja. A recomendação (símbolo + texto) é inferência desta pesquisa.
17. **Conflito de semântica do azul**: IBCS usa azul para "neutro"; Okabe-Ito e esta pesquisa usam azul para "favorável". Nenhum estudo compara as duas escolhas em leitores leigos.

---

## Referências principais (Ouro e Prata)

- FAST Standard Organisation. The FAST Standard, versão 02c, julho de 2019. https://www.stl-training.co.uk/download/forum/40296_FAST-Standard-02c-July-2019.pdf
- ICAEW. 20 principles for good spreadsheet practice, edição 2024 (texto integral lido). https://www.icaew.com/technical/technology/excel-community/20-principles-for-good-spreadsheet-practice-2024-edition ; lista de 2014: https://www.notjustnumbers.co.uk/2014/07/twenty-principles-for-good-spreadsheet.html
- Grossman, T.; Özlük, Ö. Spreadsheets Grow Up: Three Spreadsheet Engineering Methodologies for Large Financial Planning Models (FAST, Operis, SSRB). EuSpRIG 2010. https://arxiv.org/pdf/1008.4174
- Training The Street. Formatting a Financial Model. https://trainingthestreet.com/fmaamoc-article-2-formatting-a-financial-model/
- Google Apps Script: menus e imagens com script (limitação no celular) https://developers.google.com/apps-script/guides/menus ; gatilhos https://developers.google.com/apps-script/guides/triggers
- Google (Android): proteção https://support.google.com/docs/answer/1218656?co=GENIE.Platform%3DAndroid ; filtros https://support.google.com/docs/answer/3540681?co=GENIE.Platform%3DAndroid
- PwC. Global Financial Modelling Guidelines. https://www.pwc.com.au/deals/assets/pwc-global-financial-modeling-guidelines-booklet-live.pdf
- Panko, R. Spreadsheet Errors: What We Know. https://arxiv.org/pdf/0802.3457 ; What We Don't Know About Spreadsheet Errors Today. https://arxiv.org/pdf/1602.02601
- EuSpRIG. Horror Stories. https://eusprig.org/research-info/horror-stories/
- IBCS Association. IBCS Standards 1.2. https://www.ibcs.com/wp-content/uploads/2026/06/IBCS_v1-2_2024-05-16.pdf
- Few, S. Common Pitfalls in Dashboard Design. https://www.perceptualedge.com/articles/Whitepapers/Common_Pitfalls.pdf ; Practical Rules for Using Color in Charts. https://www.perceptualedge.com/articles/visual_business_intelligence/rules_for_using_color.pdf ; Bullet Graph Design Specification. https://www.perceptualedge.com/articles/misc/Bullet_Graph_Design_Spec.pdf ; Show Me the Numbers, cap. 8. https://fenix.iseg.ulisboa.pt/downloadFile/1407508027555973/Few_2012_Chpt-8.pdf
- Knaflic, C. N. Storytelling with Data (blog). https://www.storytellingwithdata.com/blog/2011/07/death-to-pie-charts
- Schwabish, J. Ten Guidelines for Better Tables (resumo). https://themockup.blog/posts/2020-09-04-10-table-rules-in-r/
- Wickham, H. Tidy Data. https://vita.had.co.nz/papers/tidy-data.pdf
- Broman, K.; Woo, K. Data Organization in Spreadsheets. https://peerj.com/preprints/3183
- W3C. WCAG 2.1: 1.4.1 https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html ; 1.4.3 https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html ; 1.4.11 https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html
- Okabe, M.; Ito, K. Color Universal Design. https://jfly.uni-koeln.de/color/
- Healey, C.; Enns, J. Attention and Visual Memory in Visualization. https://www.csc2.ncsu.edu/faculty/healey/download/tvcg.11.pdf
- Cowan, N. The magical number 4. https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf
- Nielsen Norman Group: padrão em F https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/ ; região comum https://www.nngroup.com/articles/common-region/ ; carga cognitiva https://www.nngroup.com/articles/minimize-cognitive-load/
- Google (documentação oficial): formatos de número https://support.google.com/docs/answer/56470?hl=pt-BR ; padrões de formato https://developers.google.com/workspace/sheets/api/guides/formats?hl=pt-br ; SPARKLINE https://support.google.com/docs/answer/3093289 ; validação https://support.google.com/docs/answer/186103 ; proteção https://support.google.com/docs/answer/1218656 ; formatação condicional https://support.google.com/docs/answer/78413 ; IFERROR https://support.google.com/docs/answer/3093304 ; Tabelas https://support.google.com/docs/answer/14239833 ; localidade https://support.google.com/docs/answer/58515 ; matrizes https://support.google.com/docs/answer/6208276
- Bateman, S. et al. Useful Junk? https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf ; Parsons, P.; Shukla, P. https://ar5iv.labs.arxiv.org/html/2009.02634
