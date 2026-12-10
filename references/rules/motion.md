# Movimento e transições

## Objetivo

Usar movimento para explicar mudanças, fornecer feedback e preservar orientação espacial, sem criar atrasos ou distrações desnecessárias.

## Aplicabilidade

Transições CSS, animações de entrada e saída, mudanças de estado, carregamento, navegação, efeitos de rolagem e interações animadas.

## Procedimento

1. Identifique o objetivo de cada movimento: feedback, continuidade espacial, progressão, narrativa ou expressão visual autorizada.
2. Reutilize padrões e tokens de movimento existentes. Se delegados, observe o comportamento das referências quando houver acesso a uma interface navegável.
3. Selecione duração e intensidade proporcionais à mudança, frequência e contexto de uso. Não invente uma escala obrigatória para todos os projetos.
4. Teste interação durante a transição, repetição, interrupção, preferência por movimento reduzido e desempenho.

## Regras obrigatórias

- Não acrescente animações a todos os elementos apenas para transmitir modernidade. Toda animação deve ter motivo contextual.
- Feedback de interação deve ser perceptível e não impedir a ação seguinte sem necessidade. Não use atraso decorativo para simular processamento.
- Respeite `prefers-reduced-motion`. Reduza ou elimine movimento não essencial sem remover informação, feedback ou funcionalidade.
- Evite movimento contínuo, paralaxe intensa, flashes e mudanças inesperadas de posição. Conteúdo que se move automaticamente deve atender aos requisitos de controle e segurança aplicáveis de `accessibility.md`.
- Não exiba porcentagens, barras de progresso ou conclusões fictícias. Se a duração real for desconhecida, utilize estado indeterminado adequado.
- Não introduza bibliotecas de animação sem necessidade ou contra a arquitetura existente. Prefira técnicas compatíveis com desempenho e manutenção do projeto.
- Preserve foco e semântica durante abertura, fechamento e mudanças de estado de componentes. Transições não podem ocultar a única forma de acessar uma ação.

## Padrões a evitar

Animação escalonada em todos os cards, fade-in obrigatório a cada visita, elementos flutuantes sem finalidade, hover que desloca conteúdo adjacente, animações demoradas em tarefas repetitivas e carregamento artificial para parecer sofisticado.

## Adaptação e exceções

Uma experiência comercial, editorial ou de entretenimento pode usar movimento expressivo quando fizer parte da narrativa. Em interfaces operacionais e técnicas, feedback imediato e estabilidade normalmente têm maior prioridade. Movimento essencial à compreensão deve ter alternativa adequada quando possível.

## Validação

- [ ] Cada movimento tem finalidade clara e intensidade proporcional?
- [ ] A tarefa permanece acessível com movimento reduzido?
- [ ] Interações rápidas ou repetidas não ficam bloqueadas?
- [ ] O movimento não inventa progresso nem prejudica foco, leitura ou desempenho?
