# Ficha do produto: Guia Prático de Organização Financeira Pessoal

Produto do catálogo `p20261128-1`.

Se a criação por API estiver ligada (`FABRICA_DRY_RUN=false`), o produto já foi criado na Cakto com estes dados e está em `waiting_config`. Se não, cadastre-o na Cakto com estes dados.

**O NOME precisa ficar exatamente assim**: o robô encontra o produto pelo nome (sem diferença de acento ou maiúscula) e então libera o anúncio sozinho.

- Nome: Guia Prático de Organização Financeira Pessoal
- Preço: R$ 8,90
- Tipo de entrega: arquivo digital (PDF)
- Arquivo da entrega: `guia-pratico-de-organizacao-financeira-pessoal.pdf` (nesta mesma pasta)

## Descrição da oferta (copie e cole)

Este guia prático foi desenvolvido para quem deseja organizar a vida financeira a partir do zero, sem termos difíceis ou fórmulas irreais. Ao longo de cinco capítulos objetivos, você aprenderá a registrar suas entradas e saídas, separar despesas indispensáveis daquelas que podem ser ajustadas, estruturar um planejamento para o mês todo, lidar com pendências e dar os primeiros passos para formar uma reserva para emergências. O material traz orientações diretas, exemplos do dia a dia e exercícios rápidos para aplicar imediatamente no seu caderno ou bloco de notas.

## O que vem dentro

- Mapeamento completo de despesas e receitas
- Classificação entre gastos essenciais e variáveis
- Criação de um orçamento mensal funcional
- Estratégia prática para quitação de pendências financeiras
- Construção de uma reserva para imprevistos

## Para liberar o anúncio

1. Se o relatório da execução disser que o PDF foi hospedado no Drive, o produto já foi criado ativo e com a entrega configurada: pule para o passo 2. Se não, no painel da Cakto abra o produto, configure a entrega com o PDF acima e **ative** o produto.
2. Rode a ação `verificar` no GitHub (Actions → Fábrica de Produtos), ou espere a verificação automática de 6 em 6 horas. O robô só libera se o produto estiver **ativo** e a API devolver o link.
3. Se a API não devolver o link, copie o link de compra do painel e rode a ação `definir-link` com o id `p20261128-1` e o link.
4. Só depois disso os robôs de anúncio passam a divulgar o produto.
