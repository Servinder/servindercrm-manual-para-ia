# Mapa operacional

Use o [catálogo JSON](catalogo-telas.json) como referência estruturada de navegação. Os caminhos de exemplo derivam do catálogo upstream DeskcommCRM v1.133.0, já catalogado localmente, mas a organização concreta pode ter outra versão, módulos e permissões. Não interprete uma rota documentada como autorização de acesso ou funcionalidade habilitada.

## Fontes de consulta

- [Guias oficiais DeskcommCRM](https://www.deskcomm.com.br/guias)
- [Índice de documentação upstream v1.133.0](https://github.com/melgarafael/DeskcommCRM/blob/v1.133.0/docs/index.md)
- [Catálogo de navegação upstream v1.133.0](https://github.com/melgarafael/DeskcommCRM/blob/v1.133.0/lib/navigation/catalogo.ts)

Para responder 'onde fica?', dê grupo → tela → ação; explique o efeito, pré-requisito e como conferir. Para comportamento que possa variar, confira a versão e a interface efetiva; em caso de divergência, descreva o que observou em vez de impor o caminho histórico. O produto pode ter alterações da Servinder e módulos diferentes da distribuição upstream.

As áreas centrais são Atendimento (Inbox/Radar/Agenda), CRM (Funis/Contatos/Tarefas/Produtos), Agente de IA (Agentes/Roteadores/Follow-ups/Fluxos/Conhecimento/Memória/Execuções), Canais (Conexões/Webhooks), Análise e Organização. Um operador da empresa não precisa acessar a Administração da infraestrutura para operar seus registros.

## Conector e interface

Descubra as operações do conector ativo pelo catálogo disponibilizado ao agente e verifique parâmetros, escopos e permissões. O catálogo de telas JSON não é um catálogo de ferramentas MCP e não permite chamar rotas arbitrariamente. Se o conector não disponibilizar a operação, procure a ação na interface, valide a identidade da organização antes de gravar e informe quando a função não estiver acessível.
