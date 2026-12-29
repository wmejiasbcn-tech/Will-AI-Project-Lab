#!/usr/bin/env python3
"""Piloto de 14 días en skills/ (24-12-2026 → 07-01-2027). Coste 0 €.

Recorre skills/*/SKILL.md (y su README.md si existe) y genera de forma
determinista, sin dependencias externas (solo biblioteca estándar):

  - skills/INDEX.json : catálogo estructurado con metadatos del piloto y de cada skill.
  - skills/llms.txt   : índice en texto plano para lectura directa por nodos/LLMs.

Determinista: no escribe la hora de ejecución ni datos del entorno; el mismo
contenido de skills/ produce siempre los mismos archivos. La salida solo depende
del contenido, así que ejecutarla dos veces seguidas no cambia nada.

Los índices viajan en la misma propuesta que cambia skills/. La comprobación
de solo lectura (.github/workflows/skills-pilot-index.yml) ejecuta --check
sobre el árbol de cada PR hacia main y la rechaza si INDEX.json o llms.txt
no coinciden. Esa comprobación es obligatoria y bloquea la fusión. El check
requerido comprobar-indice forma parte del ruleset «WAIPL — Protección de
main» por decisión de William del 29-12-2026 06:15 CET; SENTINEL lo
configura con esa autorización.

AVISO: Toda propuesta a main pasa obligatoriamente el control del índice de skills. Quien cambie skills/ debe regenerar INDEX.json y llms.txt en la misma propuesta con python3 skills/scripts/build_skills_index.py. La propuesta debe estar al día con main. Solo con el sí de William se puede retirar el workflow del índice, y antes de retirarlo hay que quitar el check obligatorio del ruleset; si no, todas las PR quedarán bloqueadas.

Uso:
  python3 skills/scripts/build_skills_index.py           # genera/actualiza
  python3 skills/scripts/build_skills_index.py --check   # falla si están desactualizados o si faltan los avisos
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1]
ROOT = SKILLS.parent
REPO = "wmejiasbcn-tech/Will-AI-Project-Lab"
BRANCH = "main"
BLOB = f"https://github.com/{REPO}/blob/{BRANCH}/skills"

AVISO = (
    "AVISO: Toda propuesta a main pasa obligatoriamente el control del índice de skills. "
    "Quien cambie skills/ debe regenerar INDEX.json y llms.txt en la misma propuesta con "
    "python3 skills/scripts/build_skills_index.py. La propuesta debe estar al día con main. "
    "Solo con el sí de William se puede retirar el workflow del índice, y antes de retirarlo "
    "hay que quitar el check obligatorio del ruleset; si no, todas las PR quedarán bloqueadas."
)
BLOQUE_MARKDOWN = f"> [!CAUTION]\n> {AVISO}"
CABECERA_LINEAS = 50

# Sitios donde el aviso tiene que seguir visible. Si uno desaparece o se esconde, --check falla.
AVISOS_MARKDOWN = (
    ROOT / "README.md",
    ROOT / "AGENTS.md",
    ROOT / "00_INDEX.md",
    ROOT / "00_SISTEMA" / "GOBERNANZA" / "README.md",
    ROOT / ".github" / "pull_request_template.md",
    ROOT / "graph" / "AGENTS.md",
    SKILLS / "README.md",
    SKILLS / "PILOTO_14_DIAS_2026-12-24.md",
)
AVISOS_HTML = (SKILLS / "ask" / "index.html",)
AVISOS_CABECERA = (
    ROOT / ".github" / "workflows" / "skills-pilot-index.yml",
    ROOT / ".github" / "workflows" / "validar-skills.yml",
    SKILLS / "scripts" / "build_skills_index.py",
    SKILLS / "INDEX.json",
    SKILLS / "llms.txt",
)

PILOT = {
    "nombre": "Piloto de 14 días en skills/",
    "decision_soberana": "William Mejías Navarro, 24-12-2026",
    "inicio": "2026-12-24",
    "fin": "2027-01-07",
    "alcance": "Exclusivamente Will-AI-Project-Lab/skills/",
    "coste": "0 €",
    "aviso": AVISO,
    "capas": [
        "Capa 1 — Índices de la carpeta: INDEX.json y llms.txt regenerados en la misma propuesta; el check requerido comprobar-indice forma parte del ruleset por decisión de William del 29-12-2026 06:15 CET, lo configura SENTINEL con esa autorización y bloquea la fusión si faltan o no coinciden",
        "Capa 2 — «Pregúntale a tu carpeta»: página estática en modo oscuro #121212 (skills/ask/index.html)",
    ],
    "ficha": "skills/PILOTO_14_DIAS_2026-12-24.md",
    "leyes_aplicables": [
        "CÓDEX FIEL — CFIPM v1.4.0",
        "Revisor Arquitectónico y de Procesos v1.5.0",
        "Agotamiento de vías v3.0.0",
    ],
}

VERSION_RE = re.compile(r"\bv?(\d+\.\d+\.\d+)\b")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key.strip()] = value
    return fields, text[end + 5 :]


def first_heading(body: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def readme_table(readme: str) -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in readme.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] and not set(cells[0]) <= set("-: "):
            rows.setdefault(cells[0].strip("* ").lower(), cells[1])
    return rows


def readme_section(readme: str, heading: str) -> str:
    lines = readme.splitlines()
    out: list[str] = []
    inside = False
    for line in lines:
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().lower() == heading.lower()
            continue
        if inside and line.strip():
            out.append(line.strip())
    return " ".join(out)


def readme_intro(readme: str) -> str:
    para: list[str] = []
    for line in readme.splitlines():
        s = line.strip()
        if s.startswith("#"):
            if para:
                break
            continue
        if not s:
            if para:
                break
            continue
        if s.startswith("|") or s.startswith("-"):
            if para:
                break
            continue
        para.append(s)
    return " ".join(para)


def clean(text: str) -> str:
    text = re.sub(r"\*\*|\*|\"", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def general_index_rows() -> dict[str, dict[str, str]]:
    """Lee la tabla del índice general skills/README.md (estado y descripción breve)."""
    path = SKILLS / "README.md"
    rows: dict[str, dict[str, str]] = {}
    if not path.is_file():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.search(r"\]\((?:\./)?([a-z0-9-]+)/SKILL\.md\)", cells[0])
        slug = m.group(1) if m else (cells[0] if re.fullmatch(r"[a-z0-9-]+", cells[0]) else "")
        if slug:
            rows[slug] = {"estado": clean(cells[1]), "descripcion_breve": clean(cells[2])}
    return rows


def find_version(fields: dict[str, str], title: str, table: dict[str, str]) -> tuple[str, str]:
    if fields.get("version"):
        return fields["version"].lstrip("vV"), "SKILL.md (frontmatter version)"
    for key, value in table.items():
        if key.startswith("versión") or key.startswith("version"):
            m = VERSION_RE.search(value)
            if m:
                return m.group(1), "README.md (tabla)"
    m = VERSION_RE.search(title)
    if m:
        return m.group(1), "SKILL.md (título)"
    return "", "no declarada"


def collect() -> list[dict]:
    index_rows = general_index_rows()
    skills: list[dict] = []
    for skill_md in sorted(SKILLS.glob("*/SKILL.md"), key=lambda p: p.parent.name):
        folder = skill_md.parent.name
        fields, body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        title = first_heading(body)
        readme_path = skill_md.parent / "README.md"
        readme = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""
        table = readme_table(readme) if readme else {}
        version, version_source = find_version(fields, title, table)
        row = index_rows.get(folder, {})
        purpose = clean(fields.get("description", ""))
        scope = clean(readme_section(readme, "Uso")) if readme else ""
        if not scope:
            for key in ("alcance", "qué es"):
                if key in table:
                    scope = clean(table[key])
                    break
        status = row.get("estado", "")
        if not status and "estado" in table:
            status = clean(table["estado"])
        if not status and "canon" in table and "ley can" in table["canon"].lower():
            status = "Ley canónica de obligado cumplimiento"
        if not status:
            status = fields.get("lifecycle", "")
        skills.append(
            {
                "slug": folder,
                "name": fields.get("name", folder),
                "title": clean(title) or folder,
                "version": version,
                "version_source": version_source,
                "purpose": purpose,
                "scope": scope,
                "status": status,
                "type": fields.get("type", ""),
                "lifecycle": fields.get("lifecycle", ""),
                "skill_md": f"skills/{folder}/SKILL.md",
                "readme_md": f"skills/{folder}/README.md" if readme else None,
                "url_skill_md": f"{BLOB}/{folder}/SKILL.md",
                "url_readme_md": f"{BLOB}/{folder}/README.md" if readme else None,
            }
        )
    return skills


def render_json(skills: list[dict]) -> str:
    data = {
        "schema": "waipl-skills-index/1",
        "repositorio": REPO,
        "carpeta": "skills/",
        "piloto": PILOT,
        "total_skills": len(skills),
        "skills": skills,
        "generado_por": "skills/scripts/build_skills_index.py",
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def render_llms(skills: list[dict]) -> str:
    out = [
        "# Skills WAIPL — Will-AI-Project-Lab/skills/",
        "",
        "> Índice en texto plano para lectura directa por nodos y modelos de lenguaje.",
        f"> {PILOT['nombre']} ({PILOT['inicio']} → {PILOT['fin']}), coste {PILOT['coste']}, alcance: {PILOT['alcance']}.",
        "> Generado automáticamente por skills/scripts/build_skills_index.py. No editar a mano.",
        "> Catálogo estructurado: skills/INDEX.json · Índice general: skills/README.md",
        "> " + AVISO,
        "",
        "Leyes canónicas aplicables: " + "; ".join(PILOT["leyes_aplicables"]) + ".",
        "",
        f"Total de skills: {len(skills)}",
        "",
        "## Skills",
        "",
    ]
    for s in skills:
        version = f"v{s['version']}" if s["version"] else "sin versión declarada"
        out.append(f"- [{s['slug']}]({s['url_skill_md']}): {s['title']} · {version}"
                   + (f" · {s['status']}" if s["status"] else ""))
        if s["purpose"]:
            out.append(f"  - Propósito: {s['purpose']}")
        if s["scope"]:
            out.append(f"  - Cuándo se usa / alcance: {s['scope']}")
        if s["url_readme_md"]:
            out.append(f"  - README: {s['url_readme_md']}")
    out.append("")
    return "\n".join(out)


def sin_comentarios_html(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def cabecera(text: str) -> str:
    return "\n".join(text.splitlines()[:CABECERA_LINEAS])


def markdown_visible(text: str) -> bool:
    return BLOQUE_MARKDOWN in cabecera(sin_comentarios_html(text))


def html_visible(text: str) -> bool:
    visible = sin_comentarios_html(text)
    match = re.search(
        r'<div\s+class="peligro"(?![^>]*\bhidden\b)[^>]*>\s*'
        + re.escape(AVISO)
        + r"\s*</div>",
        visible,
    )
    return match is not None and match.group(0) in cabecera(visible)


def cabecera_visible(text: str) -> bool:
    return AVISO in cabecera(sin_comentarios_html(text))


def avisos_ausentes() -> list[str]:
    faltan: list[str] = []
    comprobaciones = (
        (AVISOS_MARKDOWN, markdown_visible),
        (AVISOS_HTML, html_visible),
        (AVISOS_CABECERA, cabecera_visible),
    )
    for paths, visible in comprobaciones:
        for path in paths:
            rel = str(path.relative_to(ROOT))
            if not path.is_file():
                faltan.append(rel + " (no existe)")
                continue
            if not visible(path.read_text(encoding="utf-8")):
                faltan.append(rel)
    return faltan


def main() -> int:
    check = "--check" in sys.argv[1:]
    skills = collect()
    outputs = {
        SKILLS / "INDEX.json": render_json(skills),
        SKILLS / "llms.txt": render_llms(skills),
    }
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        print(f"::error::{AVISO}")
        print(
            "INDEX.json o llms.txt no coinciden exactamente con lo que produce "
            "el generador sobre este árbol: " + ", ".join(stale) + ".",
            file=sys.stderr,
        )
        print(
            "Regenera los índices en esta misma propuesta con:",
            file=sys.stderr,
        )
        print("  python3 skills/scripts/build_skills_index.py", file=sys.stderr)
        return 1
    if check:
        faltan = avisos_ausentes()
        if faltan:
            print(f"::error::{AVISO}")
            print(
                "Falta el AVISO obligatorio del índice de skills en: "
                + ", ".join(faltan)
                + ".",
                file=sys.stderr,
            )
            print(
                "Sin ese aviso visible, comprobar-indice rechaza la propuesta.",
                file=sys.stderr,
            )
            return 1
    print(f"skills/: {len(skills)} skills indexadas."
          + (f" Actualizados: {', '.join(stale)}." if stale and not check else " Sin cambios."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
