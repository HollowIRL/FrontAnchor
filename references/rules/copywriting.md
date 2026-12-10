# Escrita e conteúdo de interface

## Objetivo

Produzir textos que pertençam ao produto e ajudem o usuário a entender, decidir ou agir. Evitar a escrita genérica associada a conteúdo produzido por IA, sem transformar a regra em uma lista mecânica de palavras proibidas.

## Aplicabilidade

Todo texto visível ou acessível: títulos, navegação, botões, formulários, cards, mensagens de erro, estados vazios, notificações, textos alternativos e metadados. Preserve o idioma, o registro e os termos do projeto.

## Procedimento

1. Identifique o que o produto faz, para quem, qual tarefa a página atende e quais fatos estão disponíveis.
2. Inspecione o vocabulário existente, materiais de marca e referências relevantes. Use os mesmos nomes para as mesmas entidades e ações.
3. Escreva a informação necessária no lugar em que ela é útil. Dê preferência a verbos concretos para ações e nomes claros para destinos.
4. Revise cada texto em seu contexto visual: não escreva parágrafos explicativos para compensar navegação, rótulos ou controles mal definidos.

## Regras obrigatórias

- Não invente funcionalidades, números, depoimentos, clientes, avaliações, certificações, prêmios ou garantias. Quando um dado essencial faltar, solicite-o ou utilize um marcador explícito de pendência em protótipos, informando o usuário. Nunca publique marcadores como conteúdo real.
- Não atribua afirmações a fontes vagas, como “especialistas afirmam” ou “estudos mostram”.
- Não reescreva texto fornecido pelo usuário sem autorização. Se houver problema, indique-o e sugira uma alternativa.
- Rótulos de ação devem indicar o que ocorre: “Salvar alterações”, “Criar conta”, “Exportar CSV”. Não prometa um resultado que o sistema não executa.
- Em mensagens de erro, explique o problema conhecido e a próxima ação possível. Não atribua causas desconhecidas nem exponha dados sensíveis ou detalhes internos desnecessários.
- Escreva textos alternativos conforme a finalidade da imagem; consulte `imagery.md`. Não use o mesmo texto como legenda e descrição acessível sem necessidade.

## Padrões a evitar

Evite inflar a importância de fatos (“um marco”, “papel crucial”, “cenário em constante evolução”), propaganda vazia (“solução inovadora”, “experiência única”, “revolucionário”) e fórmulas retóricas repetidas:

- “Não é apenas X, é Y”; “X em vez de Y” quando usados apenas como efeito retórico.
- “Sem X. Sem Y. Só Z.”; perguntas retóricas seguidas da própria resposta.
- Grupos de três por reflexo; gerúndios que acrescentam uma interpretação genérica (“..., garantindo mais eficiência”).
- “Serve como”, “se destaca como” e “conta com” quando “é” ou “tem” são mais claros.
- Travessões em série, emojis decorativos em seções, negrito indiscriminado e listas de termos em negrito quando um parágrafo resolveria.
- Títulos Com Todas As Iniciais Maiúsculas em português, salvo convenção explícita da marca.

Palavras que merecem revisão, não proibição absoluta:

- Português: além disso (abrindo frase por reflexo), crucial, fundamental, robusto, potencialize, impulsione, eleve, desbloqueie, transforme, jornada, ecossistema, mergulhe, descubra o poder de, no mundo atual.
- Inglês: delve, crucial, pivotal, testament, tapestry, landscape, foster, enhance, underscore, showcase, boasts, seamless, elevate, unlock, empower.

Uma palavra técnica ou de marca legítima pode ser mantida. O problema é a falta de conteúdo, não a ocorrência isolada.

## Exemplos

| Evite | Prefira, se verdadeiro |
| --- | --- |
| Eleve sua gestão a um novo patamar | Agende consultas e envie lembretes aos pacientes |
| Solução robusta e inovadora | Funciona no navegador, sem instalação |
| Comece sua jornada | Criar conta |
| Algo deu errado! | Não foi possível salvar. Tente novamente. |
| Nada por aqui ainda! | Nenhum chamado encontrado para estes filtros. |

## Adaptação e exceções

Interfaces promocionais podem ter voz expressiva quando sustentada por uma identidade e fatos. Interfaces operacionais favorecem concisão e termos recorrentes; as técnicas preservam nomenclatura e unidades. Conteúdo legal, citações e textos de marca não devem ser alterados sem pedido.

## Validação

- [ ] O texto é específico do produto e da tarefa, ou poderia aparecer em qualquer concorrente?
- [ ] Cada afirmação factual tem fundamento? Pendências estão identificadas?
- [ ] Botões, erros e estados vazios comunicam a ação ou condição real?
- [ ] Idioma, nomes e registro são consistentes? O texto cabe sem truncamento indevido?
- [ ] A revisão removeu clichês, em vez de apenas trocar seus sinônimos?

## Referência

- [Wikipedia — Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), referência da regra original; use como repertório de revisão, não como detector de autoria.
