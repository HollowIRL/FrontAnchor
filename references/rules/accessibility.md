# Acessibilidade e inclusão

## Objetivo

Manter a interface perceptível, operável e compreensível para diferentes usuários e formas de interação. Acessibilidade é requisito transversal, não estilo estético.

## Aplicabilidade

Todas as interfaces web, componentes e alterações visuais. Adote WCAG 2.2 nível AA como referência técnica geral, salvo requisitos adicionais aplicáveis ao projeto. Esta regra não é uma certificação nem substitui auditoria completa de conformidade.

## Procedimento

1. Identifique o conteúdo, as formas de interação e as exigências de acessibilidade do projeto. Preserve comportamentos acessíveis existentes.
2. Implemente semântica, teclado, foco, contraste, rótulos e estados juntamente com o design, não apenas no final.
3. Verifique os critérios aplicáveis com testes manuais e ferramentas disponíveis. Testes automáticos não cobrem todos os problemas.
4. Registre limitações e conflitos. Não declare conformidade integral quando apenas uma parte dos critérios foi examinada.

## Regras obrigatórias

### Percepção e leitura

- Para texto comum, contraste mínimo de 4,5:1; para texto grande conforme definição WCAG, 3:1 (critério 1.4.3, com as exceções previstas pelo padrão).
- Informações visuais necessárias para identificar controles, estados e objetos gráficos devem alcançar 3:1 contra cores adjacentes quando o critério 1.4.11 se aplicar. Verifique as exceções do padrão.
- Não dependa somente da cor para comunicar significado. Forneça alternativas textuais adequadas a imagens informativas e ignore imagens meramente decorativas na experiência assistiva.
- Permita ampliação de texto a 200% sem perda de conteúdo ou função quando aplicável (1.4.4). Considere reflow a 320 CSS px de largura para conteúdo com rolagem vertical, com as exceções de layout bidimensional essencial (1.4.10).

### Interação e semântica

- Utilize HTML semântico e controles nativos quando adequados. Implemente nome, função e estado acessíveis; ARIA não substitui comportamento de teclado.
- Permita operar funcionalidades por teclado, com ordem de foco lógica, foco visível e foco não inteiramente oculto por conteúdo criado pelo autor (2.1.1, 2.4.3, 2.4.7, 2.4.11). Evite armadilhas de foco.
- Gerencie foco em diálogos e mudanças relevantes. Use os padrões de teclado adequados para componentes complexos e restaure foco quando apropriado.
- Garanta alvos de ponteiro de pelo menos 24 × 24 CSS px ou alternativa de espaçamento/exceção válida do critério 2.5.8. Alvos maiores podem ser necessários conforme o contexto.
- Forneça rótulos, instruções e erros compreensíveis associados aos campos. Anuncie mensagens de estado relevantes por mecanismos adequados quando não houver mudança de foco.
- Respeite movimento reduzido e os critérios aplicáveis a flashes, conteúdo que se move automaticamente e controle de reprodução. Evite conteúdo que possa provocar desconforto ou risco.

## Padrões a evitar

Remover outline sem substituição visível; campos identificados apenas por placeholder; texto de baixo contraste para parecer sofisticado; controles exclusivos de hover; divs clicáveis sem semântica e teclado; diálogos com foco perdido; estados diferenciados apenas por vermelho/verde.

## Adaptação e exceções

Layouts técnicos podem precisar de tabelas, mapas ou visualizações bidimensionais com rolagem própria. Isso não dispensa a acessibilidade dos demais elementos. Logotipos e conteúdo incidental têm exceções específicas de contraste, não uma isenção geral para toda a identidade. Se uma preferência explícita conflitar com acessibilidade, tente resolver dentro das restrições e comunique o conflito sem afirmar conformidade.

## Validação

- [ ] Contraste verificado nos pares e estados relevantes?
- [ ] Teclado, ordem de foco, foco visível e diálogos testados?
- [ ] Nomes, rótulos, semântica, erros e estados acessíveis?
- [ ] Zoom, reflow, alvos e movimento reduzido avaliados?
- [ ] Conteúdo não depende exclusivamente de cor, imagem ou hover?
- [ ] Limites dos testes foram registrados sem alegar conformidade não comprovada?

## Referências técnicas

- [WCAG 2.2 — W3C](https://www.w3.org/TR/WCAG22/)
- [ARIA Authoring Practices Guide — padrões de componentes](https://www.w3.org/WAI/ARIA/apg/patterns/)
- [ARIA Authoring Practices Guide — teclado](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
