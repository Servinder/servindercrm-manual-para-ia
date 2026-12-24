# Funil de negócios

O funil acompanha o objetivo real do relacionamento. Ganho pode ser uma dúvida atendida, uma entrega comunitária ou uma venda efetiva. Valor ausente ou zero é válido quando não há cobrança conforme a configuração da empresa. Não crie contrato, cobrança ou comanda automática por uma interação gratuita.

## Projetar etapas

Para cada etapa, defina nome, significado, critério de entrada/saída, próximo destino permitido, probabilidade (coerente com o conceito do funil), janela de esfriamento, aviso na Central, agente/roteador responsável e motivos de encerramento. Verifique se o produto impõe etapas finais e como calcula seus indicadores. Probabilidade ilustrativa de avanço não é uma previsão estatística de receita.

### Exemplo de funil de atendimento e entrega não necessariamente comercial

Esta sequência é um modelo adaptável, não uma configuração obrigatória para clientes.

| Etapa | Avanço ilustrativo | Esfriamento ilustrativo | Critério |
|---|---:|---:|---|
| Bem-vindo | 10% | 4 h | Chegou uma nova mensagem relevante; precisa de atenção. |
| Primeiro contato | 20% | 8 h | Primeira resposta efetivamente enviada. |
| Triagem | 30% | 12 h | Revisar histórico, contato, contexto, preferências e assunto; validar duplicidade e encaminhamento. |
| Aguardando equipe | 40% | 24 h | Existe ação humana pendente, com responsável definido. |
| Aguardando pessoa | 50% | 72 h | Já houve resposta e falta retorno específico do contato. |
| Primeiro passo | 70% | 48 h | Decisão de agir, com entregáveis e tarefas definidos; contrato só quando aplicável. |
| Pronto para produzir | 90% | 72 h | Insumos e decisão confirmados; pronto para execução. |
| Concluído | 100% | — | Resultado ou entrega efetivamente verificado. |
| Cancelado | 0% | — | Motivo real registrado após revisão ou desistência. |

No exemplo, a Central avisa em Aguardando equipe e Pronto para produzir, quando alguém precisa agir. A equipe pode ajustar prazos conforme capacidade, horário, urgência e duração típica de cada etapa. Frio significa revisar, não cancelar automaticamente nem enviar mensagem sem autorização.

## Destinos do card e automações

- Relacione os eventos reais do sistema aos estágios que realmente correspondem a eles. Ex.: novo contato → Bem-vindo; primeira resposta → Primeiro contato; qualificação → Triagem.
- Se uma transição genérica não tiver correspondência segura, escolha não mover automaticamente, quando disponível. Evite mapear qualquer qualificação para ganho ou negociação.
- Posicione o card conforme a evidência; não retroceda de uma etapa avançada só porque chegou outra mensagem sem ler as pendências.
- Não trate sequência visual como automação executada. Valide gatilhos, condições, permissões, destinos e resultado no card.
- Use o roteador quando for a política adotada; só vincule um agente diretamente à etapa depois de conferir o impacto sobre os canais e as rotas.
- Evite ativar cobrança automática, comanda ou disparos por ganho sem finalidade e autorização explícitas.

## Vocabulário e motivos

Adote termos claros como Contato, Negócio, Concluído e Cancelado quando o relacionamento não for exclusivamente venda. Motivos de resultado devem dizer o que aconteceu: dúvida atendida, indicação registrada, entrega realizada ou parceria concretizada. Motivos de encerramento podem incluir desistência explícita, inviabilidade, duplicidade confirmada, fora do escopo ou sem retorno após revisão. Só registre o motivo que corresponde ao caso.

## Indicadores e manutenção

Confirme se o campo de probabilidade é empregado pelo CRM em previsão financeira, indicadores de ganho ou outros relatórios. Se for, não o trate como porcentagem objetiva de trabalho concluído: defina o significado operacional com a equipe. Mantenha razões de ganho e perda compatíveis com os resultados reais. Antes de mudar etapas existentes, identifique cards e regras vinculadas; preserve identificadores e históricos sempre que possível. Não exclua etapas ocupadas nem altere mapas automáticos sem planejamento de migração e teste.
