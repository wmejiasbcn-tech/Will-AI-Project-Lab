# Skills propias WAIPL

Carpeta pública de skills del ecosistema Will-AI Project Lab (WAIPL).

## Convención

- Una subcarpeta por skill.
- Cada skill contiene un `SKILL.md` con frontmatter (`name`, `description`) y el cuerpo en español.
- Sin secretos, tokens ni datos sensibles (este repositorio es público).
- El `name` coincide con el nombre de la carpeta: minúsculas y guiones.
- El índice de abajo enlaza cada ficha que exista. `type`, `lifecycle` y `version` son opcionales: unas fichas los traen y otras no.
- La comprobación de convención está en `.github/workflows/validar-skills.yml`. Corre al cambiar esta carpeta. No publica el sitio.
- El control obligatorio del índice es `comprobar-indice`, en `.github/workflows/skills-pilot-index.yml`. El check requerido forma parte del ruleset «WAIPL — Protección de main» por decisión de William del 29-12-2026 06:15 CET; SENTINEL lo configura con esa autorización.

## Índice

### Tres leyes canónicas transversales — 24-12-2026

Por SÍ soberano de William Mejías Navarro, las tres normas siguientes son leyes canónicas de obligado cumplimiento, diferenciadas y coordinadas. No son plugins ni capacidades opcionales.

