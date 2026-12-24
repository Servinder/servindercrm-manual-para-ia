# Diagnóstico e validação

## Se o agente não respondeu

Investigue na ordem: canal e autorização de atendimento → mensagem no Inbox → modo da conversa → configuração/roteador e versão publicada → janela de resposta → fila/execução → resultado e vetos → envio e entrega.

Separe janela de resposta de janela de disparo. Um teste em sandbox pode retornar texto e indicar que o envio real seria adiado. Não conclua que a janela é a causa sem conferir horários, fuso e a execução daquela mensagem. Não abra atendimento 24 h por padrão: siga a política da empresa.

## Se o card ou campo não foi preenchido

Confira registro correto, chave e escopo do campo, tipo, permissão, versão/fluxo publicado, resultado real da ferramenta e nova leitura da ficha. Uma proposta de ação ou mensagem de intenção não é prova de persistência. Se o conector só edita o negócio, não alegue atualização do contato. Não execute mutações por SQL para contornar ausência de ferramenta.

## Se o agente errado respondeu

Confirme o canal, roteador ativo, vínculo direto, regra selecionada, fallback, versão dos agentes e modo da conversa. Faça teste positivo e negativo com identidades de teste autorizadas. Rota restrita que não foi testada não deve receber capacidade administrativa. Mantenha o agente restrito em rascunho até verificar.

## Aceite de mudanças

| Verificação | Evidência |
|---|---|
| Configuração salva | Reabrir tela ou reler via conector na organização correta. |
| Agente publicado | Versão corrente e canal/roteador confirmado. |
| Teste de modelo | Entrada, resposta, ações e vetos observados em ambiente de teste. |
| Integração real | Mensagem teste recebida e resposta entregue no canal. |
| Mudança de negócio/contato | Registro correto relido com valor e etapa esperados. |
| Tarefa/caso/agenda | Registro criado, vinculado, responsável e status conferidos. |
| Roteamento restrito | Resultado esperado para autorizado e negação para não autorizado. |

Quando faltar uma evidência, declare 'não validado'. Se um erro for persistente ou a ação for externa, limite tentativas e preserve o histórico. Verifique processamento antes de repetir uma gravação ou mensagem, para não duplicar efeitos.

## Indicadores operacionais

Para medir, identifique período, fuso, população, definição e origem. Exemplos: tempo até primeira resposta, idade do card por etapa, tarefas vencidas, conversas em espera, frequência de handoff, conversão por resultado, uso/custo de IA. Conte resultados concretos, não somente respostas simuladas ou previsões. Prefira relatórios agregados; use o mínimo de mensagens reais necessário e não exporte dados pessoais para o manual.

## Teste mínimo antes de habilitar um fluxo

Teste, conforme o escopo: primeira mensagem, retorno à conversa existente, identidade ambígua, ferramenta ausente, entrada inesperada, campo sem valor informado, ação humana, repetição do mesmo evento e interrupção após conclusão. Para rota restrita, inclua remetente autorizado e não autorizado. Use dados sintéticos e a organização de teste autorizada; não habilite automação baseada apenas em uma resposta textual.
