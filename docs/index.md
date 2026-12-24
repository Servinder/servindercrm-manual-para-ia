# Índice operacional

| Tema | Consulte |
|---|---|
| Organização, conexão, canais, Inbox e sincronização | [Atendimento](atendimento.md) |
| Identidade, histórico, memória e campos personalizados | [Contatos e memória](contatos-e-memoria.md) |
| Etapas, critérios, porcentagens, avisos, resultados | [Funil de negócios](funil.md) |
| Tarefas, casos, retornos e agenda | [Próximas ações](tarefas-e-agenda.md) |
| Agentes, permissões, roteadores, fluxos e conhecimento | [Agentes e roteadores](agentes-e-roteadores.md) |
| Testes, diagnóstico e aceite | [Validação](validacao.md) |
| Prospecção, Apify e módulo nativo | [Guia de prospecção](prospeccao.md) |
| Navegação e fontes | [Mapa operacional](mapa.md), [catálogo JSON](catalogo-telas.json) |

## Como manter o manual

- Documentar práticas operacionais gerais, não configurações concretas de clientes.
- Identificar exemplos como exemplos; não transformá-los em valores obrigatórios.
- Manter as skills em `.agents/skills/`, sem copiar o conteúdo para outro diretório.
- Conferir interface, documentação da versão, capacidades e permissões reais antes de atualizar uma alegação.
- Registrar em linguagem clara o comportamento verificado, os limites e a forma de validar.
- Markdown é a fonte de instruções; JSON serve a referências estruturadas. Um eventual banco SQLite versionado só pode conter informações públicas ou sintéticas e deve ter origem reproduzível e revisável.

- Evitar dependências de leitura entre repositórios: cada manual é autônomo e seus exemplos não concedem acesso.
- Consultar [compatibilidade de agentes](compatibilidade.md) para os caminhos de skills e limitações de descoberta.

- [Versionamento de skills](versionamento-skills.md)

- [Skills oficiais e downloads](skills-oficiais.md)

- [Ecossistema de skills e recomendação contextual](ecossistema-skills.md)
