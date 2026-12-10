# Tipografia

## Objetivo

Estabelecer uma hierarquia legível e uma voz tipográfica adequada à identidade e à tarefa, em vez de escolher fontes e tamanhos por hábito do modelo.

## Aplicabilidade

Títulos, corpo de texto, rótulos, tabelas, navegação, dados numéricos, códigos e textos auxiliares.

## Procedimento

1. Examine fontes, pesos e escalas existentes. Identifique idioma, caracteres necessários, extensão do conteúdo e contexto de leitura.
2. Quando a escolha estiver delegada, examine as referências visuais: proporção entre títulos e corpo, famílias, pesos, largura de leitura e densidade.
3. Defina poucos papéis tipográficos coerentes com o projeto (por exemplo: título de página, seção, corpo, rótulo, dado e texto auxiliar). Reutilize tokens.
4. Teste com conteúdo realista, incluindo textos longos, acentos, números e mudanças de resolução.

## Regras obrigatórias

- Preserve a tipografia existente ou solicitada, salvo mudança autorizada. Não adicione fontes externas sem necessidade; verifique disponibilidade, licença e estratégia de carregamento quando usar uma nova família.
- Escolha tamanho, peso, altura de linha e largura de leitura em conjunto. Não use um tamanho universal para todas as interfaces.
- Faça a hierarquia visual acompanhar a hierarquia semântica do conteúdo. Não use cabeçalhos apenas como meio de obter um tamanho; preserve a estrutura HTML apropriada.
- Diferencie níveis pela menor variação suficiente de tamanho, peso, posição ou espaçamento. Evite tornar toda informação importante simultaneamente.
- Não reduza texto até ficar ilegível para manter uma caixa de tamanho fixo. Permita quebra, expansão ou truncamento com acesso ao valor completo quando necessário.
- Para dados tabulares, considere alinhamento numérico e numerais tabulares quando favorecerem a comparação. Use fonte monoespaçada quando código, identificadores ou alinhamento realmente a exigirem.
- Garanta fallback apropriado, caracteres do idioma e ampliação do texto sem perda de informação; consulte `accessibility.md` e `responsive.md`.

## Padrões a evitar

Títulos gigantes em ferramentas de trabalho, texto auxiliar sistematicamente minúsculo, subtítulos em caixa alta com espaçamento excessivo, mistura gratuita de famílias, pesos muito finos sobre fundos complexos, uso automático da mesma fonte em todos os projetos e negrito como substituto para hierarquia.

## Adaptação e exceções

Em páginas comerciais ou editoriais, uma escala expressiva pode comunicar identidade. Em tabelas e ferramentas técnicas, priorize leitura recorrente e precisão. Não imponha Inter, fontes serifadas, monoespaçadas ou uma proporção matemática específica como padrão universal.

## Validação

- [ ] Os níveis tipográficos correspondem a funções diferentes?
- [ ] A fonte atende ao idioma, à identidade e ao contexto?
- [ ] Textos longos, números e zoom preservam a leitura e a tarefa?
- [ ] A hierarquia funciona sem depender apenas de tamanho exagerado?
