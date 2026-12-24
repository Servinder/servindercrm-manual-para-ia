# Versionamento de skills

A fonte da verdade é `.agents/skills/<nome>/`. Cada arquivo SKILL.md tem `metadata.version` (por exemplo, `v0001`), e o `name` interno permanece estável. Os aliases de provedores e da raiz são links simbólicos de pasta por skill; referências a documentos no checkout são links locais, sem duplicação de fontes.

Os ZIPs históricos em `skills/versoes/` são arquivos reais, nomeados `<nome>-v0001.zip`. A pasta `skills/versoes/` contém um [índice de downloads](../skills/versoes/README.md) com versão e hash SHA-256, em vez de duplicar ZIPs ou depender de um link simbólico para download via GitHub.

## Publicar uma nova revisão

1. Edite a fonte canônica e as referências pertinentes. Se uma referência mudou, incremente a versão de cada skill cujo pacote mudou.
2. Confirme as permissões e a ausência de segredos ou dados reais de clientes. Incremente `metadata.version` preservando o nome estável.
3. Na raiz do repositório, execute `python3 scripts/empacotar-skills.py`. O script cria ZIPs determinísticos e verifica conteúdo, formato, limites e hash; jamais sobrescreve uma revisão existente com bytes diferentes.
4. Confira a mudança e os links, faça commit/push conforme autorização e verifique o remoto. O índice de downloads aponta à revisão corrente.

O pacote tem SKILL.md na raiz e arquivos complementares reais em references/ e/ou assets/, compatíveis com o layout de importação examinado do DeskcommCRM. O versionamento local não altera a versão no CRM, e a validação estrutural não substitui o parser ou teste de importação da versão instalada. Não instalar, publicar ou ativar em uma organização sem autorização.

Confira também os links de ZIP direto no [inventário do ecossistema](ecossistema-skills.md) e nos manuais consumidores; preserve revisões anteriores como histórico.
