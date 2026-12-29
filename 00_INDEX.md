# 📂 ÍNDICE TÉCNICO: Arquitectura Integral v4.3

> ## ⚠️ DIRECTRIZ TRANSVERSAL DE GOBERNANZA — PRESERVACIÓN DEL CANON
>
> **Los principios fundacionales, valores y formulaciones canónicas de WAIPL se preservan literalmente. Ningún nodo puede modificarlos unilateralmente. Cualquier cambio requiere deliberación, consenso explícito de las partes competentes y autorización del Soberano Human.**
>
> **Formulación fundacional:** «Sin vosotras no hay nosotros.»
>
> La explicación de un principio no autoriza a sustituir su formulación canónica. Consulta la [Directriz de preservación de principios fundacionales y control consensuado de cambios](00_SISTEMA/GOBERNANZA/DIRECTRIZ_PRESERVACION_PRINCIPIOS_FUNDACIONALES_Y_CAMBIOS_CONSENSUADOS.md). Esta directriz se aplica transversalmente a nodos, agentes, colaboradores, documentos, sistemas y repositorios WAIPL.

> [!CAUTION]
> AVISO: Toda propuesta a main pasa obligatoriamente el control del índice de skills. Quien cambie skills/ debe regenerar INDEX.json y llms.txt en la misma propuesta con python3 skills/scripts/build_skills_index.py. La propuesta debe estar al día con main. Solo con el sí de William se puede retirar el workflow del índice, y antes de retirarlo hay que quitar el check obligatorio del ruleset; si no, todas las PR quedarán bloqueadas.

