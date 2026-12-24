#!/usr/bin/env python3
"""Empacota skills canônicas em versões imutáveis, sem cópia na raiz."""
from pathlib import Path
import hashlib
import io
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
VERSIONS = ROOT / "skills" / "versoes"
VERSIONS.mkdir(parents=True, exist_ok=True)
rows = []
for folder in sorted(SOURCE.iterdir()):
    if not folder.is_dir() or folder.is_symlink():
        continue
    entry = folder / "SKILL.md"
    body = entry.read_text(encoding="utf-8")
    match = re.search(r'(?m)^  version: "(v[0-9]{4,})"$', body.split("---", 2)[1])
    if not match:
        raise ValueError(f"Versão ausente: {entry}")
    version = match.group(1)
    name = re.search(r"(?m)^name: ([a-z0-9-]+)$", body).group(1)
    if name != folder.name:
        raise ValueError(f"Nome não corresponde à pasta: {folder}")
    files = {"SKILL.md": entry.read_bytes()}
    for kind in ("references", "assets"):
        directory = folder / kind
        if not directory.exists():
            continue
        for file in sorted(directory.rglob("*")):
            if not file.is_file():
                continue
            target = file.resolve()
            if not target.is_relative_to(ROOT):
                raise ValueError(f"Referência externa não autorizada: {file}")
            path = file.relative_to(folder).as_posix()
            if not re.fullmatch(r"[A-Za-z0-9_.\-/]+",path):
                raise ValueError(f"Caminho de pacote inválido: {path}")
            files[path] = target.read_bytes()
    if len(files) > 64 or sum(map(len, files.values())) > 5*1024*1024 or any(len(v)>1024*1024 for v in files.values()):
        raise ValueError(f"Pacote excede os limites conservadores: {name}")
    if len(body.split("---",2)[2].splitlines())>200:
        raise ValueError(f"SKILL.md excede 200 linhas: {name}")
    # ZIP determinístico, conteúdo real mesmo quando a referência de origem é symlink.
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path, payload in sorted(files.items(), key=lambda item: (item[0]!="SKILL.md", item[0])):
            info = zipfile.ZipInfo(path, (1980,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644<<16
            z.writestr(info,payload,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    data = output.getvalue()
    dest = VERSIONS / f"{name}-{version}.zip"
    if dest.exists():
        if dest.read_bytes()!=data:
            raise ValueError(f"Revisão imutável já existe; incremente a versão de {name}")
    else:
        with dest.open("xb") as f:
            f.write(data)
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None and z.namelist()[0]=="SKILL.md"
        assert z.read("SKILL.md")==entry.read_bytes()
        for path, payload in files.items():
            assert z.read(path)==payload
    rows.append((name,version,dest.name,hashlib.sha256(data).hexdigest()))
index=["# Skills e versões", "", "Os atalhos de diretórios apontam para a fonte canônica em `.agents/skills/`. Para downloads, use os arquivos ZIP reais abaixo. Nenhum ZIP duplicado na raiz.", "", "| Skill | Versão atual | ZIP | SHA-256 |", "|---|---|---|---|"]
for name,version,file,sha in rows:
    index.append(f"| {name} | {version} | [Baixar ZIP]({file}) | `{sha}` |")
index.extend(["","As versões anteriores permanecem nesta pasta. A versão local no cabeçalho e no nome do ZIP não equivale ao identificador de versão criado pelo CRM. A existência do ZIP não comprova importação ou ativação no CRM.",""])
index.extend(["", "## Ecossistema e histórico", "", "Consulte [a seleção contextual e os ZIPs das skills relacionadas](../../docs/ecossistema-skills.md). Este índice anuncia apenas as identidades canônicas deste repositório; ZIPs de revisões anteriores ou identidades consolidadas são históricos e não devem ser recomendados para nova instalação.", ""])
(VERSIONS/"README.md").write_text("\n".join(index),encoding="utf-8")
print(f"{ROOT.name}: {len(rows)} ZIPs verificados.")