- **Revisor Arquitectónico y de Procesos v1.5.0:** §7.4 bis, §13.1 bis, §13.1 ter y Anexo A vinculante. Ficha: [SKILL.md](revisor-arquitectonico-procesos/SKILL.md).
- **CÓDEX FIEL — CFIPM v1.4.0:** libertad creativa plena en la forma y fidelidad estricta en el contenido factual. Ficha: [SKILL.md](codex-fiel/SKILL.md) · [página documental de Notion](https://app.notion.com/p/42ca24396a9081239c2ad22b54c430a0).
- **Agotamiento de vías v3.0.0:** tercera ley canónica; desarrolla §8.2 del Revisor y se aplica junto a él sin subordinación ni fusión de identidades. Ficha: [SKILL.md](agotamiento-vias-revision/SKILL.md).

La regla general de precedencia entre copias de GitHub, Notion y Google Drive queda reservada a una decisión soberana separada. Las versiones anteriores se preservan como histórico y no se reescriben.

> [!CAUTION]
> AVISO: Toda propuesta a main pasa obligatoriamente el control del índice de skills. Quien cambie skills/ debe regenerar INDEX.json y llms.txt en la misma propuesta con python3 skills/scripts/build_skills_index.py. La propuesta debe estar al día con main. Solo con el sí de William se puede retirar el workflow del índice, y antes de retirarlo hay que quitar el check obligatorio del ruleset; si no, todas las PR quedarán bloqueadas.

## Piloto de 14 días (24-12-2026 → 07-01-2027)

Piloto a coste 0 € acotado a esta carpeta, por decisión soberana de William Mejías Navarro (24-12-2026). Ficha: [PILOTO_14_DIAS_2026-12-24.md](PILOTO_14_DIAS_2026-12-24.md). Índices para nodos, regenerados en la misma propuesta que cambia esta carpeta: [INDEX.json](INDEX.json) y [llms.txt](llms.txt). Consulta en modo oscuro: [Pregúntale a tu carpeta](ask/index.html).

| Skill | Estado | Descripción breve |
|---|---|---|
| [fondo-oscuro-canonico](fondo-oscuro-canonico/SKILL.md) | Activa | Orden permanente: documentos para William con fondo `#121212` hasta el borde; método Chromium/WeasyPrint. |
| [alertas-automaticas](alertas-automaticas/SKILL.md) | Activa | Arma avisos a hora fija, con 30 y 10 minutos antes, y el texto para el calendario y para Sentinel. |
| [monitoreo-web](monitoreo-web/SKILL.md) | Activa | Mira páginas públicas: respuesta, tiempo, cambios y días de candado; aplica umbrales configurables. |
| [escritura-creativa](escritura-creativa/SKILL.md) | Canonizada | Didáctica y educativa de técnicas de escritura creativa para Aether: estructura, voz, inmersión, transmedia y restricción. Canonizada por orden soberana 17-11-2026. |
| [creative-technologist-transmedia](creative-technologist-transmedia/SKILL.md) | Ejemplar del nodo, sin canonizar | Dirección creativa y transmedia. Skill armonizada en castellano; original inglés preservado en `references/`. |
| [revisor-arquitectonico-procesos](revisor-arquitectonico-procesos/SKILL.md) · [README](revisor-arquitectonico-procesos/README.md) | **Ley canónica · v1.5.0** | Control transversal con tres comprobaciones en VERDE, PRE-FLIGHT/POST-FLIGHT, §7.4 bis, §13.1 bis, §13.1 ter y Anexo A vinculante. |
| [codex-fiel](codex-fiel/SKILL.md) · [README](codex-fiel/README.md) | **Ley canónica · v1.4.0** | Fidelidad e integridad en producción multimodal. Integra por referencia el Revisor v1.5.0, ley independiente. |
| [agotamiento-vias-revision](agotamiento-vias-revision/SKILL.md) · [README](agotamiento-vias-revision/README.md) | **Ley canónica · v3.0.0** | Tercera ley WAIPL; desarrolla §8.2 del Revisor v1.5.0 y se aplica junto a él sin subordinación. No es plugin. |
| [co-director-waipl](co-director-waipl/SKILL.md) | Canónica | Dirección de vídeo narrativo por fases. Adaptación de Co-Director (Song et al., Google, arXiv:2604.24842, CC BY 4.0). Declarada el 19-11-2026, 17:39 h, Barcelona. No es un nodo. |
| [optimizacion-prompts](optimizacion-prompts/SKILL.md) · [README](optimizacion-prompts/README.md) | Activa | Optimiza prompts para reducir consumo de créditos y mejorar precisión en Lovable y otros agentes. |
| [herramientas-diseno](herramientas-diseno/SKILL.md) · [README](herramientas-diseno/README.md) | Activa | Herramientas y flujos de diseño para UI, consistencia visual, dark mode y jerarquía. |
| [sincronizacion-voz](sincronizacion-voz/SKILL.md) · [README](sincronizacion-voz/README.md) | Activa | Técnicas de sincronización de voz, continuidad acústica y control de duración. |
| [voice-creator-waipl](voice-creator-waipl/SKILL.md) | Ejemplar del nodo, sin canonizar | Voice Creator Pro y Corte por IA. Copiado del sistema del nodo el 2026-12-04. No estaba en este índice. Coste cero. |
| [auditoria-codigo](auditoria-codigo/SKILL.md) · [README](auditoria-codigo/README.md) | Activa | Flujos de auditoría de código con separación HECHO/PROPUESTO/PENDIENTE y trazabilidad de estados. |
| [interpolacion-voz](interpolacion-voz/SKILL.md) · [README](interpolacion-voz/README.md) | Activa | Técnicas de interpolación de voz para suavizar uniones humano-sintético. |
| [herramientas-sincronizacion-voz](herramientas-sincronizacion-voz/SKILL.md) · [README](herramientas-sincronizacion-voz/README.md) | Activa | Checklist operativo de sincronización de voz y controles audiovisuales. |
| [superposicion-logos](superposicion-logos/SKILL.md) · [README](superposicion-logos/README.md) | Activa | Técnica para tapar una marca con un logo dado, al tamaño justo, sin retocar el resto ni el logo. |
| [herramientas-edicion-video-gratuito](herramientas-edicion-video-gratuito/SKILL.md) · [README](herramientas-edicion-video-gratuito/README.md) | Activa | Herramientas gratuitas de edición de vídeo. La de ejecución es FFmpeg, libre y sin marca de agua. |
| [community-manager-waipl](community-manager-waipl/SKILL.md) · [README](community-manager-waipl/README.md) | Activa | Community manager jefe de Rosco en Instagram, Discord y X de Will-AI Project Lab; asistente de Hark en LinkedIn y de Hark y Sentinel en Substack. |
| [design-md-waipl](design-md-waipl/SKILL.md) · [README](design-md-waipl/README.md) | Activa | Norma permanente DESIGN.md WAIPL aprobada por William el 25-12-2026, usable por cualquier nodo o persona: invariantes visuales desde el ADN y puerta a11y antes de generar o publicar. |
| diagram-design | Pendiente | (contenido aún no depositado aquí) |
| lineas-pr | Pendiente | (contenido aún no depositado aquí) |

## Origen

Orden soberana de William Mejías Navarro, 09-11-2026 (mensaje t993u): crear esta carpeta en el repositorio público principal y depositar la skill de fondo oscuro canónico, dejando sitio para más skills propias.