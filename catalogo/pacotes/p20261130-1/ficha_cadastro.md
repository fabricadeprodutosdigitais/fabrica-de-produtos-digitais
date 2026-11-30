# Ficha do produto: Guia Fit de Receitas Saudáveis - 4 Receitas Essenciais

Produto do catálogo `p20261130-1`.

Se a criação por API estiver ligada (`FABRICA_DRY_RUN=false`), o produto já foi criado na Cakto com estes dados e está em `waiting_config`. Se não, cadastre-o na Cakto com estes dados.

**O NOME precisa ficar exatamente assim**: o robô encontra o produto pelo nome (sem diferença de acento ou maiúscula) e então libera o anúncio sozinho.

- Nome: Guia Fit de Receitas Saudáveis - 4 Receitas Essenciais
- Preço: R$ 19,90
- Tipo de entrega: arquivo digital (PDF)
- Arquivo da entrega: `guia-fit-de-receitas-saudaveis-4-receitas-essenciais.pdf` (nesta mesma pasta)

## Descrição da oferta (copie e cole)

Um guia em PDF com 5 capítulos que ensinam a organizar, preparar e variar refeições fit. Você receberá passos concretos, exemplos reais e mini‑exercícios para aplicar imediatamente, para apoiar a organização da rotina alimentar. O PDF inclui sumário, numeração de páginas e aviso sobre a necessidade de orientação profissional.

## O que vem dentro

- Planejamento semanal de refeições
- Café da manhã rápido e nutritivo
- Almoços leves e equilibrados
- Lanches saudáveis para energia
- Jantares low carb e reconfortantes

## Para liberar o anúncio

1. Se o relatório da execução disser que o PDF foi hospedado no Drive, o produto já foi criado ativo e com a entrega configurada: pule para o passo 2. Se não, no painel da Cakto abra o produto, configure a entrega com o PDF acima e **ative** o produto.
2. Rode a ação `verificar` no GitHub (Actions → Fábrica de Produtos), ou espere a verificação automática de 6 em 6 horas. O robô só libera se o produto estiver **ativo** e a API devolver o link.
3. Se a API não devolver o link, copie o link de compra do painel e rode a ação `definir-link` com o id `p20261130-1` e o link.
4. Só depois disso os robôs de anúncio passam a divulgar o produto.
