# Tarefas, casos, retornos e agenda

## Escolher o registro certo

| Situação | Ação |
|---|---|
| Há trabalho específico necessário | Tarefa vinculada ao negócio/contato, com responsável e prazo. |
| A IA não consegue resolver ou precisa de decisão humana | Caso/handoff conforme recursos disponíveis; tarefa para a atividade concreta, se necessário. |
| Retorno futuro interno | Tarefa ou mecanismo de acompanhamento realmente ativo; registre o que revisar. |
| Compromisso com data e hora acordadas | Agenda, com tipo, responsável, duração e confirmação de disponibilidade. |
| Conversa esperando resposta | Etapa correspondente e condição de revisão; follow-up só se autorizado e configurado. |

## Especificar tarefas

Antes de criar, procure tarefa existente do mesmo objetivo, evitando duplicação em reexecuções. Escreva título acionável, contexto mínimo, dono apropriado, prazo (com fuso quando necessário), critério de conclusão e vínculo. Não invente responsável, disponibilidade ou data combinada. Quando não houver responsável definido, registre o bloqueio e solicite atribuição ao gestor da operação.

Exemplo sintético:
- Título: Conferir informações recebidas para preparar a entrega.
- Vínculo: negócio correspondente.
- Responsável: atendente designado pela equipe.
- Prazo: conforme o acordo interno.
- Critério: insumos verificados e conclusão registrada na tarefa.

Uma tarefa humana pode continuar aberta depois de uma conversa respondida; mantenha o negócio na etapa apropriada. Feche só quando concluída. O caso permite apresentar a situação à equipe com resumo objetivo; não declare transferência realizada se o recurso só propôs uma ação.

## Protocolo compartilhado de tarefa
Use o estado e os identificadores reais retornados pelo CRM. Quando a interface expuser os estados `pending`, `in_progress`, `done` e `cancelled`, interprete-os respectivamente como trabalho pendente, iniciado, aceito como concluído e cancelado com motivo; se a instalação usar outros nomes, mapeie sem criar status fictícios. Dependência externa e decisão necessária são condições do trabalho, não estados inventados.

Registre, nos campos existentes e na descrição quando não houver campo específico: contato e negócio vinculados (quando aplicável), ação concreta, responsável por papel e atribuição real, prazo, dependência ou condição de retomada, fonte/data da evidência, campo/registro a atualizar, resultado esperado e critério de aceite. Use a organização e suas definições vigentes como fonte de verdade. Antes de criar, consulte tarefas abertas e histórico pelo mesmo vínculo e objetivo; atualize a existente, incluindo resposta recebida e novo próximo passo. Compare o valor pretendido ao atual, aplique apenas a alteração autorizada e releia para verificar. Encerre só após verificar resultado e critério de aceite; se não houver trabalho acionável, registre a lacuna em vez de gerar uma tarefa para cada campo vazio.

Na pesquisa pré-contato, crie uma tarefa de validação humana por perfil social candidato distinto quando houver evidência de possível associação, deduplicando por organização, contato, plataforma e URL canônica. Peça confirmação objetiva de identidade, preserve a origem e registre a decisão no CRM; candidato não é fato confirmado. Não transforme tarefas em envio automático de mensagem.

## IA e trabalho futuro

A existência de uma tarefa no CRM não garante que um agente será acordado na data. Para execução futura, confirme que existe gatilho, follow-up ou mecanismo de agenda compatível e habilitado, com teste de execução. Se somente humanos conseguem executar as ações, atribua ao responsável autorizado. Não crie disparos automáticos disfarçados de tarefas.

## Agenda

Consulte disponibilidade e regras da organização antes de agendar. Guarde data/hora, fuso, tipo, duração, participante, dono e compromisso confirmado. Não use agenda para afazeres sem horário; use tarefa. Alterações e cancelamentos devem respeitar autorização e ser confirmados por nova leitura.

## Retorno e responsabilidade

Se uma atividade depender de uma integração externa, confirme que ela pode ser executada com a autorização e a ferramenta disponíveis. Caso a ação não seja possível, registre claramente o que a pessoa responsável precisa fazer, sem marcar como concluído. Para reavaliação automática, configure condição de disparo, janela, limite de tentativas, interrupção após resposta ou encerramento e critério de saída. Não crie um ciclo de tarefas ou contatos repetidos.

## Fila de decisão conjunta e acompanhamento
Mantenha duas listas distintas, por organização e contexto autorizado:

| Lista | Critério de entrada | Tratamento |
|---|---|---|
| Decisão conjunta | Solicitação nova que exige ação, mudança material, decisão de política, aprovação de proposta ou próxima ação efetivamente exigível; há algo concreto que o operador ou a IA precisa resolver agora. | Priorize urgência e impacto, revalide histórico, tarefa, decisões anteriores e prazo; apresente somente um ponto de cada vez, com uma decisão clara. Avance após decisão e execução verificada. |
| Acompanhamento | A nossa parte já foi executada e verificada; falta resposta do cliente, equipe, fornecedor, data programada, ou outra condição externa. | Mantenha a tarefa vinculada, prazo, condição de retomada, evidência e monitoramento ativo. Não reapresente sem novidade nem antecipe tarefa futura. Não encerre artificialmente. |

Tarefa aberta, pendente ou vencida não significa automaticamente que o operador precisa decidir. Um prazo vencido só justifica reabrir o ponto se houver ação concreta e prioritária agora, conforme as regras ou decisão da organização. Use o cadastro e as definições vigentes na organização como fonte de verdade; não imponha uma política genérica de horário, prazo, canal ou prioridade.

Antes de exibir um cartão, confirme que ainda há ação conjunta necessária e identifique qual. Se o ponto ativo deixou de exigir decisão, retire-o da fila sem interpretar isso como aprovação de gravações. Se não houver pontos acionáveis, diga que a fila de decisão está em dia; informe acompanhamentos separadamente quando pertinente, sem reabrir cada caso. Continue revisando também os acompanhamentos e tarefas futuras, silenciosamente quando nada mudou. Não confunda número de tarefas abertas com número de decisões.

Quando houver consulta interna ou externa, determine o canal autorizado e destinatário pelas regras da organização, apresente a consulta para a aprovação exigida e vincule à tarefa a pergunta, evidência de envio, condição de resposta e próxima ação. Reuse e atualize a tarefa existente se o objetivo for o mesmo; não multiplique tarefas nem consultas. Se a resposta vier diretamente ao cliente, registre a evidência, sem duplicar o envio. Quando a resposta ou condição programada criar nova ação, reabra somente o ponto necessário, sob as permissões e regras da organização. Não automatize comunicação externa sem autorização aplicável.

## Planos de tarefa reutilizáveis

Um plano de tarefa é um modelo de atividades repetíveis para um tipo de operação, não uma tarefa isolada nem etapa de funil. Defina nome, gatilho confirmado, vínculo/escopo, pré-requisitos, tarefas com ordem ou dependências, responsável por papel, prazo relativo acordado, resultado verificável, handoff e condição de encerramento. Use o módulo real de planos se estiver disponível e autorizado; senão documente o procedimento e mantenha tarefas vinculadas sem duplicidade. Versione o plano em Markdown separado da execução e do fluxo de atendimento; não publique ou dispare tarefas automaticamente sem autorização e teste.
