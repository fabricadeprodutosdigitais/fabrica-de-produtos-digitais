# Ficha do produto: Guia Prático de Marketing Digital para Pequenos

Produto do catálogo `p20261203-1`.

Se a criação por API estiver ligada (`FABRICA_DRY_RUN=false`), o produto já foi criado na Cakto com estes dados e está em `waiting_config`. Se não, cadastre-o na Cakto com estes dados.

**O NOME precisa ficar exatamente assim**: o robô encontra o produto pelo nome (sem diferença de acento ou maiúscula) e então libera o anúncio sozinho.

- Nome: Guia Prático de Marketing Digital para Pequenos
- Preço: R$ 19,90
- Tipo de entrega: arquivo digital (PDF)
- Arquivo da entrega: `guia-pratico-de-marketing-digital-para-pequenos.pdf` (nesta mesma pasta)

## Descrição da oferta (copie e cole)

Guia prático em PDF que traz, em cinco capítulos, orientações detalhadas para montar a presença digital de micro e pequenos negócios. Cada capítulo apresenta passos concretos, um exemplo ilustrativo fictício (Maria, padaria; Ana, loja de artesanato; Carlos, academia; Júlia, floricultura) e um mini‑exercício para aplicar no seu negócio. O conteúdo ajuda a economizar tempo, organizar as ações e melhorar o aprendizado de marketing digital.

## O que vem dentro

- Definição de público‑alvo e proposta de valor
- Configuração de perfis nas redes sociais e no Google Meu Negócio
- Planejamento de conteúdo com calendário de 30 dias
- Criação e gestão de anúncios pagos com controle de orçamento
- Acompanhamento semanal de métricas e ajustes de estratégias

## Para liberar o anúncio

1. Se o relatório da execução disser que o PDF foi hospedado no Drive, o produto já foi criado ativo e com a entrega configurada: pule para o passo 2. Se não, no painel da Cakto abra o produto, configure a entrega com o PDF acima e **ative** o produto.
2. Rode a ação `verificar` no GitHub (Actions → Fábrica de Produtos), ou espere a verificação automática de 6 em 6 horas. O robô só libera se o produto estiver **ativo** e a API devolver o link.
3. Se a API não devolver o link, copie o link de compra do painel e rode a ação `definir-link` com o id `p20261203-1` e o link.
4. Só depois disso os robôs de anúncio passam a divulgar o produto.
