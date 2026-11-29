# Ficha do produto: Rotina em Ordem: Guia Prático de Produtividade Diária

Produto do catálogo `p20261129-1`.

Se a criação por API estiver ligada (`FABRICA_DRY_RUN=false`), o produto já foi criado na Cakto com estes dados e está em `waiting_config`. Se não, cadastre-o na Cakto com estes dados.

**O NOME precisa ficar exatamente assim**: o robô encontra o produto pelo nome (sem diferença de acento ou maiúscula) e então libera o anúncio sozinho.

- Nome: Rotina em Ordem: Guia Prático de Produtividade Diária
- Preço: R$ 8,90
- Tipo de entrega: arquivo digital (PDF)
- Arquivo da entrega: `rotina-em-ordem-guia-pratico-de-produtividade-diaria.pdf` (nesta mesma pasta)

## Descrição da oferta (copie e cole)

Este guia prático ensina como organizar sua rotina diária sem fórmulas mirabolantes. Em cinco capítulos diretos, você aprenderá a mapear onde seu tempo é gasto, priorizar tarefas importantes, estruturar sua agenda em blocos focados, reduzir distrações e realizar revisões semanais consistentes. O material traz passos claros, exemplos do dia a dia e exercícios práticos para você aplicar imediatamente em um caderno ou aplicativo básico, conquistando mais clareza e previsibilidade no seu cotidiano.

## O que vem dentro

- Mapeamento e auditoria do tempo diário
- Definição de prioridades com a matriz de importância
- Organização da agenda em blocos de tempo
- Controle de distrações e pausas conscientes
- Revisão semanal e ajustes na rotina

## Para liberar o anúncio

1. Se o relatório da execução disser que o PDF foi hospedado no Drive, o produto já foi criado ativo e com a entrega configurada: pule para o passo 2. Se não, no painel da Cakto abra o produto, configure a entrega com o PDF acima e **ative** o produto.
2. Rode a ação `verificar` no GitHub (Actions → Fábrica de Produtos), ou espere a verificação automática de 6 em 6 horas. O robô só libera se o produto estiver **ativo** e a API devolver o link.
3. Se a API não devolver o link, copie o link de compra do painel e rode a ação `definir-link` com o id `p20261129-1` e o link.
4. Só depois disso os robôs de anúncio passam a divulgar o produto.
