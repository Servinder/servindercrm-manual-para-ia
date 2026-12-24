# Compatibilidade entre agentes

A fonte única é `.agents/skills/<nome>/SKILL.md` de **cada** repositório. Não há links entre manuais. Os arquivos usam nome e descrição no frontmatter e instruções Markdown, seguindo o padrão [Agent Skills](https://agentskills.io/).

- Para Claude e cada provedor, a pasta `skills/` é real e cada pasta individual de skill é um link simbólico relativo à pasta correspondente em `.agents/skills/`. Ao entrar no diretório do provedor, cada skill aparece como atalho.
- Exemplo: `.gemini/skills/<nome> → ../../.agents/skills/<nome>`. Os diretórios dos provedores permanecem livres para suas configurações e workflows próprios.
- Cada entrada `skills/<nome> → ../.agents/skills/<nome>` na raiz: compatibilidade com o layout de skills de uma formação [MUXI](https://muxi.org/docs/concepts/skills) e de workspace OpenClaw. Isto não cria uma formação MUXI nem concede acesso aos agentes nela.
- Codex, OpenClaw e outros agentes que aceitam `.agents/skills/` diretamente não precisam de diretório adicional. A relação de clientes que suportam o caminho comum está no [registro do projeto Vercel skills](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
- Se o aplicativo não segue links de diretório ou exige importação, carregue a fonte canônica conforme o mecanismo oficial. O clone não ativa ferramentas externas e não muda configurações globais. Em clientes com sandbox, mantenha a leitura dentro do repositório.
- No Hermes, a descoberta de skills do projeto requer confiança explícita no checkout; não altere essa configuração automaticamente. Consulte [a documentação](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md#project-local-skills).
- Links Git são preservados em sistemas com suporte a symlinks; em Windows com symlinks desabilitados, podem aparecer como arquivos de texto. Valide no ambiente de execução. Permissões e ativação continuam dependentes do cliente; não há teste de execução em todos os provedores.

## Aliases por provedor

| Provedor | Caminho |
|---|---|
| Claude Code | `.claude/skills/` |
| GitHub Copilot | `.github/skills/` |
| TRAE | `.trae/skills/` |
| Windsurf | `.windsurf/skills/` |
| Devin | `.devin/skills/` |
| JetBrains Junie | `.junie/skills/` |
| Hermes | `.hermes/skills/` |
| Cursor | `.cursor/skills/` |
| Gemini CLI | `.gemini/skills/` |
| Cline | `.cline/skills/` |
| OpenCode | `.opencode/skills/` |
| Kiro CLI | `.kiro/skills/` |
| Mux | `.mux/skills/` |
| IBM Bob | `.bob/skills/` |
| CodeArts Agent | `.codeartsdoer/skills/` |
| CodeBuddy | `.codebuddy/skills/` |
| Codemaker | `.codemaker/skills/` |
| Continue | `.continue/skills/` |
| ForgeCode | `.forge/skills/` |
| inference.sh | `.inferencesh/skills/` |
| Jazz | `.jazz/skills/` |
| Kode | `.kode/skills/` |
| Lingma | `.lingma/skills/` |
| Moxby | `.moxby/skills/` |
| Terramind | `.terramind/skills/` |
| Tinycloud | `.tinycloud/skills/` |
| Neovate | `.neovate/skills/` |
| AdaL | `.adal/skills/` |

Fontes específicas: [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills), [Devin/Windsurf/Kiro](https://docs.devin.ai/cli/extensibility/skills/overview), [JetBrains Junie](https://junie.jetbrains.com/docs/agent-skills.html), [Cursor](https://cursor.com/blog/typescript-sdk), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/), [Cline](https://docs.cline.bot/customization/skills), [OpenCode](https://opencode.ai/docs/skills/), [OpenClaw](https://docs.openclaw.ai/skills), [Mux](https://github.com/jchristn/Mux/blob/main/docs/CONFIG.md) e [registro Vercel](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) para os caminhos adicionais. TRAE possui a convenção `.trae/skills/` registrada no Vercel skills. A compatibilidade refere-se ao layout de arquivos, não à descoberta efetivamente testada em cada aplicativo.

Para publicar uma skill fora do clone, inclua as referências de documentação necessárias no pacote ou adapte seus caminhos; as skills deste manual pressupõem acesso à raiz do próprio repositório. Não envie dados operacionais, configurações locais ou segredos.

**Muse Code (Meta):** lê diretamente `.agents/skills/` na raiz do repositório, conforme [documentação de skills](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/). Não necessita alias adicional. Para agentes web, use a abertura do repositório/arquivo via conector autorizado em vez de pressupor descoberta local.

As duas fontes locais cobrem a Operação e Prospecção da organização; veja [as quatro skills próprias e a skill complementar de Clientes](ecossistema-skills.md). Não replique fontes de perfis restritos para outros repositórios.
