# Espaçamento e densidade

## Objetivo

Usar espaço para expressar relações, orientar leitura e acomodar interações, sem impor densidade ou escala fixa a todos os projetos.

## Aplicabilidade

Margens, preenchimentos, gaps, ritmo vertical, alinhamentos, altura de linhas e controles, áreas de toque e largura de regiões.

## Procedimento

1. Identifique a densidade atual ou desejada, frequência de uso, quantidade de conteúdo, dispositivos e exigências de interação.
2. Observe nas referências relações de proximidade e proporções, não apenas valores de pixels.
3. Reutilize uma escala existente; caso não exista, defina poucos valores reutilizáveis para relações recorrentes.
4. Revise o conjunto em diferentes resoluções e estados de conteúdo.

## Regras obrigatórias

- Use proximidade para indicar relação: itens do mesmo grupo geralmente ficam mais próximos entre si do que de outros grupos.
- Mantenha espaçamento e alinhamento coerentes entre elementos equivalentes. Variações devem acompanhar mudanças de função ou hierarquia.
- Use a escala como ferramenta de consistência, não como obrigação de aplicar múltiplos exatos a cada detalhe. Ajustes ópticos justificados são permitidos.
- Evite somar padding de vários contêineres sem necessidade; examine o espaçamento resultante, não apenas os valores individuais.
- Não reduza áreas interativas ou legibilidade para aumentar densidade. Consulte os alvos de interação em `accessibility.md`.
- Não crie grandes espaços vazios para simular sofisticação quando isso afasta ações frequentes ou exige rolagem desnecessária.
- Não comprima conteúdo para satisfazer uma altura fixa; permita que regiões cresçam, quebrem ou reorganizem o conteúdo de forma previsível.

## Padrões a evitar

Gaps aleatórios, todos os elementos separados pela mesma distância independentemente da relação, áreas vazias enormes em sistemas operacionais, linhas excessivamente apertadas, padding duplicado em cards e alturas fixas incompatíveis com textos longos.

## Adaptação e exceções

Uma composição editorial pode ter ritmo amplo e variável. Uma tabela operacional pode usar densidade alta para comparação. Uma interface tátil pode exigir alvos maiores e espaçamento diferente. Espaço negativo pode ter finalidade estética legítima se não prejudicar a tarefa.

## Validação

- [ ] Os agrupamentos são perceptíveis sem bordas adicionais?
- [ ] Elementos equivalentes mantêm ritmo e alinhamento consistentes?
- [ ] A densidade é compatível com a tarefa e os dispositivos?
- [ ] Alvos interativos e textos permanecem utilizáveis?
