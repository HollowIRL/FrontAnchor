# Padrões genéricos e revisão anti-slop

## Objetivo

Detectar decisões repetitivas e sem fundamento que tornam interfaces indistintas. O objetivo não é determinar se uma página foi criada por IA, impor minimalismo ou proibir recursos visuais legítimos.

## Aplicabilidade

Revisão de direção visual, implementação e resultado renderizado. Este arquivo é um índice transversal de alertas; as regras específicas pertencem aos respectivos módulos.

## Procedimento

1. Identifique os elementos que dominam a composição e os padrões repetidos. Examine a página completa, não componentes isolados.
2. Pergunte qual finalidade funcional, comunicativa ou estética cada padrão atende, e em qual evidência do projeto essa escolha se baseia.
3. Quando houver suspeita, consulte a regra correspondente e procure uma solução mais adequada ao contexto. Não substitua automaticamente um clichê por outro.
4. Compare o resultado revisado com a direção visual e, quando disponível, a interface renderizada. Preserve decisões explícitas e padrões existentes fora do escopo.

## Catálogo de alertas

| Sinal | Pergunta de revisão | Regra responsável |
| --- | --- | --- |
| Gradiente azul/roxo, glow ou modo escuro automático | Há identidade ou referência que sustenta a escolha? | [Cores](colors.md) |
| Glassmorphism, sombras ou bordas em toda superfície | A separação melhora leitura, profundidade ou interação? | [Componentes](components.md) |
| Cards para qualquer informação, cards aninhados | Existe independência funcional ou necessidade real de agrupamento? | [Componentes](components.md) |
| Três cards, três benefícios e três ícones em toda seção | A quantidade decorre do conteúdo ou de uma fórmula? | [Layout](layout.md), [Texto](copywriting.md) |
| Hero, slogan e subtítulo em caixa alta numa ferramenta operacional | A composição favorece a tarefa principal? | [Layout](layout.md), [Tipografia](typography.md) |
| Títulos enormes, fonte da moda e texto auxiliar minúsculo | A hierarquia é legível e adequada à tarefa? | [Tipografia](typography.md) |
| Pílulas e badges em toda informação | Há estado ou categoria relevante a comunicar? | [Componentes](components.md) |
| Ícones dentro de quadrados coloridos repetidos | O símbolo auxilia reconhecimento ou somente ocupa espaço? | [Iconografia](iconography.md) |
| Espaços vazios enormes ou caixas excessivamente preenchidas | A densidade atende à frequência de uso e ao conteúdo? | [Espaçamento](spacing.md) |
| Ilustração genérica, mockup fictício ou imagem sem relação | O recurso é autorizado, verdadeiro e útil? | [Imagens](imagery.md) |
| Fade, blur e animação escalonada em tudo | O movimento explica algo ou só atrasa a tarefa? | [Movimento](motion.md) |
| Promessas vagas, depoimentos inventados e métricas falsas | O conteúdo tem base factual e propósito? | [Texto](copywriting.md) |
| Desktop bonito, mobile cortado, foco invisível | A interface continua utilizável fora do cenário ideal? | [Responsividade](responsive.md), [Acessibilidade](accessibility.md) |

## Regras obrigatórias

- Não use este catálogo como lista de proibições absolutas. Uma escolha explicitamente solicitada ou sustentada pelo contexto pode ser válida; requisitos de funcionalidade, autorização de ativos e acessibilidade continuam aplicáveis.
- Não crie uma estética “anti-slop” universal. Minimalismo monocromático, tipografia serifada, cantos retos e layouts editoriais também se tornam genéricos quando usados indiscriminadamente.
- Não use contagens arbitrárias de cards, cores, raios ou animações como medida de qualidade. Julgue a função, coerência, evidência e resultado.
- Não copie a identidade de uma referência para escapar de um padrão interno. Quando faltar fundamento visual, consulte `../workflow/research.md`.
- Corrija problemas identificados dentro do escopo; informe conflitos ou limitações que impeçam uma solução.

## Validação

- [ ] Decisões dominantes têm fundamento no projeto, na solicitação ou em referências observadas?
- [ ] A composição não resulta de fórmulas repetidas sem função?
- [ ] Alertas encontrados foram avaliados individualmente e corrigidos quando pertinentes?
- [ ] A revisão não impôs um novo template estético?
