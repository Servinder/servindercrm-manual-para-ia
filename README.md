# Servinder CRM — Manual para IA

Manual operacional para agentes de IA que utilizam o Servinder CRM (baseado no DeskcommCRM) em nome de uma empresa usuária do sistema.

O objetivo é organizar o atendimento, o relacionamento com contatos, os negócios, as tarefas e a operação dos agentes com segurança e rastreabilidade. Não é um manual de instalação, administração da infraestrutura, desenvolvimento do produto ou revenda.

## Comece aqui

- [AGENTS.md](AGENTS.md): regras comuns de operação para qualquer agente.
- [CLAUDE.md](CLAUDE.md): entrada compatível com Claude, a partir das mesmas regras.
- [Skills](.agents/skills/): duas skills próprias, cada uma com fonte canônica.
- [Documentação](docs/index.md): fluxos, dados, roteamento, testes e mapa operacional.
- [Catálogo de telas](docs/catalogo-telas.json): referência estruturada de navegação, não uma lista de permissões garantidas.

O conteúdo é genérico. As regras, credenciais, dados e preferências de cada organização devem permanecer no ambiente autorizado dessa organização, fora deste repositório.

A documentação distingue comportamento observado, procedimento recomendado e capacidade que exige verificação na versão instalada. A tela e as permissões efetivamente disponíveis têm prioridade sobre exemplos históricos.

## Compatibilidade com agentes

Consulte [as pastas e links simbólicos](docs/compatibilidade.md). As skills são locais a este repositório e não dependem dos manuais de administração da rede ou de parceiros.

## Downloads das skills

Acesse [as versões em ZIP](skills/versoes/README.md) para baixar os pacotes reais. A edição continua na fonte canônica `.agents/skills/`.

## Skills próprias

- [ServinderCRM ✦︎ Operação](.agents/skills/servindercrm-operacao/SKILL.md) · [ZIP v0006](skills/versoes/servindercrm-operacao-v0006.zip): base de operação cotidiana.
- [ServinderCRM ✦︎ Prospecção](.agents/skills/servindercrm-prospeccao/SKILL.md) · [ZIP v0001](skills/versoes/servindercrm-prospeccao-v0001.zip): Apify direto e prospecção nativa, com uma única referência especializada.

[Skills oficiais recomendadas](docs/skills-oficiais.md).

## Ecossistema de skills

As quatro skills próprias do CRM ficam nos manuais por escopo (Operação e Prospecção no genérico; Parceiros e Admin Rede nos específicos); a skill geral de Clientes é complementar. Consulte [recomendação contextual e links diretos dos ZIPs](docs/ecossistema-skills.md) para selecionar somente o perfil pertinente, respeitando seu acesso.

## Créditos

O ServinderCRM é baseado no projeto de código aberto [DeskcommCRM](https://github.com/melgarafael/DeskcommCRM), de Rafael Melgaço e seus colaboradores. Este manual é uma documentação própria da Servinder, dedicada aos seus procedimentos, papéis e fluxos de operação.
