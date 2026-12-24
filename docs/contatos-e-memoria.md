# Contatos, contexto, preferências e negócios

## Modelo de informação

| Registro | Finalidade |
|---|---|
| Contato | Identidade e relacionamento ao longo do tempo; uma ficha por pessoa confirmada. |
| Conversa | Histórico real de uma interação por canal. |
| Negócio | Objetivo ou oportunidade concreta, com etapa e próximos passos. Pode ser gratuito. |
| Contexto | Resumo atual e útil da relação, fatos e decisões anteriores, pendências relevantes. |
| Preferências | O que a pessoa declarou desejar ou preferir. Não preencher por inferência. |
| Memória da organização | Regras, posicionamento e práticas gerais da empresa, não um dossiê individual. |
| Etiqueta | Classificação útil e verificável de assunto ou fluxo, evitando duplicidade. |

## Triagem e atualização

1. Localize o contato pelo identificador do canal, telefone, usuário ou outra evidência disponível. Nome semelhante não é confirmação de identidade.
2. Consulte conversas abertas/arquivadas e negócios pertinentes. Se houver duplicidade suspeita, compare origem, identificadores e histórico; confirme antes de juntar. Evite perder mensagens, tarefas, negócios ou vínculos. Uma junção irreversível não é mero ajuste de texto.
3. Classifique o assunto segundo o vocabulário da organização (por exemplo, dúvida, sugestão, comentário, indicação ou outro assunto). Não crie etiquetas de atributos sensíveis.
4. Atualize o Contexto com resumo objetivo, datado quando for relevante. Preserve fatos válidos anteriores e substitua apenas informação comprovadamente superada. Atualize Preferências apenas quando houver declaração clara.
5. Se a empresa tiver campos personalizados, verifique tipo, chave, escopo e permissão. Dois campos com a mesma chave aparente podem pertencer a contato e negócio; gravar no negócio não prova que a ficha do contato foi atualizada.
6. Releia a ficha correspondente após gravar. Se faltar histórico, registre a limitação e não preencha com conjecturas. Enriquecimento externo só quando pertinente, autorizado e com fonte pública verificável; não colete dados privados ou sensíveis sem necessidade.

### Campos recomendados, quando aplicáveis

- **Contexto**: texto longo, escopo contato.
- **Preferências**: texto longo, escopo contato; opcional.
- **Modalidade**: campo de negócio (gratuito, pago, a definir), se útil.
- **Formato/entrega**: seleção ou texto conforme a operação, no negócio.

A criação dos campos é uma recomendação de modelagem, não instrução de modificar todos os tenants. Verifique se os agentes podem ler/escrever cada campo e não presuma que um campo de contato tenha a mesma configuração de IA de um campo de negócio.

### Exemplo sintético de contexto

> 24/12: solicitou informações sobre o serviço de divulgação. Foi informado sobre o processo e ficou de enviar os detalhes. Nenhum orçamento acordado.

Preferência, se explicitada: “Prefere receber as novidades pelo canal em que iniciou o contato.”

Não grave o exemplo em registros reais. Não registre orientação sexual, religião, saúde ou outros atributos sensíveis por inferência ou como condição de atendimento.

## Registros existentes e continuidade

Quando não houver ficha associada a uma mensagem recebida, busque primeiro as identidades pelo canal. Se a criação for autorizada e não houver registro correspondente, crie somente os dados comprovados, vincule a conversa e confira o relacionamento. Uma pessoa pode ter vários negócios para objetivos distintos; não una negociações diferentes só porque são da mesma pessoa. Se não houver troca substantiva, mantenha a ficha e o histórico sem preencher um resumo artificial.

Ao registrar contexto em lote, guarde a fonte e data de cada fato quando relevantes, preserve observações humanas e não substitua texto existente sem verificar o que continua válido.
