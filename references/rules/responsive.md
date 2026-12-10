# Responsividade e adaptação

## Objetivo

Preservar conteúdo e funcionalidades relevantes em diferentes tamanhos de tela e formas de interação, sem impor a mesma composição a todos os dispositivos.

## Aplicabilidade

Páginas, aplicações web, navegação, tabelas, formulários, painéis, conteúdo visual e componentes que variam com tamanho de viewport, contêiner ou ampliação.

## Procedimento

1. Identifique dispositivos, tarefas e restrições conhecidas. Em projetos existentes, inspecione breakpoints e padrões antes de alterá-los.
2. Estabeleça a ordem de conteúdo e ações que precisam permanecer disponíveis. Determine onde a composição deixa de funcionar e precisa mudar.
3. Use layouts fluidos, dimensões flexíveis e breakpoints motivados pelo conteúdo. Adapte controles e navegação conforme a modalidade de interação.
4. Renderize em tamanhos representativos, incluindo limites em que o layout muda e conteúdo longo. Se o ambiente não permitir, faça revisão estática e registre a limitação.

## Regras obrigatórias

- Preserve a tarefa principal e as ações essenciais. Não esconda funcionalidades em telas menores sem alternativa utilizável e justificativa.
- Evite rolagem horizontal da página, cortes e sobreposições involuntárias. Permita rolagem local quando conteúdo bidimensional realmente exigir, como tabelas e visualizações, sem comprometer o restante.
- Não trate a versão mobile como uma miniatura do desktop. Reorganize grupos, navegação, colunas e ações conforme as necessidades da tarefa.
- Não use largura ou altura fixa quando o conteúdo precisa adaptar-se a texto longo, tradução, zoom ou janela redimensionável.
- Garanta que menus, diálogos, cabeçalhos fixos e barras de ação não impeçam leitura, foco ou acesso aos controles. Considere teclado virtual em formulários móveis.
- Não dependa apenas de hover. Considere ponteiro, toque e teclado. Consulte `accessibility.md` para reflow e alvos.
- Preserve identidade, hierarquia e significado durante mudanças de layout; não altere a ordem de foco de forma incoerente com a composição.
- Teste os tamanhos exigidos pelo projeto. Sem especificação, selecione uma amostra de telas estreitas, intermediárias e largas (por exemplo, 360, 768 e 1440 CSS px), e verifique transições entre elas. São amostras de teste, não breakpoints prescritos.

## Padrões a evitar

Tudo empilhado sem hierarquia; navegação móvel inexistente; tabelas espremidas até perder legibilidade; textos e botões cortados; layout que só funciona no viewport da referência; componentes duplicados sem preservar estado e semântica.

## Adaptação e exceções

Uma ferramenta explicitamente desktop-only pode priorizar seu ambiente e declarar os limites de suporte, sem ignorar ampliação, redimensionamento e requisitos aplicáveis de acessibilidade. Uma interface técnica complexa pode preservar uma área de trabalho bidimensional enquanto controles e informações periféricas se adaptam.

## Validação

- [ ] A tarefa principal funciona nos tamanhos e dispositivos definidos?
- [ ] Não há overflow, cortes ou sobreposição indevida?
- [ ] Conteúdo longo, zoom, navegação e foco foram verificados?
- [ ] Ações essenciais permanecem disponíveis por toque, teclado e ponteiro conforme aplicável?
- [ ] Os tamanhos testados e limitações foram registrados?
