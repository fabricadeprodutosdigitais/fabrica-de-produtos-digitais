# Ficha do produto: Inglês Cotidiano – Guia Prático

Produto do catálogo `p20261202-1`.

Se a criação por API estiver ligada (`FABRICA_DRY_RUN=false`), o produto já foi criado na Cakto com estes dados e está em `waiting_config`. Se não, cadastre-o na Cakto com estes dados.

**O NOME precisa ficar exatamente assim**: o robô encontra o produto pelo nome (sem diferença de acento ou maiúscula) e então libera o anúncio sozinho.

- Nome: Inglês Cotidiano – Guia Prático
- Preço: R$ 8,90
- Tipo de entrega: arquivo digital (PDF)
- Arquivo da entrega: `ingles-cotidiano-guia-pratico.pdf` (nesta mesma pasta)

## Descrição da oferta (copie e cole)

Um guia em PDF com 5 capítulos que traz passos claros, vocabulário essencial, exemplos práticos e mini‑exercícios para você usar o inglês imediatamente nas situações do dia a dia, como cumprimentos, compras, orientações, reuniões e telefonemas. Ideal para quem tem pouco tempo e quer melhorar a comunicação prática.

## O que vem dentro

- Saudações e apresentações
- Compras e restaurantes
- Direções e transportes
- Trabalho e reuniões
- Telefonemas e mensagens rápidas

## Para liberar o anúncio

1. Se o relatório da execução disser que o PDF foi hospedado no Drive, o produto já foi criado ativo e com a entrega configurada: pule para o passo 2. Se não, no painel da Cakto abra o produto, configure a entrega com o PDF acima e **ative** o produto.
2. Rode a ação `verificar` no GitHub (Actions → Fábrica de Produtos), ou espere a verificação automática de 6 em 6 horas. O robô só libera se o produto estiver **ativo** e a API devolver o link.
3. Se a API não devolver o link, copie o link de compra do painel e rode a ação `definir-link` com o id `p20261202-1` e o link.
4. Só depois disso os robôs de anúncio passam a divulgar o produto.
