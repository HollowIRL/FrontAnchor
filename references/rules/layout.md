# Layout, composição e hierarquia

## Objetivo

Organizar a interface a partir da tarefa e das relações entre conteúdos. Fazer a composição comunicar prioridade antes de acrescentar decoração.

## Aplicabilidade

Estrutura de páginas, navegação, grids, áreas principais, painéis, formulários, fluxos e posicionamento de ações.

## Procedimento

1. Identifique a tarefa principal, tarefas secundárias, ordem de leitura, frequência de uso e conteúdos necessários.
2. Inspecione o projeto existente e as referências: observe estruturas, proporções, agrupamentos e relações entre áreas, não apenas sua aparência.
3. Escolha uma estrutura que permita executar a tarefa: fluxo linear, lista, tabela, painel, composição editorial, espaço de trabalho ou outra solução adequada.
4. Defina alinhamentos, regiões, larguras e comportamento de expansão. Valide com conteúdo e estados realistas antes de detalhar a decoração.

## Regras obrigatórias

- Preserve navegação, padrões de página e comportamento existentes em mudanças locais. Não redesenhe áreas fora do escopo para impor uma nova linguagem.
- Dê prioridade espacial à tarefa principal. A localização e a visibilidade das ações devem refletir frequência, importância e risco.
- Use espaço, alinhamento e hierarquia de títulos como primeira forma de separar seções; se insuficientes, considere divisores, superfícies distintas ou contêineres funcionais.
- Agrupe informações relacionadas e mantenha controles próximos do conteúdo que afetam. Evite repetir títulos e ações sem função.
- Escolha a estrutura conforme os dados: tabelas para comparação de atributos, listas para sequência ou leitura recorrente, grids para itens independentes, formulários conforme a ordem da tarefa. Não force uma distribuição simétrica.
- Planeje a ordem semântica e de foco junto da ordem visual. Não use reposicionamento CSS que torne a navegação por teclado incoerente.
- Não invente seções, indicadores, gráficos ou conteúdo para preencher espaços. Use a composição que o conteúdo real suporta.
- Considere as consequências de textos longos, carregamento, ausência de dados e diferentes resoluções; veja `responsive.md`.

## Padrões a evitar

Hero promocional dentro de uma ferramenta operacional sem motivo; três colunas por conveniência; excesso de caixas; menus laterais em páginas que não precisam deles; grandes áreas vazias que escondem a tarefa; centralização de tudo; sobreposições que bloqueiam a navegação.

## Adaptação e exceções

Simetria pode facilitar comparação; assimetria pode comunicar hierarquia; um hero pode ser central em uma página comercial. A escolha depende do conteúdo e do objetivo, não de uma preferência fixa. Ferramentas especializadas podem exigir áreas redimensionáveis, painéis persistentes ou rolagem interna, desde que o comportamento seja previsível.

## Validação

- [ ] A tarefa principal é identificável e acessível?
- [ ] A estrutura acompanha o conteúdo e não um template genérico?
- [ ] Alinhamentos, regiões e ações mantêm relações claras?
- [ ] A interface funciona com conteúdo maior ou menor do que o exemplo inicial?
- [ ] A ordem visual e a navegação são coerentes?
