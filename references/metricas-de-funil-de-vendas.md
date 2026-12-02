# Estudo validado: métricas de funil de vendas para otimização de performance

**Escopo:** mercado brasileiro de infoprodutos e negócios digitais (tráfego pago no Meta Ads e no Google Ads; plataformas Hotmart, Kiwify, Eduzz, Ticto, Greenn; funis perpétuos com página de vendas ou vídeo de vendas, order bump, upsell e downsell; lançamentos; funis de alto valor com aplicação, agendamento, pré-vendedor e vendedor; comércio eletrônico; funis de geração de cadastros).
**Data da pesquisa:** 6 de outubro de 2026.
**Uso previsto:** base de conhecimento para uma skill de inteligência artificial que monta planilhas de indicadores, traduz as métricas para dono do negócio, gestor de tráfego e cliente leigo, e diagnostica o gargalo do funil.

---

## 0. Como ler este documento

### 0.1 Escala de certeza (usada em todas as afirmações)

| Nível | Significado operacional |
|---|---|
| **Verdade Absoluta** | Identidade matemática, definição oficial publicada pela própria plataforma (Meta, Google, Hotmart, Kiwify) ou texto de lei. Não depende de opinião. |
| **Verdade Provável Forte** | Confirmada por fonte oficial lida de forma indireta (citação literal em fonte secundária confiável) ou por duas ou mais fontes independentes de boa qualidade, ou por estudo com dados agregados e metodologia declarada. |
| **Verdade Provável Fraca** | Uma única fonte secundária razoável, ou estudo com metodologia parcialmente declarada, ou dado antigo/de outro país aplicado ao Brasil por analogia. |
| **Verdade Popular sem Validação** | Circula em blogs, cursos, vídeos e grupos do mercado brasileiro de infoprodutos, sem estudo, amostra ou metodologia publicada. Pode até estar certa, mas ninguém mostrou os dados. |
| **Indeterminado** | Não foi possível confirmar nem refutar com as fontes acessíveis; depende de configuração de conta ou de dado privado. |

### 0.2 Hierarquia de fontes usada

- **Ouro:** Central de Ajuda do Google Ads (support.google.com), blog oficial de desenvolvedores da Meta (developers.facebook.com), páginas oficiais de preço da Hotmart e da Kiwify, legislação (planalto.gov.br).
- **Prata:** citações literais das definições da Meta em fontes especializadas (Jon Loomer Digital, documentação de ferramentas de relatório), livros/obras de referência de métricas de marketing (Farris e colaboradores, "Marketing Metrics", via síntese da Wikipedia), Baymard Institute (50 estudos de abandono de carrinho), Unbounce (41 mil páginas), WordStream/LocaliQ (amostra declarada), ON24 (dados da própria plataforma), estatística clássica (Evan Miller, regra de três).
- **Bronze:** blogs de fornecedores com números próprios sem metodologia (SamCart, Chili Piper, Motion, Vidalytics, HeroSpark, PagBrasil), relatórios de agências.
- **Popular:** blogs e cursos brasileiros de tráfego e infoprodutos sem dados.

**Limitação importante de método (registrada com honestidade):** as páginas da Central de Ajuda do Meta Business (facebook.com/business/help) bloquearam leitura automatizada durante esta pesquisa (erro 400/404 e bloqueio por robots.txt). As definições da Meta abaixo foram obtidas por **citação literal em fontes Prata** (Jon Loomer Digital, documentação DeepDivr e SoCast que reproduzem o texto da Meta) e pelo **blog oficial de desenvolvedores da Meta**. Por isso, as definições da Meta estão marcadas como Verdade Provável Forte, e não Absoluta, exceto quando são identidades matemáticas.

### 0.3 Siglas usadas neste documento (todas por extenso)

| Sigla | Nome completo em português | Nome original |
|---|---|---|
| CPM | Custo por mil impressões | Cost per mille |
| CTR | Taxa de cliques | Click-through rate |
| CPC | Custo por clique | Cost per click |
| LPV | Visualização da página de destino | Landing page view |
| IC | Início de finalização de compra | Initiate checkout |
| CPA | Custo por aquisição (custo por venda) | Cost per acquisition |
| CAC | Custo de aquisição de cliente | Customer acquisition cost |
| CPL | Custo por cadastro (custo por lead) | Cost per lead |
| ROAS | Retorno sobre o investimento em anúncios | Return on ad spend |
| ROI | Retorno sobre o investimento | Return on investment |
| ROMI | Retorno sobre o investimento em marketing | Return on marketing investment |
| LTV | Valor do tempo de vida do cliente | Lifetime value |
| AOV | Valor médio do pedido (ticket médio) | Average order value |
| VSL | Carta de vendas em vídeo (vídeo de vendas) | Video sales letter |
| SDR | Pré-vendedor (representante de desenvolvimento de vendas) | Sales development representative |
| MQL / SQL | Cadastro qualificado pelo marketing / cadastro qualificado para vendas | Marketing / Sales qualified lead |
| API | Interface de programação de aplicações | Application programming interface |
| CDC | Código de Defesa do Consumidor (Lei 8.078/1990) | — |
| VAMP | Programa de Monitoramento de Adquirentes da Visa | Visa Acquirer Monitoring Program |
| UTM | Parâmetros de rastreamento de link (Urchin Tracking Module) | Urchin Tracking Module |

---

## 1. Dicionário de métricas

Convenções: "Investimento" = valor gasto em anúncios no período (Meta chama de "Valor usado"; Google, de "Custo"). Taxas são expressas em porcentagem; custos em reais; ROAS em multiplicador ("x"). Cada linha traz numerador ÷ denominador explícitos.

### 1.1 Métricas de mídia (topo do funil)

