# Componentes e agrupamentos

## Objetivo

Escolher componentes pela função, evitar fragmentação visual e garantir consistência entre controles equivalentes.

## Aplicabilidade

Cards, tabelas, listas, botões, links, formulários, badges, diálogos, menus, abas, painéis e estados de interação.

## Procedimento

1. Identifique a função do elemento: informar, navegar, executar ação, coletar dados, selecionar ou agrupar.
2. Procure um componente equivalente no projeto. Reutilize-o antes de criar uma variação.
3. Selecione o componente mais simples que atende à função. Defina os estados relevantes e a semântica antes de estilizar.
4. Valide a interação com conteúdo realista e dispositivos pertinentes.

## Regras obrigatórias

- Separe conteúdo primeiro por espaço e alinhamento. Use cards quando representarem itens independentes (por exemplo, comparáveis, clicáveis ou removíveis) ou quando uma superfície delimitada ajudar concretamente a tarefa.
- Evite card dentro de card. Aninhamento só é aceitável se representar uma relação funcional clara e não criar bordas, sombras ou preenchimentos redundantes.
- Use botão para ações e link para navegação. Prefira elementos HTML nativos e bibliotecas já adotadas; não recrie controles padrão sem motivo.
- Defina uma ação primária por região ou tarefa quando houver uma hierarquia clara. Diferencie ações secundárias e destrutivas conforme seus efeitos reais, não por ornamentação.
- Use rótulos visíveis para campos, instruções próximas e mensagens de erro associadas. Placeholder não substitui rótulo.
- Não introduza controles que pareçam funcionais mas não tenham comportamento. Em protótipos, identifique explicitamente as interações simuladas ou não implementadas.
- Preveja estados aplicáveis: repouso, hover, foco, pressionado, seleção, desabilitado, carregamento, sucesso, erro e ausência de dados. Não crie estados fictícios nem prometa ações concluídas antes de sua confirmação.
- Badges devem transmitir uma categoria ou estado útil. Não transforme informação comum em pílulas sem necessidade. Siga `iconography.md` para ícones e `accessibility.md` para semântica e teclado.

## Padrões a evitar

Cards para qualquer frase, caixas dentro de caixas, sombras em todos os componentes, botões idênticos com importâncias diferentes, múltiplos estilos para a mesma ação, excesso de badges, diálogos para tarefas simples e ícones decorativos que não ajudam a decisão.

## Adaptação e exceções

Cards podem ser apropriados para produtos, projetos ou conteúdos independentes. Em um painel, indicadores podem ficar diretamente em uma faixa e gráficos abaixo, separados por títulos e espaço. Tabelas densas e controles compactos podem ser adequados a tarefas repetitivas, desde que continuem legíveis e acessíveis.

## Validação

- [ ] Cada componente tem função identificável e comportamento coerente?
- [ ] O conteúdo requer realmente uma superfície independente?
- [ ] Ações equivalentes têm aparência e semântica equivalentes?
- [ ] Estados relevantes são apresentados e testados?
- [ ] Não há controle enganoso, duplicação visual ou agrupamento gratuito?
