# Agentes, roteadores, fluxos e capacidades

## Arquitetura orientada por função

Uma mesma empresa pode reutilizar agentes em situações distintas quando o roteamento, canais e recursos efetivamente suportam isso. Comece pelo trabalho que o agente precisa executar e pela menor combinação de permissões. Não crie agentes por rede se as funções forem equivalentes e o produto permitir reaproveitamento.

| Função (exemplo) | Responsabilidade | Capacidades a confirmar |
|---|---|---|
| Atendimento | Acolher, entender, responder e pedir dados necessários | Contexto da conversa, conhecimento, resposta autorizada. |
| Triagem/relacionamento | Identificar assunto, revisar registros, manter contexto e etapa | Busca/edição de contato, negócio, campos, tags. |
| Execução/produção | Organizar tarefas, encaminhar à equipe, acompanhar entrega | Tarefas, casos, agenda e recursos de execução aplicáveis. |

Isto é um desenho de papéis, não afirmação de que o CRM permita delegação direta entre agentes. Verifique se a troca depende de roteador, etapa, intenção, humano ou fluxo e se o canal suporta a configuração. Nunca dê a um atendimento público capacidade administrativa desnecessária.

## Configurar de forma verificável

1. Levante canais ativos, papéis, funis e critérios, permissões do atendente, horários, conhecimento autorizado e limites de promessas.
2. Confirme credencial e modelo disponíveis, ferramentas de cada agente, capacidade dos campos e módulos. Verifique cada ação necessária; não habilite pacote inteiro somente para testar uma ferramenta.
3. Defina instruções claras de propósito, regras da empresa, linguagem, limites, situações e passagem para pessoa. Catálogo e conhecimento devem ser fontes de preços, horários e políticas; não duplique valores que possam divergir no prompt.
4. Crie versão em rascunho. Teste casos representativos, ferramentas, vetos e recusas. Um 'vou registrar' não é gravação; confira o resultado da ação.
5. Configure roteadores por intenção ou condição que o produto realmente suporta. Defina fallback seguro e regras para destinatários específicos. Teste com remetentes autorizados e não autorizados antes de usar uma rota restrita. Uma regra salva não comprova isolamento.
6. Publique com autorização explícita e valide canal real com contato de teste. Preserve canais existentes, configurações anteriores e meios de reversão.
7. Revise execuções, custos, casos, mensagens entregues e registros criados. Corrija a causa identificada, sem reescrever todo o agente por falha de conexão.

## Diferenças úteis

- Roteador decide o destino da conversa conforme regras suportadas. Não é necessariamente um executor de tarefas nem uma garantia de isolamento.
- Fluxo de atendimento pode conduzir perguntas e gravar respostas; verifique se a chave corresponde ao campo, tipo e escopo, e se o fluxo publicado executa de fato.
- Follow-up retoma uma conversa ou executa ações conforme gatilhos, condições e regras de envio. Não é sinônimo de tarefa ou agenda.
- Conhecimento fornece materiais da organização. Confira indexação/prontidão e quais agentes consultam cada fonte.
- Memória da organização guarda regras de operação; contexto de contato permanece na ficha apropriada.
- MCP externo exige ferramentas autorizadas específicas. A opção de escrita no servidor não comprova que exista uma ação concreta de edição.

## Limites de publicação e acesso

Não publique agente administrativo cujo acesso ainda não foi comprovado. Não altere fallback para um agente privilegiado disponível ao público. Se uma ferramenta faltar (por exemplo, edição de produtos ou mudança de etapa), informe a lacuna; use interface autorizada ou ação humana em vez de alegar execução. Uma ferramenta de busca não implica ferramenta de escrita.

## Revisão de versões e transferência

Registre a versão publicada e o estado do roteamento antes da mudança; mantenha uma referência para reversão. Para cada função, anote as ações necessárias, as ferramentas efetivamente observadas, os campos/escopos acessíveis e a evidência de teste. A passagem entre agentes ou para humano precisa manter o contexto, o estado do atendimento e a responsabilidade pelo próximo passo. Não duplique regras de sistema e conteúdo de conhecimento dentro de vários prompts. Antes de ampliar permissões, verifique se uma ferramenta mais restrita resolve a mesma tarefa.
