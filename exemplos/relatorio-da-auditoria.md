# Auditoria da planilha: planilha-de-funil-com-erros.xlsx

**Nota: 76 de 100.** Crítico: 1. Alto: 1. Médio: 3. Baixo: 0.

Nota calculada a partir de 100, descontando por achado (Crítico 12, Alto 6, Médio 2, Baixo 1, com teto por tipo de verificação). Achados repetidos em várias abas aparecem uma vez, com a lista de abas. Valores de texto pessoais foram mascarados.

## Abas lidas

| Aba | Fórmulas | Linhas × colunas | Cabeçalho | Região de dados | Total |
|---|---|---|---|---|---|
| JAN2026 | 90 | 30 × 8 | 1 | 2 a 29 | 30 |
| FEV2026 | 90 | 30 × 8 | 1 | 2 a 29 | 30 |

## Crítico (1)

### C.1 c) Valor digitado por cima de fórmula

- **Onde:** **2 abas** (JAN2026, FEV2026): G10
- **Evidência:** Coluna G (RECEITA) tem fórmula em 27 linhas, mas valor fixo em G10 = 470. A célula vizinha G2 usa `=E2*47`.
- **Correção sugerida:** Restaurar a fórmula nessas células (copiar de G2) e proteger a coluna (Dados > Proteger páginas e intervalos) ou trocá-la por ARRAYFORMULA no topo. Se o valor diferente for real (por exemplo, outro preço), levá-lo para uma coluna de entrada própria.

## Alto (1)

### A.1 m) Média de razões

- **Onde:** **2 abas** (JAN2026, FEV2026): F30, H30
- **Evidência:** 2 indicadores de taxa ou custo unitário calculados como média (ou mediana) dos valores diários: F30 (CONV) `=AVERAGE(F2:F29)`; H30 (ROI) `=AVERAGE(H2:H29)`.
- **Correção sugerida:** Calcular a razão dos totais (ex.: retorno = (receita total − investimento total) ÷ investimento total; custo por aquisição = investimento total ÷ vendas totais). Média de razões dá o mesmo peso a um dia com 1 venda e a um dia com 100.

## Médio (3)

### M.1 k) Uma aba por mês

- **Onde:** planilha inteira
- **Evidência:** 2 abas com mês e ano no nome: JAN2026, FEV2026.
- **Correção sugerida:** Manter uma única aba de lançamentos com a coluna de data e filtrar o mês no painel (QUERY, FILTER ou tabela dinâmica). Cada cópia mensal replica os erros de fórmula e obriga a corrigir dez vezes.

### M.2 d) Premissa escondida dentro de fórmula

- **Onde:** **2 abas** (JAN2026, FEV2026): G2
- **Evidência:** 1 colunas com números fixos dentro de fórmulas. Exemplos: G2 `=E2*47` (número 47; mesma coluna em 27 células)
- **Correção sugerida:** Levar cada número para uma célula de premissa rotulada (aba Premissas ou bloco de entrada, em amarelo) e referenciar essa célula na fórmula.

### M.3 e) IFERROR escondendo erro

- **Onde:** **2 abas** (JAN2026, FEV2026): F2, H2
- **Evidência:** 56 fórmulas em 2 colunas devolvem 0 ou "" quando dá erro numa divisão ou busca (56 devolvem zero). Exemplos: F2 `=IFERROR(E2/D2,0)`; H2 `=IFERROR((G2-B2)/B2,0)`
- **Correção sugerida:** Tratar só o caso esperado: IF(divisor=0,"",numerador/divisor) para divisão e IFNA(busca,"não encontrado") para busca. Devolver zero esconde referência quebrada e puxa médias para baixo.