| Nome completo (sigla) | Fórmula (numerador ÷ denominador) | Unidade | Tradução para leigo | Certeza | Fonte |
|---|---|---|---|---|---|
| Investimento (valor usado) | Soma do valor gasto em anúncios no período | R$ | "Quanto foi colocado em anúncios." | Verdade Absoluta | Definição contábil; Google: "Custo" em https://support.google.com/google-ads/answer/6270625 |
| Impressões | Número de vezes que o anúncio foi exibido (uma pessoa pode gerar várias) | contagem | "Quantas vezes o anúncio apareceu na tela de alguém." | Verdade Provável Forte | Meta, citada em https://support.marinsoftware.com/facebook/general-metrics-definitions-for-facebook ("The number of times your ad was displayed"); https://support.socastdigital.com/portal/en/kb/articles/can-you-show-me-the-social-delivery-report-cheat-sheet |
| Alcance | Número de pessoas únicas que viram o anúncio ao menos uma vez | pessoas | "Quantas pessoas diferentes viram o anúncio." | Verdade Provável Forte (é **estimado** pela Meta; não some alcances de conjuntos diferentes — haverá sobreposição) | Marin Software citando Meta (link acima); a Meta declara que parte das métricas do Insights é estimada: https://developers.facebook.com/docs/marketing-api/reference/adgroup/insights/ |
| Frequência | Impressões ÷ Alcance | vezes por pessoa | "Em média, cada pessoa viu o anúncio X vezes." | Verdade Absoluta (identidade); o "limite ideal" de frequência é Verdade Popular sem Validação | https://www.jonloomer.com/glossary/frequency/ |
| Custo por mil impressões (CPM) | (Investimento ÷ Impressões) × 1.000 | R$ | "Quanto custa aparecer mil vezes." | Verdade Absoluta | Meta citada por Marin Software (link acima) |
| Cliques (todos) | Todos os cliques no anúncio: link, reações, comentários, compartilhamentos, expandir imagem, clicar no nome da página etc. | contagem | "Qualquer toque no anúncio, mesmo sem sair do Instagram/Facebook." | Verdade Provável Forte | https://www.jonloomer.com/facebook-clicks/ ; https://support.socastdigital.com/portal/en/kb/articles/can-you-show-me-the-social-delivery-report-cheat-sheet |
| Taxa de cliques — todos (CTR todos) | Cliques (todos) ÷ Impressões × 100 | % | "De cada 100 vezes que o anúncio apareceu, em X alguém tocou em alguma coisa." | Verdade Provável Forte | SoCast reproduzindo a Meta: "Calculated by 'clicks all' divided by 'impressions'" (link acima) |
| Cliques no link | Cliques em links do anúncio que levam a destinos dentro ou fora da Meta (site, app, ligação, mensagem, formulário de cadastro instantâneo etc.) | contagem | "Quantas vezes alguém clicou para ir para onde o anúncio manda." | Verdade Provável Forte | Texto da Meta citado em https://intercom.help/deepdivr/en/articles/3789489-link-clicks-ctr-cpc e https://www.jonloomer.com/facebook-clicks/ |
| Cliques de saída | Cliques que levam a pessoa para fora das plataformas da Meta (site, loja de aplicativos) | contagem | "Cliques que de fato tentam sair da rede social para o seu site." | Verdade Provável Forte | https://www.jonloomer.com/facebook-clicks/ |
| Taxa de cliques no link (CTR do link) | Cliques no link ÷ Impressões × 100 | % | "De cada 100 vezes que o anúncio apareceu, X viraram clique para a página." | Verdade Provável Forte | Meta: "The percentage of times people saw your ad and performed a link click" (citado em https://intercom.help/deepdivr/en/articles/3789489-link-clicks-ctr-cpc) |
| Taxa de cliques no Google Ads (CTR) | Cliques ÷ Impressões | % | idem | Verdade Absoluta | https://support.google.com/google-ads/answer/2615875 ("clicks ÷ impressions = CTR") |
| Custo por clique — todos (CPC todos) | Investimento ÷ Cliques (todos) | R$ | "Custo de cada toque no anúncio" (pouco útil para venda) | Verdade Provável Forte | Marin Software citando Meta (link acima) |
| Custo por clique no link (CPC do link) | Investimento ÷ Cliques no link | R$ | "Quanto custou cada clique que foi para a página." | Verdade Provável Forte | Meta: "The average cost for each link click" (DeepDivr, link acima) |
| Custo por clique médio no Google Ads | Custo total dos cliques ÷ número de cliques | R$ | idem | Verdade Absoluta | https://support.google.com/google-ads/answer/14074 |
| Identidade CPC × CPM × CTR | CPC do link = CPM ÷ (1.000 × CTR do link) | R$ | "Clique fica mais barato se o anúncio aparece barato ou se mais gente clica." | Verdade Absoluta (álgebra: (Inv/Imp×1000) ÷ (1000×Cliques/Imp) = Inv/Cliques) | Dedução matemática; exemplo idêntico em https://herospark.com/guias/trafego-pago |
| Visualizações da página de destino (LPV) | Número de vezes em que a pessoa clicou no link do anúncio **e** a página de destino carregou (o pixel/evento disparou) | contagem | "Quantas pessoas realmente viram a página abrir." | Verdade Provável Forte. Observação: a Meta passou a permitir otimizar para LPV sem pixel usando modelagem estatística — nesses casos a métrica é parcialmente estimada | https://www.jonloomer.com/facebook-clicks/ ; https://www.jonloomer.com/glossary/landing-page-view/ ; https://www.jonloomer.com/qvt/landing-page-views-no-longer-require-a-pixel/ |
| Custo por visualização da página de destino | Investimento ÷ LPV | R$ | "Quanto custou cada visita que de fato abriu a página." | Verdade Absoluta (identidade) | Derivada |
| Taxa de carregamento (connect rate) | LPV ÷ Cliques no link × 100 (variante de Jon Loomer: LPV ÷ Cliques de saída, chamada "quality click rate") | % | "De cada 100 cliques, X pessoas esperaram a página abrir." | Fórmula: Verdade Provável Forte (o nome "connect rate" é jargão do mercado; a Meta não tem coluna com esse nome — é métrica personalizada) | https://www.jonloomer.com/qvt/quality-click-rate-custom-metric/ |
| Taxa de gancho (hook rate, thumbstop) | Reproduções de vídeo de 3 segundos ÷ Impressões × 100 | % | "De cada 100 pessoas que viram o vídeo passar, X pararam para assistir 3 segundos." | Fórmula: Verdade Provável Forte (métrica personalizada do mercado, não coluna nativa); faixas de referência: Verdade Popular sem Validação | https://motionapp.com/blog/key-creative-performance-metrics ; https://motionapp.com/glossary |
| Reproduções de 3 segundos | Reproduções do vídeo por pelo menos 3 segundos (ou quase completas, para vídeos menores que 3 segundos) | contagem | "Quantas vezes o vídeo foi assistido por 3 segundos." | Verdade Provável Forte | Definição consagrada da Meta, usada no cálculo de hook rate por Motion (link acima) |
| ThruPlay (reprodução até o fim ou 15 segundos) | Reproduções até o fim (vídeos com menos de 15 s) ou por pelo menos 15 segundos | contagem | "Quantas vezes o vídeo foi assistido até 15 segundos ou até o fim." | Verdade Provável Forte | https://www.cometly.com/post/what-are-thruplays ; https://martech.org/?p=260351 |
| Taxa de retenção do anúncio (hold rate) | **Duas versões no mercado:** (a) ThruPlays ÷ Reproduções de 3 s × 100; (b) Reproduções de 15 s ÷ Reproduções de 3 s × 100 | % | "De quem parou para ver, X continuaram assistindo." | Fórmula: Verdade Provável Forte que existem as duas versões; nenhuma é "oficial" | (a) https://motionapp.com/glossary ; (b) https://motionapp.com/blog/key-creative-performance-metrics |

### 1.2 Métricas de página, checkout e venda (meio e fundo do funil)

| Nome completo (sigla) | Fórmula (numerador ÷ denominador) | Unidade | Tradução para leigo | Certeza | Fonte |
|---|---|---|---|---|---|
| Taxa de conversão da página (até o checkout) | IC ÷ LPV × 100 (definição padrão recomendada neste estudo) | % | "De cada 100 pessoas que viram a página, X clicaram em comprar." | Fórmula: Verdade Absoluta como identidade; a escolha do denominador é convenção (ver seção 2) | Dedução; o Google define conversão como conversões ÷ interações: https://support.google.com/google-ads/answer/2684489 |
| Taxa de conversão da página (até a venda) | Vendas ÷ LPV × 100 (ou ÷ sessões, no comércio eletrônico) | % | "De cada 100 pessoas que viram a página, X compraram." | idem | https://www.shopify.com/br/blog/taxa-de-conversao-de-e-commerce (pedidos ÷ sessões) |
| Início de finalização de compra (IC) | Número de vezes que o evento InitiateCheckout disparou (normalmente ao abrir o checkout da Hotmart/Kiwify/etc.) | contagem | "Quantas pessoas abriram a tela de pagamento." | Verdade Provável Forte (o momento exato do disparo depende da integração da plataforma com o pixel — confira na sua conta) | Padrão de eventos da Meta; implementação varia — Indeterminado por plataforma |
| Custo por início de finalização de compra | Investimento ÷ IC | R$ | "Quanto custou levar cada pessoa até a tela de pagamento." | Verdade Absoluta (identidade) | Derivada |
| Taxa de conversão do checkout | Vendas aprovadas ÷ IC × 100 | % | "De cada 100 que abriram a tela de pagamento, X pagaram." | Verdade Absoluta (identidade); a média de mercado é Bronze | https://baymard.com/lists/cart-abandonment-rate (abandono = 1 − conversão) |
| Taxa de abandono de checkout | 1 − (Vendas ÷ IC) | % | "De cada 100 que abriram o pagamento, X desistiram." | Verdade Absoluta | Baymard (link acima) |
| Taxa de aprovação do cartão | Transações aprovadas ÷ tentativas de pagamento com cartão × 100 | % | "De cada 100 tentativas no cartão, X foram aprovadas pelo banco." | Fórmula: Verdade Absoluta; referências: Bronze | https://herospark.com/guias/metricas-do-infoprodutor ; Kiwify declara clientes com "taxa de aprovação de cartão de mais de 90%" em https://kiwify.com.br/ |
| Vendas | Número de pedidos com pagamento **aprovado** (no relatório da plataforma de pagamento) | contagem | "Quantas compras foram pagas." | Verdade Absoluta como convenção recomendada | — |
| Vendas atribuídas pela Meta ("Compras" / resultados) | Compras que a Meta credita ao anúncio dentro da janela de atribuição | contagem | "Quantas vendas a Meta acha que vieram do anúncio." | Verdade Provável Forte | https://www.jonloomer.com/meta-ads-attribution-2026/ |
| Custo por aquisição / custo por venda (CPA) | Investimento em anúncios ÷ Vendas | R$ | "Quanto de anúncio foi gasto para cada venda." | Verdade Absoluta (identidade); Google: "dividing your total cost by the number in your 'Conversions' column" | https://support.google.com/google-ads/answer/6270625 |
| Custo de aquisição de cliente (CAC) | (Investimento em anúncios + demais custos de aquisição: gestor de tráfego, agência, ferramentas de marketing, comissões e salários de venda, criativos) ÷ Clientes **novos** | R$ | "Quanto custou, somando tudo, conquistar cada cliente novo." | Fórmula: Verdade Provável Forte (o que entra nos "demais custos" varia por empresa) | https://herospark.com/guias/metricas-do-infoprodutor ((mídia + custos de marketing) ÷ clientes novos); conceito de David Skok (forEntrepreneurs) |
| Ticket médio bruto (valor médio do pedido, AOV) | Faturamento bruto ÷ Número de vendas (pedidos) | R$ | "Em média, quanto cada comprador pagou." | Verdade Absoluta | https://herospark.com/guias/metricas-do-infoprodutor |
| Ticket médio líquido | Faturamento líquido de taxas ÷ Número de vendas | R$ | "Em média, quanto sobrou de cada venda depois das taxas." | Verdade Absoluta | Derivada |
| Faturamento bruto | Soma do valor pago pelos compradores (produto principal + order bump + upsell), antes de taxas | R$ | "Tudo o que os clientes pagaram." | Verdade Absoluta como convenção; atenção: juros de parcelamento pagos pelo comprador **não** são receita do produtor — Indeterminado como cada plataforma exibe isso no relatório | Hotmart cobra juros de parcelamento de 3,49% ao mês, repassáveis ao comprador: https://tactus.com.br/taxas-da-hotmart-para-produtor/ |
| Faturamento líquido (de taxas) | Faturamento bruto − taxas da plataforma (percentual + fixo por venda) − taxas de antecipação | R$ | "O que a plataforma deixa para dividir." | Verdade Absoluta | Hotmart: 9,9% + R$ 2,49 por venda (página oficial https://hotmart.com/pt-br, observada em 6/10/2026; até 20/09/2026 era 9,9% + R$ 1,00, segundo https://tactus.com.br/taxas-da-hotmart-para-produtor/); Kiwify: 8,99% + R$ 2,49 (página oficial https://kiwify.com.br/) |
| Comissão do produtor | Faturamento líquido de taxas − comissões de afiliados − comissões de coprodutores | R$ | "O que de fato cai na conta do dono do produto." | Verdade Provável Forte (estrutura); detalhes exatos do cálculo por plataforma: ver artigo "Como meu faturamento é calculado na Hotmart?" https://help.hotmart.com/pt-br/article/360011780352/como-sao-calculadas-as-comiss-es-na-hotmart- (não foi possível ler o corpo do artigo de forma automatizada) | Hotmart (link ao lado) |
| Retorno sobre o investimento em anúncios (ROAS) | Faturamento atribuído ÷ Investimento em anúncios | multiplicador (x) | "Para cada R$ 1 colocado em anúncio, voltaram R$ X em vendas (antes de taxas e custos)." | Verdade Absoluta | Google: "Conv. value / cost" https://support.google.com/google-ads/answer/13405059 ; Google Target ROAS: https://support.google.com/google-ads/answer/6309035 |
| Retorno sobre o investimento (ROI) | (Lucro gerado − Investimento) ÷ Investimento × 100 — ou seja, **Lucro líquido ÷ Investimento** | % | "Para cada R$ 1 investido, sobraram R$ X de lucro **além** do R$ 1 de volta." | Verdade Absoluta (definição financeira) | ROMI de Farris e colaboradores: (Receita incremental × Margem de contribuição − Gasto de marketing) ÷ Gasto de marketing: https://en.wikipedia.org/wiki/Return_on_marketing_investment |
| Retorno sobre o investimento em marketing (ROMI) | (Faturamento incremental × Margem de contribuição % − Gasto de marketing) ÷ Gasto de marketing | % ou x | idem ROI, aplicado a marketing | Verdade Provável Forte (definição de livro de referência) | https://en.wikipedia.org/wiki/Return_on_marketing_investment |
| Margem de contribuição (por venda) | Ticket − custos variáveis da venda (taxa da plataforma, impostos sobre a venda, comissão de afiliado/coprodutor, custo de entrega variável, reembolsos esperados) | R$ | "Quanto sobra de cada venda para pagar anúncio, equipe e lucro." | Verdade Absoluta (definição contábil) | https://herospark.com/guias/metricas-do-infoprodutor ; Farris (link ROMI) |
| Margem de contribuição percentual | Margem de contribuição ÷ Ticket × 100 | % | "De cada R$ 100 vendidos, sobram R$ X antes do anúncio." | Verdade Absoluta | idem |
| Lucro de mídia (lucro de contribuição após anúncio) | Faturamento × Margem de contribuição % − Investimento em anúncios = Investimento × (ROAS × Margem % − 1) | R$ | "Quanto sobrou depois de pagar taxas e anúncios." | Verdade Absoluta (álgebra) | Derivada |
| Lucro operacional | Lucro de mídia − custos fixos (equipe, ferramentas, gestor, aluguel etc.) | R$ | "O que realmente sobrou no mês." | Verdade Absoluta | Definição contábil |
| ROAS de equilíbrio (break-even ROAS) | 1 ÷ Margem de contribuição % (margem calculada **antes** do anúncio) | x | "O mínimo de retorno para não perder dinheiro com o anúncio." | Verdade Absoluta (álgebra: lucro de mídia = 0 ⇔ ROAS × m = 1) | https://herospark.com/guias/metricas-do-infoprodutor ("mínimo de equilíbrio = 1 ÷ margem de contribuição") |
| Custo por venda máximo aceitável (CPA máximo) | Margem de contribuição por venda (em R$) − lucro desejado por venda. No equilíbrio: CPA máximo = Ticket × Margem % | R$ | "O máximo que dá para pagar de anúncio por venda sem prejuízo." | Verdade Absoluta (álgebra) | Derivada; versão de mercado "ticket ÷ ROAS desejado" em https://herospark.com/guias/trafego-pago (equivalente: CPA alvo = Ticket ÷ ROAS alvo) |
| Taxa de aceitação do order bump | Pedidos com o order bump ÷ Pedidos do produto principal × 100 | % | "De cada 100 compradores, X aceitaram a oferta extra marcada no checkout." | Fórmula: Verdade Absoluta; referências: Bronze | https://www.samcart.com/blog/the-complete-guide-to-order-bumps |
| Taxa de aceitação do upsell | Compradores que aceitaram o upsell ÷ Compradores que **viram** a página de upsell (alternativa: ÷ compradores do principal) × 100 | % | "De cada 100 compradores que viram a oferta seguinte, X aceitaram." | Fórmula: Verdade Absoluta; o denominador varia por fonte (ver seção 2) | https://focus-digital.co/average-upsell-conversion-rate-2026-report/ (usa ÷ compradores do principal) |
| Taxa de aceitação do downsell | Aceites do downsell ÷ Pessoas que **recusaram** o upsell e viram o downsell × 100 | % | "De quem disse não à oferta maior, X aceitaram a menor." | Verdade Absoluta (definição lógica) | Derivada |
| Taxa de reembolso | Reembolsos ÷ Vendas do mesmo período de venda (coorte) × 100 | % | "De cada 100 vendas, X pediram o dinheiro de volta." | Fórmula: Verdade Absoluta. Direito legal mínimo de 7 dias para compras fora do estabelecimento: Verdade Absoluta | CDC, art. 49: https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm |
| Taxa de contestação (chargeback) | Contestações no cartão ÷ Transações de cartão liquidadas × 100 | % | "De cada 100 vendas no cartão, X foram contestadas no banco." | Fórmula: Verdade Absoluta. Limite Visa (programa VAMP): (fraudes reportadas + disputas) ÷ transações liquidadas; "excessivo" para lojista = 2,2%, reduzido para 1,5% em 1º/4/2026 — Verdade Provável Forte | https://www.chargebackgurus.com/blog/visa-announces-even-more-vamp-changes |
| Taxa de compensação de boleto | Boletos pagos ÷ Boletos gerados × 100 (mesma coorte de geração) | % | "De cada 100 boletos emitidos, X foram pagos." | Fórmula: Verdade Absoluta | — |
| Taxa de compensação do Pix | Pix pagos ÷ Pix gerados (QR Code/código emitido) × 100 | % | "De cada 100 Pix gerados, X foram pagos." | Fórmula: Verdade Absoluta | — |
| Taxa de recuperação de vendas | Vendas recuperadas (pagas após abandono de checkout, boleto/Pix pendente ou cartão recusado, via e-mail, WhatsApp, ligação) ÷ Oportunidades de recuperação × 100 | % | "De cada 100 compras que travaram, X foram salvas." | Fórmula: Verdade Absoluta; o que conta como "recuperada" depende da regra de atribuição da ferramenta — Indeterminado | — |
| Valor do tempo de vida do cliente (LTV) | Venda única: Ticket médio × Compras médias por cliente no horizonte (ex.: 12 meses); Assinatura: Receita mensal média ÷ Taxa mensal de cancelamento. **LTV de margem** = LTV × Margem de contribuição % | R$ | "Quanto um cliente deixa, em média, ao longo do tempo." | Verdade Provável Forte | https://herospark.com/guias/metricas-do-infoprodutor ; David Skok, SaaS Metrics 2.0 (forEntrepreneurs) |
| Relação LTV : CAC | LTV de margem ÷ CAC | x | "Quantas vezes o cliente devolve o que custou para conquistá-lo." | Fórmula: Verdade Absoluta; meta de 3:1 vem de empresas de software por assinatura — para infoproduto de venda única é Verdade Provável Fraca | David Skok via https://herospark.com/guias/metricas-do-infoprodutor |
| Retorno do CAC no tempo (payback) | CAC ÷ Margem de contribuição mensal por cliente | meses | "Em quantos meses o cliente paga o que custou." | Verdade Absoluta (fórmula) | idem |

### 1.3 Métricas de cadastro, lançamento e alto valor

| Nome completo (sigla) | Fórmula (numerador ÷ denominador) | Unidade | Tradução para leigo | Certeza | Fonte |
|---|---|---|---|---|---|
| Custo por cadastro (CPL, custo por lead) | Investimento em captação ÷ Cadastros novos | R$ | "Quanto custou cada pessoa que deixou o contato." | Verdade Absoluta | https://herospark.com/guias/metricas-do-infoprodutor |
| Taxa de conversão da página de captura | Cadastros ÷ LPV × 100 | % | "De cada 100 que viram a página, X deixaram o contato." | Verdade Absoluta | Derivada |
| Taxa de conversão de cadastro em venda | Vendas originadas dos cadastros ÷ Cadastros × 100 (na mesma coorte) | % | "De cada 100 contatos, X compraram." | Verdade Absoluta | Derivada |
| Faturamento por cadastro (receita por lead) | Faturamento da coorte ÷ Cadastros da coorte | R$ | "Cada contato captado valeu R$ X em vendas." | Verdade Absoluta | Derivada |
| CPL máximo | Faturamento por cadastro × Margem de contribuição % (equilíbrio) | R$ | "O máximo que dá para pagar por contato sem prejuízo." | Verdade Absoluta (álgebra) | Derivada |
| Taxa de presença no evento (show-up) | Participantes ao vivo (únicos) ÷ Inscritos × 100 | % | "De cada 100 inscritos, X apareceram na aula/live." | Fórmula: Verdade Absoluta | https://herospark.com/guias/metricas-do-infoprodutor |
| Taxa de conversão do lançamento sobre cadastros | Vendas do carrinho ÷ Cadastros totais do lançamento × 100 | % | "De cada 100 inscritos, X compraram." | Verdade Absoluta | Derivada |
| Taxa de conversão sobre presentes | Vendas ÷ Participantes ao vivo × 100 | % | "De cada 100 que assistiram, X compraram." | Verdade Absoluta (atenção: compradores que não assistiram entram no numerador — a taxa fica inflada; ver seção 2) | Derivada |
| Taxa de aplicação | Formulários de aplicação enviados ÷ LPV da página de aplicação × 100 | % | "De cada 100 que viram a página, X se candidataram." | Verdade Absoluta | Derivada |
| Taxa de qualificação | Aplicações qualificadas (atendem critérios de renda, momento, perfil) ÷ Aplicações × 100 | % | "De cada 100 candidatos, X têm perfil para comprar." | Verdade Absoluta (critério de "qualificado" é definido pela empresa) | Derivada |
| Taxa de agendamento | Reuniões agendadas ÷ Aplicações qualificadas (ou ÷ aplicações, se não houver filtro) × 100 | % | "De cada 100 candidatos bons, X marcaram a conversa." | Verdade Absoluta | Derivada |
| Taxa de comparecimento (show rate) | Reuniões realizadas ÷ Reuniões agendadas × 100 (remarcações contam uma vez, na data realizada) | % | "De cada 100 conversas marcadas, X aconteceram." | Verdade Absoluta | https://chilipiper.com/blog/how-to-handle-no-shows |
| Taxa de fechamento (close rate) | Vendas ÷ Reuniões realizadas (de venda) × 100 | % | "De cada 100 conversas feitas, X viraram venda." | Verdade Absoluta como convenção recomendada (há quem use ÷ cadastros: ver seção 2) | https://segmetrics.io/wp-content/uploads/Playbook-Sales-Call-Call-Optimization.pdf ; https://prospeo.io/s/average-sales-close-rate |
| Ciclo de vendas | Data da venda − Data do primeiro contato (cadastro ou aplicação); reporte a mediana | dias | "Quanto tempo, em média, uma pessoa leva de conhecer até comprar." | Verdade Absoluta | Derivada |
| Custo por reunião realizada | Investimento ÷ Reuniões realizadas | R$ | "Quanto custou cada conversa de venda que aconteceu." | Verdade Absoluta | Derivada |

### 1.4 Métricas de vídeo de vendas (VSL)

| Nome completo | Fórmula | Unidade | Tradução para leigo | Certeza | Fonte |
|---|---|---|---|---|---|
| Taxa de reprodução (play rate) | Reproduções iniciadas ÷ Sessões (ou carregamentos) da página × 100 | % | "De cada 100 que abriram a página, X apertaram o play / começaram a assistir." | Verdade Provável Forte (definição da Vidalytics; outras ferramentas podem usar carregamentos do player) | https://help.vidalytics.com/how-are-the-metrics-on-the-table-calculated |
| Retenção do vídeo no instante t | Espectadores ainda assistindo no instante t ÷ Espectadores que iniciaram × 100 | % | "De cada 100 que começaram, X ainda estavam assistindo no minuto t." | Verdade Absoluta (definição) | https://help.pandavideo.com/en-us/article/qcxqxz/ |
| Taxa de chegada ao pitch / à oferta | Espectadores que chegaram ao momento da oferta (ou ao botão de compra aparecer) ÷ Espectadores que iniciaram × 100 | % | "De cada 100 que começaram o vídeo, X ficaram até a hora do preço." | Verdade Provável Forte (Panda Video chama de retenção no ponto-alvo / pitch) | https://help.pandavideo.com/en-us/article/qcxqxz/ |
| Engajamento médio do vídeo | Tempo total assistido ÷ (Reproduções × Duração do vídeo) | % | "Em média, as pessoas assistiram X% do vídeo." | Verdade Provável Forte | https://help.vidalytics.com/how-are-the-metrics-on-the-table-calculated |
| Conversão sobre quem chegou ao pitch | IC (ou vendas) ÷ Espectadores que chegaram ao pitch × 100 | % | "De quem ouviu a oferta, X clicaram para comprar." | Verdade Absoluta (definição) | Derivada |
| Conversão do vídeo (Vidalytics) | Conversões ÷ Reproduções únicas × 100 | % | "De cada 100 que assistiram, X compraram." | Verdade Provável Forte | https://help.vidalytics.com/how-are-the-metrics-on-the-table-calculated |

**Identidade útil para a página com vídeo de vendas (Verdade Absoluta):**
Conversão da página (IC ÷ LPV) = Taxa de reprodução × Taxa de chegada ao pitch × (IC ÷ chegaram ao pitch), **desde que** todos os IC venham de quem chegou ao pitch (se o botão aparece antes ou se há botão fixo, acrescente um termo de "IC sem pitch").

### 1.5 Faixas de prazo e janelas que afetam as métricas

| Item | Valor | Certeza | Fonte |
|---|---|---|---|
| Janela de atribuição padrão da Meta | 7 dias após clique no link + 1 dia após "engajamento" (engage-through) + 1 dia após visualização | Verdade Provável Forte | https://www.jonloomer.com/meta-ads-attribution-2026/ |
| Mudança de março de 2026 na Meta | "Clique" para atribuição passou a significar apenas clique no link; curtidas, comentários, salvamentos, compartilhamentos e visualizações engajadas de vídeo foram para a nova categoria "engage-through" (1 dia) | Verdade Provável Forte (duas fontes independentes) | https://www.jonloomer.com/meta-ads-attribution-2026/ ; https://www.dataslayer.ai/blog/meta-attribution-change-2026-what-engage-through-attribution-is-and-why-your-numbers-look-different (data de anúncio: 3/3/2026) |
| Limite do vídeo para "engajamento" na Meta | Visualizações de 5 segundos ou mais (antes, 10 segundos) | Verdade Provável Fraca (uma fonte) | dataslayer (link acima) |
| Janelas removidas da API da Meta | 7 dias visualização e 28 dias visualização deixaram de ser retornadas a partir de 12/1/2026 | Verdade Absoluta (blog oficial de desenvolvedores) | https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/ |
| Data em que a Meta registra a conversão | Na data da impressão/clique do anúncio, não na data da compra | Verdade Provável Forte | https://www.jonloomer.com/are-ads-manager-results-too-good-to-be-true/ |
| Data em que o Google registra a conversão | "calculated based on the time of the click, not the time of the conversion" | Verdade Absoluta | https://support.google.com/google-ads/answer/6270625 |
| Janela padrão do Google Ads | 30 dias após clique (ajustável de 1 a 90); 1 dia após visualização; 3 dias após visualização engajada de vídeo | Verdade Absoluta | https://support.google.com/google-ads/answer/3123169 |
| Atraso de relatório do Google | Até 24 a 48 horas | Verdade Absoluta | https://support.google.com/google-ads/answer/6270625 |
| Fase de aprendizado da Meta | Cerca de 50 eventos de otimização após a última edição significativa (referência comum: em 7 dias) | Verdade Provável Forte | https://www.jumpfly.com/blog/what-can-you-learn-from-the-meta-learning-phase/ |
| Prazo legal de arrependimento | 7 dias a contar da assinatura ou do recebimento | Verdade Absoluta | CDC art. 49: https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm |
| Prazo de recebimento na Kiwify | Cartão em 15 dias; boleto e Pix em 2 dias | Verdade Provável Forte (página oficial, pode mudar) | https://kiwify.com.br/ |


---

## 2. Divergências de definição e definição padrão recomendada

Regra geral para a skill: **toda taxa tem que declarar o numerador, o denominador, a fonte do dado (Meta, Google, plataforma de pagamento, ferramenta de vídeo) e o período.** A maior parte das brigas entre gestor de tráfego e cliente vem de denominadores diferentes, não de números errados.

### D1. Taxa de cliques: todos os cliques ou cliques no link?
- **Divergência:** A Meta mostra "CTR (todos)" (qualquer toque no anúncio, inclusive curtidas e expandir imagem) e "CTR (taxa de cliques no link)". O CTR (todos) costuma ser bem maior e não indica tráfego. (Verdade Provável Forte — https://www.jonloomer.com/facebook-clicks/)
- **Padrão recomendado:** CTR do link = Cliques no link ÷ Impressões.
- **Quando usar a alternativa:** CTR (todos) só para avaliar engajamento de anúncio de reconhecimento de marca ou de conteúdo. Cliques de saída ÷ impressões ("CTR de saída") quando houver muitos cliques no link que não saem da Meta (por exemplo, formulário instantâneo, mensagem).

### D2. Custo por clique: todos ou no link?
- **Padrão recomendado:** CPC do link = Investimento ÷ Cliques no link. Para venda, ainda melhor é o **custo por visualização da página de destino**, porque elimina cliques que não carregaram a página.
- **Alternativa:** CPC (todos) apenas para comparar com relatórios antigos.

### D3. Taxa de conversão da página: cliques, visualizações da página, sessões ou visitantes únicos?
- **Divergência:** O Google define conversão como conversões ÷ interações (cliques) — https://support.google.com/google-ads/answer/2684489. A Shopify (comércio eletrônico) usa pedidos ÷ sessões e alerta que usar usuários únicos infla a taxa — https://www.shopify.com/br/blog/taxa-de-conversao-de-e-commerce. A HeroSpark usa vendas ÷ visitantes únicos — https://herospark.com/guias/metricas-do-infoprodutor. No mercado de infoprodutos, muita gente divide vendas por **cliques no link** do Meta. (Verdade Absoluta que as definições diferem.)
- **Consequência:** com connect rate de 75%, a mesma página parece 25% pior se o denominador for cliques no lugar de visualizações da página.
- **Padrão recomendado:** para isolar a **página**, use IC ÷ LPV (página até o checkout) e Vendas ÷ IC (checkout). Para a visão "ponta a ponta" use Vendas ÷ LPV.
- **Quando usar a alternativa:** Vendas ÷ Cliques no link quando não houver LPV confiável (pixel quebrado); Pedidos ÷ Sessões (Google Analytics) quando a análise misturar tráfego de várias fontes (comércio eletrônico).

### D4. Fonte da venda: Meta, Google ou plataforma de pagamento?
- **Divergência (por que nunca bate):**
  1. Janela de atribuição: Meta conta compras até 7 dias após clique no link, 1 dia após engajamento e 1 dia após visualização (padrão 2026) — https://www.jonloomer.com/meta-ads-attribution-2026/. Google: 30 dias após clique por padrão — https://support.google.com/google-ads/answer/3123169. A plataforma de pagamento conta todas as vendas, de qualquer origem.
  2. Data de registro: a Meta lança a conversão na data da impressão/clique (https://www.jonloomer.com/are-ads-manager-results-too-good-to-be-true/); o Google, na data do clique (https://support.google.com/google-ads/answer/6270625); a plataforma de pagamento, na data da aprovação. Resultado: o "ontem" da Meta continua mudando por até 7 dias.
  3. Visualização sem clique: só a Meta enxerga; ferramentas de rastreamento por parâmetros de link não (https://www.jonloomer.com/meta-ads-conversion-results/).
  4. Dupla contagem: Meta e Google podem reivindicar a mesma venda; pixel + API de conversões sem desduplicação contam duas vezes.
  5. Conversões modeladas (estimadas) pela Meta quando há perda de sinal (iOS, bloqueadores).
  6. Status do pedido: a Meta pode receber o evento "Purchase" na geração do boleto/Pix (dependendo da integração), a plataforma só conta o pago. Reembolsos não são descontados na Meta.
  7. Mudança de definição em março de 2026: série histórica da Meta não é comparável antes/depois; recomenda-se nova linha de base a partir de meados de março de 2026 — https://www.dataslayer.ai/blog/meta-attribution-change-2026-what-engage-through-attribution-is-and-why-your-numbers-look-different.
- **Padrão recomendado:** **Vendas, faturamento e reembolsos vêm da plataforma de pagamento** (Hotmart, Kiwify, Eduzz, Ticto, Greenn, loja). Os dados de mídia (impressões, cliques, LPV, investimento) vêm da Meta/Google. As "compras atribuídas pela Meta" ficam numa coluna separada, usada para **comparar anúncios entre si**, nunca para somar faturamento.
- **ROAS principal da planilha = "ROAS total" (também chamado de MER — razão de eficiência de marketing, no mercado norte-americano):** Faturamento total da plataforma ÷ Investimento total em anúncios. É o que o dono do negócio sente no caixa.
- **Alternativa:** ROAS atribuído pela Meta para decidir qual criativo/conjunto escalar; ROAS por parâmetros de link (UTM) quando há vários canais.

### D5. ROAS sobre faturamento bruto, líquido de taxas ou comissão do produtor?
- **Divergência:** Meta e Google calculam ROAS sobre o valor de conversão enviado pelo pixel (normalmente o preço cheio, às vezes com juros de parcelamento). O produtor recebe a comissão, que pode ser 15–20% menor (taxa da plataforma) ou muito menor (afiliados, coprodução).
- **Exemplo (Verdade Absoluta, aritmética):** produto de R$ 297 na Hotmart com 9,9% + R$ 2,49: taxa = R$ 31,89; líquido = R$ 265,11 (89,3% do bruto). Um "ROAS 2,0 bruto" é um "ROAS 1,79 líquido".
- **Padrão recomendado:** reportar **dois** ROAS: ROAS bruto (comparável com a Meta e com o mercado) e **ROAS líquido** = Comissão do produtor ÷ Investimento (é o que decide lucro). O ROAS de equilíbrio deve ser calculado sobre a mesma base usada no ROAS.
- **Regra de consistência:** se o ROAS é bruto, a margem do equilíbrio inclui as taxas como custo variável; se o ROAS é líquido, a margem já exclui as taxas. Misturar as bases é o erro mais comum.

### D6. ROI versus ROAS (a confusão brasileira)
- **Divergência:** No mercado brasileiro de infoprodutos é muito comum chamar de "ROI" o que é ROAS (faturamento ÷ investimento), por exemplo "ROI 3" significando "faturei 3 vezes o que investi". (Verdade Popular sem Validação quanto à frequência do uso; Verdade Absoluta quanto ao fato de ser tecnicamente incorreto.)
- **Definição correta:** ROI = (Lucro − Investimento) ÷ Investimento. O livro de referência de Farris e colaboradores mostra o mesmo exemplo das duas formas: gasto de 100 mil e receita de 500 mil é "5,0" como razão de receita, mas, com margem de 60%, o benefício líquido é 2 por real gasto — https://en.wikipedia.org/wiki/Return_on_marketing_investment.
- **ROI em porcentagem versus multiplicador:** ROI de 100% = lucro igual ao investimento = "dobrou o dinheiro". Multiplicador de retorno (retorno total ÷ investimento) = 1 + ROI. Exemplo: investiu R$ 10 mil, voltou R$ 25 mil de margem → multiplicador 2,5x, ROI = 150%.
- **Padrão recomendado:** na planilha, **nunca usar a palavra ROI para faturamento ÷ investimento.** Usar "ROAS" (faturamento ÷ anúncio) e "ROI" ou "lucro por real investido" (lucro ÷ investimento total). Quando o cliente disser "ROI", a skill deve perguntar ou exibir os dois.

### D7. Custo por aquisição (CPA) versus custo de aquisição de cliente (CAC)
- **Divergência:** CPA = só mídia ÷ vendas (Google: custo ÷ conversões — https://support.google.com/google-ads/answer/6270625). CAC = mídia + demais custos de aquisição ÷ clientes **novos** (https://herospark.com/guias/metricas-do-infoprodutor). Algumas empresas incluem custos fixos inteiros (equipe toda) no CAC; outras só os custos diretos de marketing e vendas.
- **Padrão recomendado:** CPA = investimento em anúncios ÷ vendas (aprovadas, da plataforma). CAC "pleno" = (anúncios + gestor/agência + ferramentas de marketing + criativos + salários e comissões de pré-venda e venda) ÷ clientes novos. Custos fixos não ligados à aquisição (suporte, produção do curso, administrativo) ficam fora do CAC e entram no lucro operacional.
- **Alternativa:** "CAC de mídia" (= CPA por cliente novo) quando a empresa não tem custos de aquisição além de anúncios. Em funis de alto valor, o CAC pleno é obrigatório porque a comissão do vendedor pode ser maior que o anúncio.
- **Nota:** venda ≠ cliente. Um cliente que compra principal + order bump + upsell é 1 cliente e 1 pedido (ou 3 transações, dependendo da plataforma). Defina "venda" = pedido do produto principal.

### D8. Taxa de aceitação do upsell: sobre quem comprou ou sobre quem viu?
- **Divergência:** relatórios agregados usam aceites ÷ compradores do principal (https://focus-digital.co/average-upsell-conversion-rate-2026-report/). Mas nem todo comprador vê o upsell (boleto/Pix pendente, fechar a aba, falha de "compra com um clique").
- **Padrão recomendado:** aceites ÷ compradores que **viram** a página de upsell (diagnóstico da oferta), mais a **taxa de exibição do upsell** = viram ÷ compradores do principal (diagnóstico técnico). O produto das duas dá a versão "÷ compradores".

### D9. Taxa de conversão de lançamento: sobre cadastros, sobre presentes, sobre o grupo?
- **Padrão recomendado:** Vendas ÷ Cadastros totais da coorte do lançamento. Reportar também por camada: cadastros → entraram no grupo (WhatsApp/Telegram) → assistiram ao vivo → foram à página de vendas → compraram. "Vendas ÷ presentes" infla o número porque inclui compradores que nunca assistiram.

### D10. Taxa de fechamento: sobre reuniões realizadas, agendadas ou cadastros?
- **Divergência:** a literatura de vendas B2B distingue "close rate" (sobre todos os cadastros) e "win rate" (sobre oportunidades qualificadas) — https://prospeo.io/s/average-sales-close-rate. No alto valor de infoprodutos, "taxa de fechamento" quase sempre significa vendas ÷ calls realizadas — https://segmetrics.io/wp-content/uploads/Playbook-Sales-Call-Call-Optimization.pdf.
- **Padrão recomendado:** Taxa de fechamento = Vendas ÷ Reuniões de venda **realizadas**. Exibir também "conversão ponta a ponta" = Vendas ÷ Aplicações.

### D11. Taxa de compensação de boleto/Pix: por data de geração ou por data de pagamento?
- **Padrão recomendado:** por **coorte de geração** (boletos gerados na semana X ÷ quantos deles foram pagos até o vencimento + 2 dias úteis). Dividir "pagos hoje" por "gerados hoje" mistura coortes e erra em dias de pico (lançamentos).

### D12. Taxa de reembolso: por data de reembolso ou por data da venda?
- **Padrão recomendado:** por coorte de venda (vendas do mês X reembolsadas até 30 dias depois do fim da garantia). A taxa "reembolsos do mês ÷ vendas do mês" fica artificialmente baixa em meses de crescimento e alta em meses de queda.

### D13. Taxa de retenção do anúncio (hold rate)
- **Divergência:** ThruPlays ÷ reproduções de 3 s (https://motionapp.com/glossary) versus reproduções de 15 s ÷ reproduções de 3 s (https://motionapp.com/blog/key-creative-performance-metrics). Para vídeos menores que 15 s as duas diferem (ThruPlay conta conclusão).
- **Padrão recomendado:** ThruPlays ÷ reproduções de 3 s (disponível nativamente em qualquer conta). Registrar a fórmula na planilha.

### D14. Connect rate: cliques no link ou cliques de saída?
- **Padrão recomendado:** LPV ÷ Cliques no link (colunas disponíveis em todas as contas, linguagem do mercado brasileiro). Jon Loomer usa LPV ÷ cliques de saída (https://www.jonloomer.com/qvt/quality-click-rate-custom-metric/), que fica alguns pontos maior e é melhor quando o anúncio tem cliques no link que não saem da Meta.

### D15. LTV de receita versus LTV de margem
- **Padrão recomendado:** LTV de margem (LTV × margem de contribuição %) para comparar com CAC. O LTV de receita comparado com CAC superestima a saúde do negócio.

---

## 3. Árvore de diagnóstico de gargalo

### 3.1 Princípios
1. **Métrica de saída (resultado)** = o que o negócio quer: lucro, faturamento, vendas, ROAS. Não se mexe diretamente nela.
2. **Métricas de entrada (alavancas)** = CPM, CTR do link, connect rate, conversão da página, conversão do checkout, ticket, taxa de compensação, show rate, fechamento. São o que o time consegue mudar.
3. **Métrica norte recomendada para o produtor:** **lucro de contribuição após mídia** no período (= comissão do produtor − investimento em anúncios − outros custos variáveis), acompanhado do **CPA versus CPA máximo**. ROAS sozinho não é métrica norte porque ignora escala: ROAS 4 com R$ 1 mil de investimento lucra menos que ROAS 2 com R$ 50 mil. (Raciocínio: Verdade Absoluta; escolha de métrica norte: recomendação do estudo.)
4. **Métricas de vaidade** = fazem parecer bem mas não orientam decisão (https://www.tableau.com/learn/articles/vanity-metrics): alcance, impressões, CTR (todos), curtidas, seguidores, número de cadastros sem conversão em venda, "faturamento" sem descontar reembolso e taxas, compras atribuídas pela Meta somadas com as do Google. **Métricas de decisão** = CPA versus CPA máximo, ROAS versus ROAS de equilíbrio, conversão de cada etapa, custo por LPV, taxa de compensação.
5. **Regra de ouro do diagnóstico:** compare cada taxa (a) com o próprio histórico do funil (melhor referência), (b) com a meta calculada pela economia do produto, (c) só por último com benchmark de mercado. Benchmarks de mercado são fracos (seção 5).
6. **Diagnostique de cima para baixo, mas conserte onde o impacto é maior** (seção 4): uma etapa ruim no fim do funil (checkout) afeta todo o tráfego já pago.

### 3.2 Árvore de decisão (funil perpétuo com página ou vídeo de vendas)

```
SINTOMA: CPA acima do CPA máximo (ou ROAS abaixo do ROAS de equilíbrio) por 7 dias, com volume mínimo (seção 6)
│
├─ 0. Antes de tudo: o dado é confiável?
│   ├─ Vendas da plataforma vs compras da Meta divergem > 30%? → checar pixel, API de conversões, desduplicação, evento Purchase disparando em boleto/Pix gerado
│   ├─ LPV = 0 ou connect rate > 100%? → pixel ausente ou duplicado na página
│   └─ Mudança recente de atribuição/janela? → não comparar períodos diferentes
│
├─ 1. CUSTO DE ATENÇÃO: CPM subiu ≥ 25% vs média de 4 semanas?
│   ├─ Sazonalidade (Black Friday, fim de ano, eleições, datas de lançamento de concorrentes)? → aceitar, ajustar meta de CPA ou pausar escala
│   ├─ Frequência alta (> 2,5–3 em 7 dias em público frio; Verdade Popular sem Validação) e CTR caindo? → fadiga de criativo: novos criativos
│   ├─ Público muito restrito (remarketing pequeno, segmentação estreita)? → abrir público / Advantage+
│   └─ CTR e taxa de gancho baixos junto com CPM alto? → leilão penaliza baixa taxa de ação estimada / qualidade (Valor total = lance × taxa de ação estimada + qualidade do anúncio; Verdade Provável Forte — https://www.dotidot.io/post/meta-ads-auction-how-facebook-decides-which-ads-win) → criativo
│
├─ 2. INTERESSE: CTR do link abaixo da meta do histórico?
│   ├─ Taxa de gancho baixa (< ~25%; Verdade Popular sem Validação) → primeiros 3 segundos: imagem, frase de abertura, legenda
│   ├─ Gancho bom, hold rate baixo → corpo do anúncio não sustenta; promessa não clara
│   ├─ Gancho e hold bons, CTR baixo → chamada para ação fraca, oferta pouco clara no anúncio, formato/posicionamento (Audience Network inflando impressões)
│   └─ CTR (todos) alto e CTR do link baixo → anúncio gera curiosidade/engajamento mas não clique: reforçar chamada para ação
│
├─ 3. CHEGADA: connect rate (LPV ÷ cliques no link) < 70–80%?  (referência de Jon Loomer; Verdade Provável Fraca)
│   ├─ Página lenta no celular / navegador interno do Instagram → peso de imagens, vídeo com carregamento automático pesado, scripts, hospedagem
│   ├─ Posicionamentos de baixa qualidade (Audience Network, Reels com clique acidental) → excluir posicionamentos e comparar connect por posicionamento
│   ├─ Pixel disparando tarde (abaixo da dobra / após script lento) → mover o pixel para o topo
│   └─ Redirecionamentos (encurtador, página intermediária) → link direto
│
├─ 4. PÁGINA: conversão da página (IC ÷ LPV) abaixo do histórico?
│   ├─ Página com vídeo de vendas:
│   │   ├─ Play rate baixo → miniatura, reprodução automática sem som, posição do vídeo, carregamento do player
│   │   ├─ Retenção despenca nos primeiros 60 s → gancho/abertura do vídeo
│   │   ├─ Chegada ao pitch baixa → vídeo longo/lento no meio; testar botão atrasado ou versão mais curta
│   │   └─ Chegada ao pitch boa, IC ÷ chegaram baixo → oferta, preço, garantia, prova, coerência com o anúncio
│   ├─ Página escrita: rolagem/mapa de calor → onde param; título incoerente com o anúncio (mensagem quebrada)
│   └─ Público errado (CTR alto com curiosidade, conversão baixa) → anúncio promete outra coisa: alinhar promessa anúncio→página
│
├─ 5. CHECKOUT: conversão do checkout (vendas ÷ IC) abaixo do histórico?
│   ├─ Abandono antes de preencher → preço total surpresa, parcelamento escondido, juros; 40% dos abandonos citam custos extras, 17% processo longo, 18% cadastro obrigatório (Baymard; comércio eletrônico; Verdade Provável Forte para e-commerce, Fraca para infoproduto) — https://baymard.com/lists/cart-abandonment-rate
│   ├─ Muitos cartões recusados (aprovação < ~85%) → antifraude, gateway, oferecer Pix, compra com um clique
│   ├─ Muitos boletos/Pix gerados e não pagos → taxa de compensação (seção 5); recuperação por WhatsApp/e-mail; tempo de expiração do Pix
│   └─ Checkout lento/erro no celular, campos demais, idioma/moeda errada
│
├─ 6. VALOR POR COMPRADOR: ticket médio caiu?
│   ├─ Aceitação do order bump caiu → bump pouco relacionado, preço alto vs principal (> ~30–50% do principal; Popular), texto da caixa
│   ├─ Exibição do upsell caiu → falha técnica de compra com um clique, compradores de boleto/Pix não veem
│   └─ Aceitação do upsell/downsell caiu → oferta, preço, vídeo do upsell
│
└─ 7. PÓS-VENDA: vendas boas mas lucro ruim?
    ├─ Reembolso subiu → promessa exagerada no anúncio/página, público errado, entrega fraca, afiliado agressivo
    ├─ Chargeback subindo (próximo de 1% das transações de cartão) → fraude, descrição na fatura, comunicação de acesso
    └─ Taxas/juros/antecipação comendo margem → revisar prazo de recebimento e repasse de juros
```

### 3.3 Ramos específicos por tipo de funil

**Geração de cadastros / lançamento**
- CPL alto: decompor CPL = CPM ÷ (1.000 × CTR do link × connect rate × conversão da página de captura) (Verdade Absoluta). Ataca-se a mesma árvore 1→4.
- CPL bom e conversão em venda ruim → **qualidade do cadastro**: origem (público/ criativo "isca" muito amplo), taxa de entrada no grupo, presença no evento, aquecimento.
- Presença baixa → lembretes (e-mail, WhatsApp, SMS), horário, intervalo cadastro→evento, promessa do evento.
- Presença boa e vendas ruins → pitch/oferta do evento, abertura de carrinho, prova, escassez real.
- Indicador de decisão: **faturamento por cadastro** versus **CPL** (o cadastro só vale se faturamento por cadastro × margem > CPL).

**Alto valor (aplicação → pré-vendedor → vendedor)**
- Cadeia: LPV → aplicação → qualificada → agendada → realizada → venda.
- Muitas aplicações e poucas qualificadas → anúncio/página atraindo público sem poder de compra: incluir preço ou faixa de investimento na página, perguntas filtro.
- Show rate baixo → intervalo agendamento→reunião longo (agendar em até 24–72 h; Popular), sem confirmação, sem conteúdo de pré-reunião; reuniões de 30 min têm 12% mais comparecimento que de 60 min segundo estudo do LinkedIn citado pela Chili Piper (Verdade Provável Fraca) — https://chilipiper.com/blog/how-to-handle-no-shows.
- Show rate bom e fechamento baixo → qualificação (pré-vendedor deixando passar), roteiro, objeções de preço/tempo, oferta de pagamento.
- Indicador de decisão: custo por reunião realizada versus (taxa de fechamento × margem por venda).

**Comércio eletrônico**
- Cadeia: sessões → visualização de produto → adicionar ao carrinho → IC → compra. Mesmos ramos 1→6, com frete e prazo de entrega como principais causas de abandono (Baymard).
- Recompra (LTV) muda o CPA máximo: CPA máximo pode usar a margem do LTV de 90 ou 180 dias, se o caixa suportar.

### 3.4 Sinais combinados (padrões de diagnóstico rápido)

| Padrão observado | Leitura mais provável | Certeza |
|---|---|---|
| CPM ↑, CTR =, conversões = | Leilão mais caro (sazonal/concorrência); problema é custo, não funil | Verdade Provável Forte (lógica da decomposição) |
| CPM =, CTR ↓, frequência ↑ | Fadiga de criativo | Verdade Provável Forte (lógica) / limiares: Popular |
| CTR ↑ muito, conversão da página ↓ | Criativo "caça-clique" ou desalinhado com a oferta | Verdade Provável Fraca |
| Connect rate ↓ só em um posicionamento | Cliques acidentais/baixa qualidade naquele posicionamento | Verdade Provável Forte |
| IC ↑, vendas = | Problema no checkout (pagamento, preço final, recusas) | Verdade Absoluta (aritmética da etapa) |
| Vendas no cartão =, vendas no boleto/Pix ↓ | Compensação caiu ou recuperação parou | Verdade Absoluta (aritmética) |
| Vendas Meta ↑, vendas plataforma = | Atribuição (visualização, engajamento, duplicidade) e não venda real | Verdade Provável Forte |
| ROAS ↑ ao reduzir verba | Normal: escala tem retorno decrescente; não concluir que "menos verba é melhor" sem olhar o lucro absoluto | Verdade Provável Forte |

---

## 4. Decomposição multiplicativa do faturamento e simulação de cenários

### 4.1 A fórmula e a prova

Faturamento = Investimento ÷ CPM × 1.000 × CTR do link × Connect rate × Conversão da página × Conversão do checkout × Ticket médio

Prova (cada fator cancela o denominador do anterior — **Verdade Absoluta**, identidade algébrica):

- Investimento ÷ CPM × 1.000 = Investimento ÷ (Investimento ÷ Impressões) = **Impressões**
- × CTR do link (Cliques no link ÷ Impressões) = **Cliques no link**
- × Connect rate (LPV ÷ Cliques no link) = **LPV**
- × Conversão da página (IC ÷ LPV) = **IC**
- × Conversão do checkout (Vendas ÷ IC) = **Vendas**
- × Ticket médio (Faturamento ÷ Vendas) = **Faturamento**

Consequências diretas (todas Verdade Absoluta):
- ROAS = Faturamento ÷ Investimento = (1.000 ÷ CPM) × CTR × Connect × Página × Checkout × Ticket. **O investimento some: o ROAS não depende do tamanho da verba, só dos fatores.** (Na prática os fatores pioram quando a verba sobe — ver 4.4.)
- CPA = CPM ÷ (1.000 × CTR × Connect × Página × Checkout).
- CPC do link = CPM ÷ (1.000 × CTR); custo por LPV = CPC ÷ Connect; custo por IC = custo por LPV ÷ Página.

**Condições para a identidade valer na planilha (onde ela quebra):**
1. Todos os números do mesmo período e da mesma fonte de tráfego. Se "Vendas" vier da plataforma (inclui orgânico, e-mail, afiliados, compras diretas pelo link do checkout) e o resto vier da Meta, a cadeia não fecha. Solução: calcular a cadeia com **vendas do tráfego pago** (rastreadas por parâmetro de link/UTM ou atribuídas) e reportar à parte uma linha de "vendas de outras origens".
2. Pessoas que pulam etapas (vão direto ao checkout por link salvo; voltam dias depois sem clicar em anúncio) fazem a conversão "da etapa" parecer maior. Isso não invalida o diagnóstico, mas exige olhar as taxas como **taxas de passagem médias**, não probabilidades individuais.
3. Ticket médio deve incluir order bump e upsell para fechar com o faturamento. Para diagnosticar, abra o ticket: **Ticket médio por comprador = Preço do principal + (Aceitação do bump × Preço do bump) + (Exibição do upsell × Aceitação do upsell × Preço do upsell) + (Exibição do downsell × Aceitação do downsell × Preço do downsell)** (Verdade Absoluta).
4. Para boleto e Pix, abra o checkout: **Conversão do checkout = (Pedidos gerados ÷ IC) × Taxa de pagamento ponderada**, onde a taxa de pagamento ponderada = Σ (participação do meio × compensação do meio); cartão tem compensação = aprovação (Verdade Absoluta).
5. Para página com vídeo: **Conversão da página = Play rate × Chegada ao pitch × (IC ÷ chegaram ao pitch)** (Verdade Absoluta quando todo IC passa pelo pitch).
6. Faturamento para lucro: **Lucro de mídia = Faturamento × Margem de contribuição % − Investimento** (Verdade Absoluta).

Versões para outros funis (todas identidades — Verdade Absoluta):
- **Captação de cadastros:** Cadastros = Investimento ÷ CPM × 1.000 × CTR × Connect × Conversão da página de captura → CPL = CPM ÷ (1.000 × CTR × Connect × Conversão da captura).
- **Lançamento:** Faturamento = Cadastros × Taxa de presença (ou de engajamento) × Conversão dos presentes × Ticket + vendas de não presentes. Forma mais segura: Faturamento = Cadastros × Faturamento por cadastro.
- **Alto valor:** Vendas = LPV × Aplicação × Qualificação × Agendamento × Comparecimento × Fechamento; Faturamento = Vendas × Ticket (atenção: em alto valor o "ticket" pode ser parcelado/recorrente; registre valor contratado e valor recebido).
- **Comércio eletrônico:** Pedidos = Sessões × (Visualização de produto ÷ Sessões) × (Carrinho ÷ Visualização de produto) × (IC ÷ Carrinho) × (Pedidos ÷ IC).

### 4.2 Como usar para simular cenários (exemplo numérico)

Premissas do caso-base (fictício, para ilustrar a mecânica): Investimento R$ 10.000; CPM R$ 40; CTR do link 1,2%; Connect 75%; Conversão da página (IC ÷ LPV) 8%; Checkout (vendas ÷ IC) 40%; Ticket R$ 297. Margem de contribuição de 83,3% (taxa Hotmart 9,9% + R$ 2,49 = R$ 31,89 e imposto estimado de 6% = R$ 17,82; sem reembolso). Resultado: 250.000 impressões → 3.000 cliques → 2.250 LPV → 180 IC → 72 vendas → R$ 21.384; ROAS 2,14; CPA R$ 138,89; ROAS de equilíbrio 1,20; CPA máximo R$ 247,29; lucro de mídia R$ 7.805.

| Cenário (uma alavanca por vez) | Vendas | Faturamento | ROAS | CPA | Lucro de mídia |
|---|---|---|---|---|---|
| Base | 72 | R$ 21.384 | 2,14 | R$ 138,89 | R$ 7.805 |
| CPM −10% (R$ 36) | 80 | R$ 23.760 | 2,38 | R$ 125,00 | R$ 9.783 |
| CTR +25% (1,2% → 1,5%) | 90 | R$ 26.730 | 2,67 | R$ 111,11 | R$ 12.256 |
| Connect +13% (75% → 85%) | 81,6 | R$ 24.235 | 2,42 | R$ 122,55 | R$ 10.179 |
| Página +25% (8% → 10%) | 90 | R$ 26.730 | 2,67 | R$ 111,11 | R$ 12.256 |
| Checkout +25% (40% → 50%) | 90 | R$ 26.730 | 2,67 | R$ 111,11 | R$ 12.256 |
| Ticket +10% (bump/upsell: R$ 326,70) | 72 | R$ 23.522 | 2,35 | R$ 138,89 | R$ 9.585 |
| CTR, página e checkout +25% juntos | 140,6 | R$ 41.766 | 4,18 | R$ 71,11 | R$ 24.775 |
| Escala: verba dobra (R$ 20.000) e CPM sobe 20% | 120 | R$ 35.640 | 1,78 | R$ 166,67 | R$ 9.675 |

Leituras (Verdade Absoluta pela álgebra):
1. **Num produto de fatores, a mesma melhoria relativa em qualquer fator dá o mesmo ganho relativo de faturamento.** +25% no CTR, na página ou no checkout dão exatamente o mesmo resultado. Portanto, "qual etapa importa mais" não se responde pela posição no funil, e sim por **qual fator tem mais espaço de melhoria relativa, mais barato e mais rápido**.
2. Melhorias se **multiplicam**: três melhorias de 25% geram 1,25³ = +95% de faturamento e quase triplicam o lucro de mídia (porque o investimento fica fixo).
3. Ticket (bump/upsell) melhora faturamento sem mexer no CPA; melhora o lucro mas não ajuda o algoritmo a achar compradores.
4. Escalar verba com CPM subindo reduz ROAS, mas pode **aumentar o lucro absoluto** (R$ 9.675 > R$ 7.805). Decidir escala por lucro, não por ROAS.

### 4.3 Como achar a alavanca de maior impacto (procedimento para a skill)

1. Para cada fator, calcular o **potencial relativo** = (referência ÷ atual) − 1, onde referência = melhor média de 7 dias dos últimos 90 dias do próprio funil (preferência) ou meta interna; benchmark de mercado só se não houver histórico.
2. Ganho potencial de lucro do fator i = Faturamento × potencial_i × Margem %. (Como o investimento é fixo, todo o ganho de faturamento vira lucro.)
3. Ordenar por ganho potencial ÷ esforço/custo estimado (criativo novo é barato e rápido; reescrever vídeo de vendas é caro e lento; trocar checkout é médio).
4. **Decompor uma variação entre dois períodos** (o que explicou a queda?): use logaritmos. Δln(Faturamento) = Δln(Investimento) − Δln(CPM) + Δln(CTR) + Δln(Connect) + Δln(Página) + Δln(Checkout) + Δln(Ticket). A participação de cada fator na variação é Δln(fator) ÷ Δln(Faturamento) (Verdade Absoluta — propriedade do logaritmo; a soma das parcelas fecha exatamente em 100%).
   - Exemplo: mesmo investimento; CPM 40 → 48, CTR 1,2% → 1,3%, Connect 75% → 72%, Página 8% → 8,5%, Checkout 40% → 36%, Ticket 297 → 310. Faturamento caiu de R$ 21.384 para R$ 18.498 (Δln = −0,145). Participações: CPM +126% da queda; Checkout +73%; Connect +28%; CTR −55% (compensou); Página −42% (compensou); Ticket −30% (compensou). **Diagnóstico:** o problema é leilão mais caro + checkout pior; criativo e página melhoraram.
5. Cuidado com **dependência entre fatores** (Verdade Provável Forte): CTR maior tende a baixar o CPM (o leilão favorece maior taxa de ação estimada — https://www.dotidot.io/post/meta-ads-auction-how-facebook-decides-which-ads-win); criativo "caça-clique" sobe CTR e derruba conversão da página; filtros de qualificação (preço na página) derrubam conversão da página e sobem fechamento. A simulação "um fator por vez" é aproximação de primeira ordem.

### 4.4 Limites da simulação
- Retornos decrescentes de escala: ao aumentar verba, o algoritmo alcança públicos menos propensos, CPM tende a subir e as taxas tendem a cair (Verdade Provável Forte — consenso de mercado e lógica de leilão; magnitude: Indeterminado, específico de cada conta).
- Conversões atrasadas: vendas de boleto e de atribuição chegam dias depois; simular com dados "fechados" (janela de 7 dias completa).
- Reembolso e chargeback reduzem o faturamento efetivo: Faturamento efetivo = Faturamento × (1 − taxa de reembolso − taxa de chargeback).

---

## 5. Referências de valores (benchmarks) com confiabilidade

**Aviso obrigatório que a skill deve exibir junto de qualquer benchmark:** valores de referência variam muito por nicho, preço, temperatura do público (frio/morno/quente), formato do funil, plataforma e época do ano. **A melhor referência é o histórico do próprio funil.** Quase todo benchmark de infoproduto brasileiro é Verdade Popular sem Validação: circula em cursos e blogs, sem amostra nem metodologia publicada. Os estudos com dados agregados existentes são majoritariamente dos Estados Unidos e de comércio eletrônico ou geração de cadastros, não de páginas de vendas de infoprodutos.

| Métrica | Valor de referência | Contexto da amostra | Certeza para o Brasil (infoprodutos) | Fonte |
|---|---|---|---|---|
| CPM Meta — infoprodutos/educação digital Brasil | Média R$ 38; faixa R$ 28–60 (projeção 2026) | "Projeção" sem fonte nem metodologia | Verdade Popular sem Validação | https://trafius.com.br/blog/benchmark-de-cpm-no-brasil-em-2026-por-nicho |
| CPM Meta — comércio eletrônico Brasil | Média R$ 22; faixa R$ 15–35 | idem | Verdade Popular sem Validação | idem |
| CPM Meta global | US$ 14,19 (2025, +20% vs 2024) | Triple Whale, ~35 mil contas, majoritariamente comércio eletrônico e países de moeda forte | Verdade Provável Fraca (não transpor para o Brasil) | https://influee.co/br/blog/facebook-ads-benchmarks |
| CTR Meta — campanhas de tráfego | Mediana 1,71% (Educação: 1,45%) | WordStream/LocaliQ, 554 campanhas nos EUA, abr/2024–jun/2025; não está claro se é CTR do link ou todos (Indeterminado) | Verdade Provável Fraca | https://www.wordstream.com/blog/facebook-ads-benchmarks-2025 |
| CTR Meta — campanhas de cadastro | Mediana 2,59% (Educação: 1,86%) | WordStream, 726 campanhas EUA | Verdade Provável Fraca | idem |
| CTR Meta global | 2,19% (2025) | Triple Whale, ~35 mil contas | Verdade Provável Fraca | https://influee.co/br/blog/facebook-ads-benchmarks |
| CTR do link "aceitável" em público frio no Brasil | ≥ 1% (abaixo indica problema de gancho/público) | opinião de blog de fornecedor | Verdade Popular sem Validação | https://herospark.com/guias/trafego-pago |
| CTR Google Ads rede de pesquisa | ~6,66% (2025) | WordStream/LocaliQ via HeroSpark, EUA | Verdade Provável Fraca | https://herospark.com/guias/trafego-pago |
| Taxa de gancho (hook rate) | < 25% fraco; 25–35% bom; > 35% forte (meta 30–40%) | orientação interna da Motion, sem dados publicados | Verdade Popular sem Validação | https://motionapp.com/blog/key-creative-performance-metrics |
| Taxa de retenção do anúncio (hold rate, 15 s ÷ 3 s) | média 40–50%; forte > 60%; fraco < 30% | idem | Verdade Popular sem Validação | idem |
| Frequência de fadiga | > 3–4 indica fadiga | glossário de fornecedor | Verdade Popular sem Validação | https://motionapp.com/glossary |
| Connect rate (LPV ÷ cliques) | < 70% ruim; ≥ 80% desejável | opinião de especialista reconhecido (Jon Loomer), sem amostra | Verdade Provável Fraca | https://www.jonloomer.com/qvt/quality-click-rate-custom-metric/ |
| Conversão de página de captura (cadastro) | Mediana 6,6% (todas as indústrias) | Unbounce, 41 mil páginas, 57 milhões de conversões (2024); "conversão" majoritariamente cadastro | Verdade Provável Forte para páginas de captura em geral; Fraca para Brasil | https://marketingprofs.com/charts/2024/52374/landing-page-conversion-benchmarks |
| Conversão de página de captura — cursos online | ~18,3% | Unbounce 2021 citado pela HeroSpark | Verdade Provável Fraca (dado antigo, citação indireta) | https://herospark.com/guias/conversao |
| Conversão de cadastro em campanha de cadastro da Meta (clique → cadastro) | Mediana 7,72% (Educação 10,08%); CPL mediano US$ 27,66 | WordStream, EUA | Verdade Provável Fraca | https://www.wordstream.com/blog/facebook-ads-benchmarks-2025 |
| Conversão de página de vendas de infoproduto, tráfego frio (vendas ÷ visitantes) | 1–3%; tráfego quente > 3% | HeroSpark atribui à Unbounce, mas o relatório da Unbounce não traz esse número para páginas de vendas | Verdade Popular sem Validação | https://herospark.com/guias/metricas-do-infoprodutor |
| Conversão de comércio eletrônico Brasil (pedidos ÷ sessões) | 1,4% média; top 20% > 3,3% | LittleData, lojas Shopify no Brasil (ano não informado) | Verdade Provável Fraca | https://www.shopify.com/br/blog/taxa-de-conversao-de-e-commerce |
| Abandono de carrinho (comércio eletrônico) | 70,22% (→ ~30% de conversão do carrinho) | Baymard, média de 50 estudos | Verdade Provável Forte para comércio eletrônico; **não** é o mesmo que IC → venda em infoproduto (carrinho ≠ checkout) | https://baymard.com/lists/cart-abandonment-rate |
| Conversão do checkout de infoproduto (vendas ÷ IC) | "~30%" | HeroSpark derivando do Baymard | Verdade Popular sem Validação (transposição indevida) | https://herospark.com/guias/metricas-do-infoprodutor |
| Aprovação de cartão | Mercado ~85%; "checkout calibrado" 93%+; Kiwify: alguns clientes > 90% | declarações de fornecedores | Verdade Popular sem Validação | https://herospark.com/guias/metricas-do-infoprodutor ; https://kiwify.com.br/ |
| Aceitação de order bump | 30–40% dos compradores; ticket +30% | SamCart, "US$ 7 bilhões em transações", sem metodologia | Verdade Provável Fraca (EUA, fornecedor) | https://www.samcart.com/blog/the-complete-guide-to-order-bumps ; https://hotmart.com/pt-br/blog/order-bump-da-hotmart |
| Aceitação de order bump | 37,8% | Focus Digital, 1.847 negócios na América do Norte, jan–jul/2026 | Verdade Provável Fraca | https://focus-digital.co/average-upsell-conversion-rate-2026-report/ |
| Order bump com aceitação > 70% | Sinal de preço baixo demais | blog Hotmart | Verdade Popular sem Validação | https://hotmart.com/pt-br/blog/order-bump-da-hotmart |
| Aceitação de upsell | Oferta única (OTO) 23,4%; upsell pós-compra 14,6%; e-mail 11,3% (÷ compradores do principal) | Focus Digital, América do Norte | Verdade Provável Fraca | https://focus-digital.co/average-upsell-conversion-rate-2026-report/ |
| Compensação de boleto | 49% dos boletos gerados pagos (E-commerce Radar); ~52% (Enviou); faixa 35–70% | comércio eletrônico, dados antigos (≈2017–2018, antes do Pix) | Verdade Provável Fraca (desatualizado; hoje o boleto é ~4% das transações e o público remanescente é diferente) | https://www.shopify.com/br/blog/como-recuperar-mais-boletos ; https://www.contadores.cnt.br/projetos/55/noticias/empresariais/2018/01/10/boleto-voce-realmente-fez-uma-venda.html ; participação do boleto: https://www.adyen.com/pt_BR/centro-de-conhecimento/fim-dos-boletos-pix-favorito |
| Compensação de Pix | "Média de mercado" 65–70%; caso Boca Rosa > 90% | declarações em congresso (PagBrasil, 2025), comércio eletrônico | Verdade Provável Fraca | https://www.pagbrasil.com/blog/pix/5-ways-to-increase-pix-conversions-on-shopify/ |
| Presença em webinar (inscritos → participantes) | 57% (B2B, inclui sob demanda) | ON24, milhões de pontos de dados de 2024 | Verdade Provável Forte para webinars B2B; Fraca para lançamentos brasileiros (público e formato diferentes) | https://www.marketingprofs.com/charts/2025/52917/b2b-webinar-benchmarks-conversion-attendance-personalization |
| Presença ao vivo em evento gratuito | 35–45% | HeroSpark citando ON24/GoTo | Verdade Provável Fraca | https://herospark.com/guias/metricas-do-infoprodutor |
| Conversão de lançamento sobre cadastros | 1–5% | HeroSpark, sem fonte | Verdade Popular sem Validação | https://herospark.com/blog/taxa-media-de-conversao-em-lancamento-digital/ |
| Comparecimento em reuniões de venda (show rate) | Não comparecimento 20–35% (→ comparecimento 65–80%) | Chili Piper, sem metodologia; contexto B2B | Verdade Provável Fraca | https://chilipiper.com/blog/how-to-handle-no-shows |
| Fechamento em alto valor (vendas ÷ calls realizadas) | 15–30%; < 15% sugere qualificação ruim; meta 20–30% | SegMetrics, "observações de mercado" sem metodologia | Verdade Popular sem Validação | https://segmetrics.io/wp-content/uploads/Playbook-Sales-Call-Call-Optimization.pdf |
| Fechamento B2B (win rate geral) | ~21%; estágio de proposta 47% | Gradient Works; RAIN Group (472 vendedores) | Verdade Provável Fraca para infoproduto (B2B é outro processo) | https://prospeo.io/s/average-sales-close-rate |
| Contestação (chargeback) | Visa: "excessivo" ≥ 1,5% (desde 1/4/2026, programa VAMP); mercado brasileiro ~0,68% (fornecedor) | regra pública da bandeira / declaração de fornecedor | Limite Visa: Verdade Provável Forte; média brasileira: Verdade Popular sem Validação | https://www.chargebackgurus.com/blog/visa-announces-even-more-vamp-changes ; https://herospark.com/guias/metricas-do-infoprodutor |
| Reembolso de infoproduto | "um dígito baixo" | sem dados | Indeterminado | https://herospark.com/guias/metricas-do-infoprodutor |
| ROAS "bom" para infoproduto | > 3 | HeroSpark atribuindo à LocaliQ | Verdade Popular sem Validação. **Substituir por ROAS de equilíbrio calculado pela margem** (Verdade Absoluta) | https://herospark.com/guias/metricas-do-infoprodutor |
| LTV : CAC saudável | ≥ 3:1; payback < 12 meses | David Skok, software por assinatura | Verdade Provável Forte para SaaS; Fraca para infoproduto de venda única | https://herospark.com/guias/metricas-do-infoprodutor |
| Taxas de plataforma | Hotmart 9,9% + R$ 2,49 por venda (a partir de 21/9/2026; antes R$ 1,00); Kiwify 8,99% + R$ 2,49 | páginas oficiais em 6/10/2026 | Verdade Provável Forte (preço muda; conferir na conta; produtores grandes negociam) | https://hotmart.com/pt-br ; https://kiwify.com.br/ ; https://tactus.com.br/taxas-da-hotmart-para-produtor/ |
| Eduzz, Ticto, Greenn | não confirmado em fonte oficial nesta pesquisa | — | Indeterminado | — |

**Como a skill deve usar benchmarks:** (1) como faixa larga de "sanidade" (detectar erro de dado: connect rate de 120%, CTR de 15% em público frio); (2) para funis novos sem histórico, como meta provisória, sempre com o selo de confiabilidade; (3) nunca como meta definitiva — a meta definitiva sai da economia do produto (CPA máximo, ROAS de equilíbrio) e do histórico.

---

## 6. Volume mínimo, ruído estatístico e comparações por período

### 6.1 Por que poucos eventos enganam (Verdade Absoluta — estatística básica)

**Contagens (vendas, cadastros):** o erro aleatório de uma contagem k é aproximadamente ±1,96 × √k (distribuição de Poisson, 95% de confiança).

| Eventos observados | Margem de erro relativa aproximada (95%) | Leitura |
|---|---|---|
| 3 vendas | ±113% | ruído puro; não decide nada |
| 10 vendas | ±62% | só detecta diferenças enormes (2x) |
| 30 vendas | ±36% | leitura grosseira |
| 50 vendas | ±28% | leitura razoável |
| 100 vendas | ±20% | leitura boa |

**Taxas (intervalo de Wilson, 95%):**

| Observado | Taxa | Intervalo plausível |
|---|---|---|
| 3 vendas em 100 LPV | 3,0% | 1,0% a 8,5% |
| 6 em 200 | 3,0% | 1,4% a 6,4% |
| 30 em 1.000 | 3,0% | 2,1% a 4,3% |
| 30 aceites de bump em 100 compras | 30% | 21,9% a 39,6% |
| 10 vendas em 30 calls | 33% | 19,2% a 51,2% |
| 100 em 400 | 25% | 21,0% a 29,5% |

**Zero eventos — regra de três** (Verdade Absoluta): se não houve nenhuma venda em n visitas, a taxa real ainda pode ser de até 3 ÷ n com 95% de confiança (0 vendas em 150 LPV → a conversão real pode ser até 2%). — https://en.wikipedia.org/wiki/Rule_of_three_(statistics)

**Regra de corte de anúncio derivada (Verdade Absoluta sob o modelo de Poisson):** se a taxa real de um anúncio fosse exatamente a do CPA alvo, a probabilidade de gastar k × CPA alvo sem nenhuma venda é e^(−k): 1× → 37%; 2× → 13,5%; **3× → 5%**. Portanto: gastou 1× o CPA alvo sem venda — ainda não sabe nada; 2× — suspeito; **3× sem venda — 95% de confiança de que o CPA real é pior que o alvo.** (A regra de mercado "corte com 1–2 CPAs sem venda" é mais agressiva: corta muitos anúncios bons por azar — Verdade Popular sem Validação.) Use métricas intermediárias (CTR, custo por IC) para decidir antes, porque elas têm mais eventos.

### 6.2 Volume mínimo antes de julgar cada métrica (recomendação operacional derivada)

Regra prática: **pelo menos ~30 eventos no numerador (erro ~±36%) para uma leitura grosseira e ~100 para uma leitura confiável (~±20%)**, além de um ciclo semanal completo (7 dias) quando o volume diário for baixo.

| Métrica | Volume mínimo para leitura grosseira | Para decisão |
|---|---|---|
| CTR do link | ~30 cliques no link (≈ 2.500–3.000 impressões a 1–1,2%) | ~100 cliques |
| Taxa de gancho | ~1.000 impressões de vídeo | ~3.000 |
| Connect rate | ~100 cliques no link | ~300 |
| Conversão da página (IC ÷ LPV) | ~30 IC | ~100 IC |
| Conversão do checkout | ~30 vendas e ~75 IC | ~100 vendas |
| Aceitação do bump/upsell | ~30 aceites | ~100 |
| CPA / ROAS de um anúncio | ~30 vendas (ou usar 3× CPA alvo para corte) | ~50–100 |
| Show rate / fechamento | ~30 reuniões agendadas / realizadas | ~100 |
| Fase de aprendizado da Meta | ~50 eventos de otimização após a última edição significativa | — | 

Fonte da fase de aprendizado: https://www.jumpfly.com/blog/what-can-you-learn-from-the-meta-learning-phase/ (Verdade Provável Forte). Mudanças de orçamento acima de ~20%, troca de criativo, de público ou de evento reiniciam o aprendizado (mesma fonte).

### 6.3 Testes A/B (comparar duas versões)

Tamanho por variante para detectar a diferença com ~80% de poder e 5% de significância, pela regra de Evan Miller n = 16 × p(1 − p) ÷ δ² (Verdade Provável Forte — https://www.evanmiller.org/how-not-to-run-an-ab-test.html):

| Comparação | Amostra por variante (denominador) | Eventos por variante |
|---|---|---|
| CTR 1,0% vs 1,5% | ~6.300 impressões | ~63 cliques |
| CTR 1,0% vs 1,2% | ~39.600 impressões | ~400 cliques |
| Página 2% vs 3% | ~3.100 LPV | ~63 vendas |
| Página 2% vs 2,4% | ~19.600 LPV | ~390 vendas |
| Checkout 35% vs 45% | ~360 IC | ~130 vendas |
| Bump 30% vs 40% | ~340 compradores | ~100 aceites |
| Connect 70% vs 80% | ~340 cliques | ~235 LPV |
| Show rate 60% vs 70% | ~380 agendamentos | ~230 realizadas |
| Fechamento 20% vs 30% | ~260 calls | ~50 vendas |

Regras: (a) definir o tamanho antes e não parar o teste quando "deu significativo" — espiar repetidamente pode elevar o falso positivo de 5% para 26% (Evan Miller, link acima); (b) rodar semanas inteiras (sazonalidade de dia da semana); (c) melhorias pequenas (+10–20%) exigem muito tráfego — negócios pequenos devem testar mudanças grandes.

### 6.4 Janelas de leitura e atrasos (dados incompletos)

- **Atribuição da Meta:** registra a venda na data da impressão/clique e aceita conversões até 7 dias após o clique → **os últimos 7 dias de ROAS da Meta ainda vão subir**. Para julgar ROAS atribuído, use janelas "fechadas" (D−8 para trás) ou compare sempre na mesma idade de dado. (Verdade Provável Forte — https://www.jonloomer.com/are-ads-manager-results-too-good-to-be-true/)
- **Google Ads:** atraso de relatório de 24–48 h e janela de 30 dias (Verdade Absoluta — https://support.google.com/google-ads/answer/6270625).
- **Boleto:** pagamento até o vencimento + compensação bancária de 1–3 dias úteis; **Pix**: minutos, mas pode expirar. Taxas de compensação de hoje são sempre subestimadas.
- **Reembolso:** só se conhece após a garantia (mínimo 7 dias pelo CDC; muitos produtos dão 15–30 dias).

### 6.5 Médias móveis e comparações por período

- **Média móvel de 7 dias** (soma dos últimos 7 dias ÷ soma dos 7 dias, nunca média de taxas diárias): remove o efeito dia da semana. Para taxas, calcule Σnumerador ÷ Σdenominador da janela (média de razões ≠ razão de somas — Verdade Absoluta).
- **Comparação semana contra semana** (mesmos dias da semana) é a comparação padrão; **dia contra mesmo dia da semana anterior**, nunca dia contra dia anterior.
- **Mês contra mês:** ajustar por número de dias e de fins de semana; em infoproduto, datas de lançamento e de pagamento de salário distorcem (efeito do início do mês: Verdade Popular sem Validação).
- **Sazonalidade de dia da semana e de hora:** existe em quase todas as contas, mas o padrão varia por nicho (Indeterminado em geral; medir na própria conta com 8+ semanas).
- **Eventos que quebram séries:** mudança de atribuição da Meta (março de 2026), mudança de preço, mudança de taxa da plataforma (Hotmart em 21/9/2026), troca de pixel, lançamento, Black Friday. Marcar na planilha uma coluna de "anotações".
- **Controle estatístico simples para alertas:** alerta quando o valor de 7 dias sai da faixa média ± 2 desvios-padrão das últimas 8 semanas, e só com volume mínimo atingido (recomendação derivada).

---

## 7. Etapas típicas de cada tipo de funil e métricas de cada etapa

Convenção: cada etapa traz **volume** (contagem), **taxa de passagem** (desta etapa ÷ anterior) e **custo por etapa** (investimento ÷ volume). Todas as fórmulas são identidades (Verdade Absoluta); a escolha das etapas é a recomendação deste estudo, baseada na estrutura das plataformas citadas.

### 7.1 Funil perpétuo com página de vendas ou vídeo de vendas (Hotmart, Kiwify, Eduzz, Ticto, Greenn)

| # | Etapa | Volume | Taxa de passagem | Custo | Fonte do dado |
|---|---|---|---|---|---|
| 1 | Anúncio exibido | Impressões, alcance, frequência | — | CPM | Meta / Google |
| 2 | Atenção (vídeo) | Reproduções de 3 s, ThruPlays | Gancho = 3 s ÷ impressões; retenção = ThruPlay ÷ 3 s | Custo por ThruPlay | Meta |
| 3 | Clique | Cliques no link | CTR do link | CPC do link | Meta / Google |
| 4 | Página carregada | LPV | Connect rate = LPV ÷ cliques | Custo por LPV | Meta (pixel) |
| 5 | Vídeo iniciado (se VSL) | Reproduções | Play rate = reproduções ÷ sessões | — | Ferramenta de vídeo (Vturb, Panda, Vidalytics) |
| 6 | Chegada à oferta (se VSL) | Espectadores no pitch | Chegada ao pitch = no pitch ÷ iniciaram | — | Ferramenta de vídeo |
| 7 | Checkout aberto | IC | Conversão da página = IC ÷ LPV | Custo por IC | Meta (pixel) / plataforma |
| 8 | Pedido gerado | Pedidos (cartão + boleto + Pix gerados) | Pedidos ÷ IC | — | Plataforma |
| 9 | Pagamento aprovado | Vendas aprovadas | Aprovação de cartão; compensação de boleto/Pix; conversão do checkout = vendas ÷ IC | CPA | Plataforma |
| 10 | Order bump | Pedidos com bump | Aceitação = com bump ÷ vendas | — | Plataforma |
| 11 | Upsell / downsell | Exibições e aceites | Exibição = viram ÷ vendas; aceitação = aceites ÷ viram | — | Plataforma |
| 12 | Recuperação | Vendas recuperadas | Recuperadas ÷ oportunidades (abandono, boleto/Pix pendente, cartão recusado) | Custo da ferramenta ÷ recuperadas | Plataforma / ferramenta de recuperação |
| 13 | Pós-venda | Reembolsos, contestações | Reembolso ÷ vendas (coorte); chargeback ÷ transações de cartão | — | Plataforma |
| 14 | Resultado | Faturamento bruto, líquido, comissão do produtor | Ticket médio; ROAS bruto e líquido; margem; lucro de mídia; CPA vs CPA máximo | — | Plataforma + planilha de custos |

### 7.2 Lançamento (captação → aquecimento → evento → carrinho)

| # | Etapa | Métricas |
|---|---|---|
| 1 | Anúncio de captação | CPM, CTR do link, CPC, connect rate |
| 2 | Página de captura | Conversão da captura = cadastros ÷ LPV; CPL |
| 3 | Entrada no grupo (WhatsApp/Telegram) ou confirmação | Taxa de entrada = entraram ÷ cadastros; custo por membro de grupo |
| 4 | Aquecimento (conteúdo, e-mails, lives prévias) | Taxa de abertura de e-mail (inflada por proteção de privacidade da Apple desde 2021 — Verdade Provável Forte, https://herospark.com/guias/metricas-do-infoprodutor), cliques, visualizações dos conteúdos |
| 5 | Evento (aulas/live/desafio) | Taxa de presença = presentes únicos ÷ cadastros; pico simultâneo; retenção até o pitch |
| 6 | Abertura de carrinho | Visitas à página de vendas ÷ cadastros; IC; conversão do checkout |
| 7 | Vendas | Conversão sobre cadastros (padrão); conversão sobre presentes (complementar); faturamento por cadastro; ROAS do lançamento = faturamento ÷ (captação + aquecimento + remarketing do carrinho) |
| 8 | Pós | Reembolso na garantia; compensação de boletos/parcelados; lucro do lançamento = comissão − anúncios − equipe/produção variável do lançamento |

Indicador central: **faturamento por cadastro ≥ CPL ÷ margem de contribuição %** (equilíbrio). Exemplo: margem 80% e faturamento por cadastro de R$ 15 → CPL máximo R$ 12.

### 7.3 Alto valor (aplicação, agendamento, pré-vendedor e vendedor)

| # | Etapa | Volume | Taxa | Custo |
|---|---|---|---|---|
| 1 | Anúncio → página de aplicação | Cliques, LPV | CTR, connect | CPC, custo por LPV |
| 2 | Aplicação enviada | Aplicações | Taxa de aplicação = aplicações ÷ LPV | Custo por aplicação |
| 3 | Qualificação (formulário + pré-vendedor) | Qualificadas | Qualificação = qualificadas ÷ aplicações | Custo por aplicação qualificada |
| 4 | Agendamento | Agendadas | Agendamento = agendadas ÷ qualificadas | Custo por agendamento |
| 5 | Reunião realizada | Realizadas | Comparecimento = realizadas ÷ agendadas | Custo por reunião realizada |
| 6 | Proposta / fechamento | Vendas | Fechamento = vendas ÷ realizadas | CAC pleno (anúncio + pré-vendedor + comissão do vendedor + ferramentas) |
| 7 | Recebimento | Valor contratado vs recebido | Inadimplência de parcelas; tempo de ciclo (mediana) | — |
| 8 | Produtividade da equipe | Reuniões por vendedor/dia; tempo de resposta ao cadastro | Fechamento por vendedor | Comissão ÷ venda |

Observação: em alto valor, a venda pode acontecer semanas depois do clique; o ROAS de 7 dias da Meta subestima. Usar coortes por semana de aplicação e ciclo de vendas para fechar a conta.

### 7.4 Comércio eletrônico

| # | Etapa | Métricas |
|---|---|---|
| 1 | Anúncio (Meta, Google Shopping/Performance Max) | CPM, CTR, CPC |
| 2 | Sessão | Connect rate (Meta), sessões (Google Analytics), taxa de rejeição |
| 3 | Visualização de produto | Visualizações de produto ÷ sessões |
| 4 | Adicionar ao carrinho | Carrinho ÷ visualizações de produto |
| 5 | Início de checkout | IC ÷ carrinho |
| 6 | Compra | Pedidos ÷ IC; conversão geral = pedidos ÷ sessões (padrão Shopify) |
| 7 | Valor | Ticket médio, itens por pedido, frete médio, desconto médio |
| 8 | Pós-venda | Devoluções/trocas, contestação, recompra em 30/90/180 dias, LTV de margem |
| 9 | Resultado | ROAS, ROAS de equilíbrio (margem já descontando custo do produto, frete subsidiado, impostos, taxas de pagamento), CAC de cliente novo vs recorrente |

Diferença-chave para infoproduto: margem bruta menor (custo do produto e frete), então o ROAS de equilíbrio é muito maior (ex.: margem de contribuição de 30% → ROAS de equilíbrio 3,33).

### 7.5 Geração de cadastros (para venda posterior, sem lançamento)

| # | Etapa | Métricas |
|---|---|---|
| 1 | Anúncio | CPM, CTR, CPC |
| 2 | Página de captura ou formulário instantâneo da Meta | Conversão da captura; CPL; (formulário instantâneo: sem LPV — comparar qualidade separadamente) |
| 3 | Qualidade do cadastro | Taxa de contato válido (telefone/e-mail válidos), taxa de cadastro qualificado (MQL), taxa de resposta |
| 4 | Nutrição | Abertura e clique de e-mail, resposta no WhatsApp |
| 5 | Oportunidade / venda | Conversão de cadastro em venda (coorte de 30/60/90 dias); faturamento por cadastro; CPL máximo |

---

## 8. Lacunas (o que não foi possível validar)

1. **Central de Ajuda do Meta Business inacessível nesta pesquisa** (bloqueio por robots.txt e erros 400/404). As definições oficiais da Meta (impressões, alcance, CTR todos/link, LPV, ThruPlay, 3 s) vieram de citações literais em fontes secundárias. Recomenda-se, antes de publicar a skill, conferir manualmente o glossário oficial de métricas do Gerenciador de Anúncios (ao passar o mouse em cada coluna) — especialmente a definição de LPV após a mudança que permite medição sem pixel.
2. **Não existe benchmark brasileiro publicado com metodologia** para: conversão de página de vendas de infoproduto, conversão de checkout de infoproduto (IC → venda), aceitação de order bump/upsell em Hotmart/Kiwify, compensação atual de boleto e Pix em infoprodutos, show rate e fechamento em alto valor, conversão de lançamentos. Hotmart, Kiwify, Eduzz, Ticto e Greenn **não publicam** médias agregadas de seus produtores (não encontrado). Tudo o que circula é Verdade Popular sem Validação.
3. **Taxas e prazos de Eduzz, Ticto e Greenn** não foram confirmados em fonte oficial. Hotmart mudou a parte fixa da taxa em 21/9/2026; as regras de cálculo de comissão (artigo da Central de Ajuda) não puderam ser lidas automaticamente.
4. **Momento exato de disparo dos eventos do pixel** (InitiateCheckout, Purchase em boleto/Pix gerado vs pago) em cada plataforma não foi verificado — impacta diretamente a conversão da página e o ROAS atribuído. Indeterminado; verificar em cada integração.
5. **Impacto quantitativo da mudança de atribuição da Meta de março de 2026** (quanto do "clique" migrou para "engajamento") não foi publicado.
6. **CTR em benchmarks da WordStream**: não está explícito se é CTR do link ou CTR (todos).
7. **Retornos decrescentes de escala** (quanto o CPM sobe e as taxas caem ao dobrar a verba) não têm estudo público aplicável; é específico de cada conta.
8. **Efeito do dia da semana e do dia do mês** (ex.: salário no 5º dia útil) em infoprodutos brasileiros: sem estudo público.
9. **Dados de 2016–2021** usados em algumas citações (WordStream 2016–2017, Unbounce 2021, boletos ≈2018) estão desatualizados.
10. **Benchmarks de vídeo de vendas** (play rate, chegada ao pitch) não são públicos: Vidalytics mostra apenas a assinantes, Vturb e Panda não publicam médias.

---

## Anexo A. Como apresentar as métricas para leigos (dono do negócio e cliente)

### A.1 Tradução padrão ("de cada 100...")

| Métrica | Frase para o leigo (modelo) |
|---|---|
| CPM | "Pagamos R$ X para o anúncio aparecer mil vezes." |
| Frequência | "Cada pessoa viu o anúncio, em média, X vezes nesta semana." |
| Taxa de gancho | "De cada 100 pessoas que viram o vídeo passar, X pararam para assistir." |
| CTR do link | "De cada 100 vezes que o anúncio apareceu, X viraram clique." |
| CPC do link | "Cada clique custou R$ X." |
| Connect rate | "De cada 100 cliques, X pessoas esperaram a página abrir." |
| Play rate / chegada ao pitch | "De cada 100 que abriram a página, X deram play; de cada 100 que deram play, X ficaram até a oferta." |
| Conversão da página | "De cada 100 pessoas que viram a página, X foram para o pagamento." |
| Conversão do checkout | "De cada 100 que abriram a tela de pagamento, X pagaram." |
| Compensação de boleto/Pix | "De cada 100 boletos/Pix gerados, X foram pagos." |
| Order bump | "De cada 100 compradores, X levaram também o produto extra." |
| Upsell | "De cada 100 compradores que viram a segunda oferta, X aceitaram." |
| Ticket médio | "Cada comprador deixou, em média, R$ X." |
| CPA | "Cada venda custou R$ X em anúncio." |
| CPA máximo | "Podemos pagar até R$ X de anúncio por venda sem ter prejuízo." |
| ROAS | "Para cada R$ 1 colocado em anúncio, voltaram R$ X em vendas (antes de taxas e custos)." |
| ROAS de equilíbrio | "Precisamos de pelo menos R$ X de vendas para cada R$ 1 de anúncio para empatar." |
| ROI | "Para cada R$ 1 investido, sobraram R$ X de lucro, já descontando o R$ 1." |
| Lucro de mídia | "Depois de pagar taxas, impostos e anúncios, sobraram R$ X." |
| Reembolso | "De cada 100 vendas, X pediram o dinheiro de volta." |
| CPL | "Cada contato custou R$ X." |
| Faturamento por cadastro | "Cada contato captado virou, em média, R$ X em vendas." |
| Show rate | "De cada 10 conversas marcadas, X aconteceram." |
| Fechamento | "De cada 10 conversas feitas, X viraram venda." |

### A.2 Semáforo com metas (recomendação do estudo)

Metas devem vir, nesta ordem: (1) economia do produto; (2) histórico próprio; (3) benchmark (com selo de confiabilidade).

| Indicador | Verde | Amarelo | Vermelho |
|---|---|---|---|
| ROAS (mesma base da margem) | ≥ ROAS de equilíbrio × 1,3 | entre equilíbrio e equilíbrio × 1,3 | < ROAS de equilíbrio |
| CPA | ≤ 75% do CPA máximo | 75–100% do CPA máximo | > CPA máximo |
| Taxas de etapa (CTR, connect, página, checkout, bump, show, fechamento) | ≥ média de 4–8 semanas do próprio funil | entre −15% e a média | < −15% da média (com volume mínimo atingido) |
| Métrica sem volume mínimo | **cinza: "dados insuficientes"** — nunca pintar de verde ou vermelho | | |
| Connect rate (sem histórico) | ≥ 80% | 70–80% | < 70% (Jon Loomer; Verdade Provável Fraca) |
| Chargeback (cartão) | < 0,5% | 0,5–1,0% | > 1,0% (limite Visa de "excessivo": 1,5%) |

### A.3 Regras de comunicação
1. Sempre mostrar **lucro em reais** ao lado de ROAS; o leigo entende "sobrou R$ X".
2. Nunca usar "ROI" para faturamento ÷ investimento; se o cliente usar, mostrar as duas leituras.
3. Explicar por que "a Meta mostra X vendas e a plataforma mostra Y": "a Meta conta quem viu ou clicou no anúncio nos últimos 7 dias e pode contar a mesma venda que o Google; a plataforma conta o dinheiro que entrou. Para o caixa, vale a plataforma."
4. Indicar a etapa-gargalo em uma frase: "O problema desta semana está no pagamento: as pessoas chegam ao checkout como antes, mas menos pagam."
5. Mostrar a simulação: "Se o checkout voltar ao nível do mês passado, seriam +X vendas e +R$ Y de lucro com o mesmo investimento."
6. Mostrar dados incompletos como incompletos: "Os últimos 7 dias ainda podem receber vendas atribuídas e boletos pagos."

---

## Anexo B. Fórmulas-resumo para a planilha (todas Verdade Absoluta)

- Impressões = Investimento ÷ CPM × 1.000
- CPC do link = CPM ÷ (1.000 × CTR do link)
- Custo por LPV = CPC do link ÷ Connect rate
- Custo por IC = Custo por LPV ÷ Conversão da página
- CPA = Custo por IC ÷ Conversão do checkout = CPM ÷ (1.000 × CTR × Connect × Página × Checkout)
- ROAS = Ticket médio ÷ CPA
- Margem de contribuição % = (Ticket − taxa da plataforma − impostos − comissões de afiliado/coprodutor − reembolso esperado × ticket − outros custos variáveis) ÷ Ticket
- ROAS de equilíbrio = 1 ÷ Margem de contribuição %
- CPA máximo = Ticket × Margem de contribuição %
- Lucro de mídia = Faturamento × Margem % − Investimento = Investimento × (ROAS × Margem % − 1)
- ROI (%) = (Faturamento × Margem % − Investimento − custos fixos de aquisição) ÷ (Investimento + custos fixos de aquisição) × 100
- Ticket médio = Preço principal + Bump% × Preço bump + Exibição upsell × Aceite upsell × Preço upsell + Exibição downsell × Aceite downsell × Preço downsell
- Conversão do checkout = (Pedidos gerados ÷ IC) × Σ (participação do meio × compensação do meio)
- CPL máximo = Faturamento por cadastro × Margem %
- Vendas (alto valor) = LPV × Aplicação × Qualificação × Agendamento × Comparecimento × Fechamento
- Participação de cada fator numa variação = Δln(fator) ÷ Δln(Faturamento) (CPM entra com sinal negativo)
- Taxa em janela = Σ numerador ÷ Σ denominador (nunca média de taxas diárias)

## Anexo C. Lista de fontes consultadas

**Ouro**
- Google Ads — taxa de conversão: https://support.google.com/google-ads/answer/2684489
- Google Ads — CTR: https://support.google.com/google-ads/answer/2615875
- Google Ads — CPC médio: https://support.google.com/google-ads/answer/14074
- Google Ads — dados de conversão, data do clique, custo/conv., valor/custo, atraso: https://support.google.com/google-ads/answer/6270625
- Google Ads — valor de conversão por custo: https://support.google.com/google-ads/answer/13405059
- Google Ads — ROAS desejado: https://support.google.com/google-ads/answer/6309035
- Google Ads — janelas de conversão: https://support.google.com/google-ads/answer/3123169
- Meta para Desenvolvedores — remoção das janelas de 7 e 28 dias visualização (12/1/2026): https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/
- Hotmart — página oficial (taxa 9,9% + R$ 2,49): https://hotmart.com/pt-br
- Kiwify — página oficial (8,99% + R$ 2,49; prazos): https://kiwify.com.br/
- Código de Defesa do Consumidor, art. 49: https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm

**Prata**
- Jon Loomer — cliques da Meta: https://www.jonloomer.com/facebook-clicks/
- Jon Loomer — LPV: https://www.jonloomer.com/glossary/landing-page-view/ ; sem pixel: https://www.jonloomer.com/qvt/landing-page-views-no-longer-require-a-pixel/
- Jon Loomer — quality click rate: https://www.jonloomer.com/qvt/quality-click-rate-custom-metric/
- Jon Loomer — atribuição 2026: https://www.jonloomer.com/meta-ads-attribution-2026/ ; guia de atribuição: https://www.jonloomer.com/meta-ads-attribution-setting-a-complete-guide/
- Jon Loomer — resultados inflados, data da impressão: https://www.jonloomer.com/are-ads-manager-results-too-good-to-be-true/ ; https://www.jonloomer.com/meta-ads-conversion-results/
- Jon Loomer — frequência: https://www.jonloomer.com/glossary/frequency/
- Dataslayer — mudança de atribuição de março de 2026: https://www.dataslayer.ai/blog/meta-attribution-change-2026-what-engage-through-attribution-is-and-why-your-numbers-look-different
- Definições da Meta reproduzidas: https://intercom.help/deepdivr/en/articles/3789489-link-clicks-ctr-cpc ; https://support.socastdigital.com/portal/en/kb/articles/can-you-show-me-the-social-delivery-report-cheat-sheet ; https://support.marinsoftware.com/facebook/general-metrics-definitions-for-facebook
- Farris e colaboradores (ROMI) via Wikipedia: https://en.wikipedia.org/wiki/Return_on_marketing_investment
- Baymard Institute: https://baymard.com/lists/cart-abandonment-rate
- Unbounce via MarketingProfs: https://marketingprofs.com/charts/2024/52374/landing-page-conversion-benchmarks
- WordStream 2025: https://www.wordstream.com/blog/facebook-ads-benchmarks-2025
- ON24 via MarketingProfs: https://www.marketingprofs.com/charts/2025/52917/b2b-webinar-benchmarks-conversion-attendance-personalization
- Evan Miller: https://www.evanmiller.org/how-not-to-run-an-ab-test.html
- Regra de três: https://en.wikipedia.org/wiki/Rule_of_three_(statistics)
- Visa VAMP: https://www.chargebackgurus.com/blog/visa-announces-even-more-vamp-changes
- Vidalytics — fórmulas: https://help.vidalytics.com/how-are-the-metrics-on-the-table-calculated
- Panda Video — retenção e pitch: https://help.pandavideo.com/en-us/article/qcxqxz/
- Leilão da Meta: https://www.dotidot.io/post/meta-ads-auction-how-facebook-decides-which-ads-win
- Fase de aprendizado: https://www.jumpfly.com/blog/what-can-you-learn-from-the-meta-learning-phase/
- Métricas de vaidade: https://www.tableau.com/learn/articles/vanity-metrics

**Bronze e popular (usar com selo)**
- HeroSpark — 17 métricas: https://herospark.com/guias/metricas-do-infoprodutor ; tráfego pago: https://herospark.com/guias/trafego-pago ; conversão: https://herospark.com/guias/conversao ; lançamento: https://herospark.com/blog/taxa-media-de-conversao-em-lancamento-digital/
- Hotmart blog — order bump: https://hotmart.com/pt-br/blog/order-bump-da-hotmart
- SamCart: https://www.samcart.com/blog/the-complete-guide-to-order-bumps
- Focus Digital (upsell 2026): https://focus-digital.co/average-upsell-conversion-rate-2026-report/
- Motion: https://motionapp.com/blog/key-creative-performance-metrics ; https://motionapp.com/glossary
- Cometly (ThruPlay): https://www.cometly.com/post/what-are-thruplays
- Chili Piper: https://chilipiper.com/blog/how-to-handle-no-shows
- SegMetrics: https://segmetrics.io/wp-content/uploads/Playbook-Sales-Call-Call-Optimization.pdf
- Prospeo (close rate): https://prospeo.io/s/average-sales-close-rate
- Trafius (CPM Brasil): https://trafius.com.br/blog/benchmark-de-cpm-no-brasil-em-2026-por-nicho
- Influee/Triple Whale: https://influee.co/br/blog/facebook-ads-benchmarks
- Shopify Brasil — conversão: https://www.shopify.com/br/blog/taxa-de-conversao-de-e-commerce ; boletos: https://www.shopify.com/br/blog/como-recuperar-mais-boletos
- Contadores.cnt.br (boletos, 2018): https://www.contadores.cnt.br/projetos/55/noticias/empresariais/2018/01/10/boleto-voce-realmente-fez-uma-venda.html
- PagBrasil (Pix): https://www.pagbrasil.com/blog/pix/5-ways-to-increase-pix-conversions-on-shopify/
- Adyen (participação do boleto e Pix): https://www.adyen.com/pt_BR/centro-de-conhecimento/fim-dos-boletos-pix-favorito
- Tactus (taxas Hotmart): https://tactus.com.br/taxas-da-hotmart-para-produtor/
- Bily (Meta vs loja): https://bily.ai/blog/why-meta-and-shopify-report-different-purchase-numbers