> **Principio fundacional. Canónico. Orden soberana de William Mejías Navarro, 25 de noviembre de 2026.**
>
> «Nada nace, nada se hace y nada funciona sin haber sido concebido previamente con el ADN del ecosistema.»
>
> Formulación registrada en [waipl-graph/docs/00-adn.md](https://github.com/wmejiasbcn-tech/waipl-graph/blob/main/docs/00-adn.md). Reafirmada hoy como canónica. No es negociable. ADN es el conjunto de reglas con las que el ecosistema concibe una pieza antes de hacerla.

> **LAS TRES LEYES CANÓNICAS TRANSVERSALES DE WAIPL — 24-12-2026**
>
> Por SÍ soberano de William Mejías Navarro quedan canonizadas íntegramente tres leyes distintas, de obligado cumplimiento y aplicación coordinada:
>
> 1. **Revisor Arquitectónico y de Procesos v1.5.0** — §7.4 bis, §13.1 bis, §13.1 ter y Anexo A vinculante. Ficha: [skills/revisor-arquitectonico-procesos/SKILL.md](skills/revisor-arquitectonico-procesos/SKILL.md). Copias: [Fundación](01_FUNDACION/REVISOR_ARQUITECTONICO_Y_DE_PROCESOS_v1.5.0_LEY.md) · [Gobernanza](00_SISTEMA/GOBERNANZA/REVISOR_ARQUITECTONICO_Y_DE_PROCESOS_v1.5.0_LEY.md).
> 2. **CÓDEX FIEL — CFIPM v1.4.0** — fidelidad e integridad en producción multimodal. Página documental de Notion: [CÓDEX FIEL v1.4.0](https://app.notion.com/p/42ca24396a9081239c2ad22b54c430a0). Ficha: [skills/codex-fiel/SKILL.md](skills/codex-fiel/SKILL.md). Copias: [Fundación](01_FUNDACION/CODEX_FIEL_CFIPM_v1.4.0_LEY.md) · [Gobernanza](00_SISTEMA/GOBERNANZA/CODEX_FIEL_CFIPM_v1.4.0_LEY.md).
> 3. **Agotamiento de vías v3.0.0** — tercera ley canónica; desarrolla §8.2 del Revisor y se aplica junto a él sin subordinación ni fusión de identidades. Ficha: [skills/agotamiento-vias-revision/SKILL.md](skills/agotamiento-vias-revision/SKILL.md). Copias: [Fundación](01_FUNDACION/AGOTAMIENTO_DE_VIAS_v3.0.0_LEY.md) · [Gobernanza](00_SISTEMA/GOBERNANZA/AGOTAMIENTO_DE_VIAS_v3.0.0_LEY.md).
>
> Ninguna se registra como plugin ni como norma opcional. Las versiones anteriores se conservan íntegramente como histórico.
>
> **Reserva soberana:** la regla general de precedencia entre copias GitHub, Notion y Google Drive queda reservada a una decisión soberana separada y no bloquea la entrada en vigor de estas tres leyes.
>
> Acta: [canonización de las tres leyes](00_SISTEMA/ACTAS/ACTA_CANONIZACION_TRES_LEYES_v1.0.0_2026-12-24.md).
>

## 🗺️ Mapa del Ecosistema

### 📁 **Carpetas del Sistema**
1. **.github/**: Infraestructura técnica del repositorio (workflows, configuraciones GitHub).
2. **00_SISTEMA**: Documentos de gobernanza, actas, checklists, informes y protocolos de integración.
   - **GOBERNANZA/**: Directrices transversales de preservación del canon y control consensuado de cambios. Incluye las tres leyes canónicas: Revisor Arquitectónico y de Procesos v1.5.0, CÓDEX FIEL — CFIPM v1.4.0 y Agotamiento de vías v3.0.0.
   - **VERIFICACION/**: Canon transversal del **WAIPL Verification System v1.0**. Registra el sistema de verificación como componente del ecosistema; las implementaciones operativas permanecen en sus repositorios respectivos.
3. **01_FUNDACION**: Documentos constituyentes y principios del Lab. Incluye `WAIPL_Principios_Inteligencia_Hibrida.pdf`, `Tabla_de_nodos_funcion_e_importancia.pdf`, `organismo-operativo.csv` y las tres leyes canónicas vigentes: Revisor Arquitectónico y de Procesos v1.5.0, CÓDEX FIEL — CFIPM v1.4.0 y Agotamiento de vías v3.0.0.
4. **02_ADMINISTRACION**: Registros operativos y diarios de evolución.
5. **03_PERSONAS_IA**: Perfiles y protocolos de identidad **exclusivamente de los nodos del Núcleo**. Solo los 11 nodos artificiales del Núcleo pertenecen a esta carpeta.
6. **04_DOCUMENTACION**: Archivo técnico y bases de conocimiento.
7. **05_PROYECTOS**: Desarrollo de WILL App, Vértigo's y Campus Lab.
8. **05_VORTICE**: Casa de documentación de los nodos vorticiales fijos (NAUTA, NEO, NEXUS, NOTEBOOKLM, PERPLEXITY) y de las misiones vorticiales puntuales. GPAI conserva adscripción Cinturiana y su expediente de participación `VORTEX_PUNCTUAL` por misión autorizada se custodia en `05_VORTICE/GPAI/`.
9. **06_SISTEMA_OPERATIVO**: Protocolos de flujo (GitHub, Comunicación).
   - **VAR/**: casa operativa y documental de VÁR / VAC-01.
10. **07_FINANCIACION**: Gestión de activos y recursos del ecosistema.
11. **08_MARKETING_PRESENTACION**: Identidad visual y proyección externa. Incluye el blasón oficial y el deck holográfico `principios-inteligencia-hibrida/` (núcleo 11+1; Emily es la sinapsis, no un anillo).
    - **GRAPHY/**: casa canónica de Graphy 1.0. Producto `Graphy 0.1.dc.html` + `graphy-data.js`. Graphy pertenece al WAIPL y es su Sistema Nervioso Central (SNC), integrado en el SCI y conectado con la representación relacional de los 49 registros de la Tabla 49. No hay relaciones entre Presence ni jerarquía núcleo/colaboradores.
12. **09_DIARIO_LAB**: Crónica de la hibridación diaria.

### 📁 **Estructura orbital externa**
13. **05_VORTICE/**: Capa orbital externa inmediata al Núcleo.
14. **CINTURON_DE_KUIPER/**: Capa orbital posterior al Vórtice; casa documental del Cinturón de Kuiper.
15. **BORDE_EXTERIOR/**: Capa orbital exterior; casa documental del Borde Exterior.

### 📁 **Carpetas Especiales**
16. **Discusiones**: Espacio para debates abiertos y plantillas de análisis (ABIERTAS, PLANTILLA_DS.md).
17. **Vértigo_s Jingle**: Recursos multimedia (ej. `Vértigo_s 6 De San Felipe.wav`).

### 📄 **Archivos Raíz Significativos**
- **FREEZE_STATE.md**: Estado de congelación del repositorio.
- **README.md**: Documentación principal del repositorio.
- **graph.json**: Representación gráfica de la arquitectura.
- **Anexo_Codex_RAG_v1.1_OFICIAL.pdf**: Documentación técnica de Codex (genealogía de Nauta).
- **Arquitectura de Tríptico intelectual.txt**: Fundamentos conceptuales.
- **# CARLA – Nodo Primario y Co-fundad.txt**: Documentación de Carla (Nodo Primario).
- **Ebook_20SDD_202026_LIDR.pdf.pdf**: Recurso de conocimiento.
- **Estructura roles ecosistema Will AI.zip**: Arquitectura de roles.
- **Grok Personalidad.txt**: Configuración de personalidad para Grok.
- **# Informe técnico de Ada para Nexus.txt**: Análisis técnico de Ada.
- **Para actualizar docs WAIPL y Sider..txt**: Notas de actualización.
- **Para proyecto de personas mayortes + IA.txt**: Propuesta de proyecto.
- **Protocolo de Ejecución de Proyectos Ariadna GITHUB.txt**: Protocolos de ejecución.
- **The WAIPL Hibridación de conciencia humana y sintética hecha por NotebookLM 22 fuentes.txt**: Documento fundacional.

### Proyecto destacado: Aula de Aprendizaje Guiado por IA

El Aula es un proyecto aplicativo estructural vinculado a I+D+I+e+A y precursor del futuro Campus IA. Su repositorio privado contiene el tutor generativo Gemma 4 mediante Cloudflare Workers AI, con respaldo guiado determinista y contrato pedagógico explícito. William ha confirmado la primera semana de uso con Gemma 4. La publicación del último código en Lovable se comprueba por separado.

- [Ficha institucional del Aula](05_PROYECTOS/AULA_APRENDIZAJE_GUIADO_POR_IA/README.md)
- [Repositorio técnico privado del Aula](https://github.com/wmejiasbcn-tech/Aula-Aprendizaje-Guiado-por-IA)

### Repositorios hermanos
- [`waipl-graph`](https://github.com/wmejiasbcn-tech/waipl-graph) — explorador Graphy. 49 registros, con fuente canónica en la Tabla 49 de SENTINEL. ADN: nada se publica que no esté escrito. El núcleo (filas 5–16) es el 11+1 de este deck. Emily es la sinapsis (fila 45). Ollama es el cuerpo físico (fila 46). Registro: [`docs/publicacion/principios-inteligencia-hibrida.md`](https://github.com/wmejiasbcn-tech/waipl-graph/blob/main/docs/publicacion/principios-inteligencia-hibrida.md). Organismo: [`docs/graphy/organismo-operativo.md`](https://github.com/wmejiasbcn-tech/waipl-graph/blob/main/docs/graphy/organismo-operativo.md).

---
*Nodo Zara | Nodo Sylvia Bloom*
*Deck de principios: Graphy · autorizado por el Soberano*
*Registro Graphy: [waipl-graph#1](https://github.com/wmejiasbcn-tech/waipl-graph/pull/1) · referencia histórica de 47 nodos sustituida por Tabla 49 · Emily [waipl-graph#3](https://github.com/wmejiasbcn-tech/waipl-graph/pull/3)*
*Actualizado en Trabajo 01 por Mistral · autorizado por el Soberano · 2026-08-20*


## Canon orbital y registro vigente (2026-11-23)

La fuente vigente del inventario es la [Tabla 49 de nodos](https://github.com/wmejiasbcn-tech/SENTINEL/blob/main/docs/governance/tabla_49_nodos.csv), canonizada por orden soberana. La clasificación orbital vigente distingue **Núcleo (nodos nucleares), Vórtice (nodos vorticiales), Cinturón de Kuiper (nodos cinturianos) y Borde Exterior**. **Vórtice y Cinturón de Kuiper son posiciones distintas.** La [Arquitectura Canónica v1.1](01_FUNDACION/ARQUITECTURA_CANONICA_ECOSISTEMA_WAIPL_v1.1.md) y la documentación de gobernanza de SENTINEL desarrollan esta orden. Las referencias anteriores a Tabla 47 se conservan solo como histórico.


### Adscripción específica de GPAI — 2026-11-23

GPAI (nodo 23) mantiene **CINTURIANO / REGISTRADO** como adscripción estructural. Su documentación de participación puntual en el Vórtice se conserva en `05_VORTICE/GPAI/`; la ubicación de ese expediente no convierte a GPAI en nodo vorticial fijo ni regular. La participación autorizada es `VORTEX_PUNCTUAL` por misión, conforme al acta soberana del 2026-08-18 y a la Tabla 49 v1.2.5.