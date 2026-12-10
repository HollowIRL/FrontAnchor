# Cores e papéis semânticos

## Objetivo

Construir uma paleta coerente com a identidade, o contexto e a função da interface, sem recorrer automaticamente às cores mais frequentes nas gerações de IA.

## Aplicabilidade

Criação e revisão de temas, tokens, fundos, textos, ações, estados, gráficos e elementos decorativos.

## Procedimento

1. Identifique cores explicitamente pedidas, ativos de marca, tema e tokens existentes. Determine se o pedido é uma mudança local ou uma nova identidade.
2. Na ausência de direção suficiente, consulte `../workflow/research.md`. Extraia relações de contraste, temperatura, saturação, proporção e uso de destaque, não uma paleta alheia inteira.
3. Defina os papéis necessários: fundo, superfície, texto principal e secundário, borda, ação principal, foco e estados funcionais. Use somente os papéis aplicáveis.
4. Verifique combinações reais, inclusive interações, temas e sobreposições. Documente alterações na paleta ou tokens.

## Regras obrigatórias

- Preserve os códigos, a marca e as restrições de paleta fornecidos pelo usuário. Não introduza uma cor de destaque por preferência própria.
- Se faltarem cores indispensáveis e a paleta não for fechada, complete com neutros compatíveis e informe a decisão. Se o usuário exigir somente cores específicas, tente recombiná-las; não amplie a paleta silenciosamente.
- Em caso de conflito de legibilidade, tente ajustar a aplicação das cores dentro das restrições. Se não houver solução, indique a combinação problemática e proponha um ajuste, sem afirmar conformidade inexistente.
- Sem especificação, fundamente a escolha no contexto e na pesquisa; não escolha azul ou roxo por serem considerados “profissionais”. Não deduza uma paleta de um setor apenas por estereótipos.
- Use a mesma cor semântica para o mesmo significado, salvo contexto explicitamente diferente. Não comunique estado, erro ou seleção apenas pela cor.
- Use tokens semânticos quando a arquitetura permitir; mantenha a fonte de verdade existente. Evite valores arbitrários espalhados pelos componentes.
- Aplique os critérios de contraste de `accessibility.md`. Verifique o contraste sobre o fundo efetivo, inclusive gradientes e transparências.
- Informe brevemente a direção da paleta quando tiver sido delegada ao agente, e o motivo da escolha.

## Padrões a evitar

Gradientes azul-roxo automáticos, cores de destaque em toda superfície, texto secundário excessivamente claro, sombras coloridas sem função, modo escuro imposto sem pedido e cores de marca usadas indiscriminadamente como texto ou fundo.

## Adaptação e exceções

Uma padaria pode empregar creme e terracota se a identidade e as referências sustentarem essa escolha; não é uma receita para todas as padarias. Um produto técnico pode precisar de uma paleta de estados mais ampla; um editorial pode utilizar uma paleta quase monocromática. Gradientes, cores vibrantes e paletas restritas são válidos quando intencionais e compatíveis com a tarefa.

## Validação

- [ ] Cores explícitas e identidade existente foram respeitadas?
- [ ] As cores delegadas têm motivo observável e papéis coerentes?
- [ ] Os estados são compreensíveis sem depender somente da cor?
- [ ] Contraste e foco foram verificados ou identificados como não verificados?
- [ ] Não há cor adicional introduzida sem necessidade?
