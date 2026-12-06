---
name: agotamiento-vias-revision
description: "Obliga a agotar y documentar todas las vías pertinentes, seguras y autorizadas, incluidas las improbables, antes de activar SEMÁFORO ROJO o declarar ausente un dato. Desarrolla el §8.2 del Revisor Arquitectónico y de Procesos v1.4.0 y se aplica siempre junto a él: en toda revisión, toda autorrevisión, toda falta de acceso y antes de elevar nada al Soberano."
type: workflow
lifecycle: active
version: 2.0.0
---

# Agotamiento de vías — condición permanente de cierre

Orden soberana de William Mejías Navarro, 23 de noviembre de 2026. Alineada con el Revisor Arquitectónico y de Procesos v1.4.0, ley canónica desde el 4 de diciembre de 2026, el 6 de diciembre de 2026.

No se termina una revisión ni una autorrevisión sin haber agotado y documentado todas las vías pertinentes, disponibles, seguras y autorizadas para obtener la información, incluidas las improbables. Solo después, si la imposibilidad es real, se activa SEMÁFORO ROJO (§8 del Revisor) y se eleva al Soberano.

## Relación con el Revisor v1.4.0

El Revisor v1.4.0 y esta skill son una sola unidad y se aplican siempre juntos. El Revisor es la ley: integra el agotamiento de vías en su núcleo (§0.2, §8.1 y §8.2). Esta skill lo desarrolla en pasos operativos y no lo sustituye, reduce ni modifica. Si hubiera diferencia, prevalece el Revisor v1.4.0 y la diferencia se eleva al Soberano.

Una comprobación no está en VERDE si queda una vía pertinente sin intentar. Tampoco cumple el CÓDEX FIEL (reglas 4 y 9 de la sección 3): declarar un dato ausente o DESCONOCIDO exige haber agotado y documentado antes las vías.

## Cuándo activar

- Al aplicar el Revisor v1.4.0, en autorrevisión (modalidad A) o en revisión externa (modalidad B).
- Al no poder obtener, inspeccionar, interpretar, contrastar o verificar una fuente, dato, evidencia, permiso o decisión.
- Antes de afirmar que algo «no existe», «no está» o «no consta».
- Antes de activar SEMÁFORO ROJO o de preguntar al Soberano por una solución.

## Regla

1. Identifica con exactitud qué hay que encontrar o comprobar y qué paso o conclusión depende de ello.
2. Enumera y ejecuta todas las vías disponibles: conectores, repositorios del ecosistema (no solo el repositorio madre), ramas, commits, historial, issues, PR y sus comentarios, documentos, Notion, aplicaciones, enlaces, APIs públicas, caché, copias locales, metadatos, registros y conversaciones previas.
3. Incluye vías improbables: subdominios, endpoints de preview, logs públicos, exportaciones y copias de seguridad mencionadas en commits, issues o comentarios. **Buscarlas es obligatorio; acceder a ellas queda limitado a métodos autorizados, seguros y de solo lectura cuando proceda. No se activan webhooks, no se ejecutan procesos con efectos secundarios, no se accede a datos sensibles, no se eluden controles de acceso y no se hacen acciones destructivas. Si una vía no es segura o no está autorizada, se documenta su descubrimiento y su limitación y se buscan alternativas seguras equivalentes.**
4. Documenta cada vía con los campos del §8.2 del Revisor: dónde se buscó, qué se hizo, qué se encontró, qué no se encontró, qué se descartó y por qué, qué alternativas se probaron y su resultado, qué restricciones hay.
5. Si la información aparece, se usa y la comprobación continúa. Si, tras agotar las vías, la imposibilidad es real y afecta a alguna de las tres comprobaciones, se activa SEMÁFORO ROJO con el formato del §8.5 del Revisor.

No basta con afirmar «he agotado las vías»: hay que demostrarlo. No basta con enumerar herramientas: hay que decir qué se hizo con cada una y qué resultado dio. No se inventan intentos, resultados ni descartes.

## Prohibido

- Cerrar o entregar con PENDIENTE, POR VERIFICAR, POR COMPROBAR, AMARILLO, PARCIAL, «no reconsultado», BLOQUEADO como sustituto de SEMÁFORO ROJO o cualquier fórmula equivalente (§0.2 del Revisor).
- Activar SEMÁFORO ROJO por comodidad, una búsqueda superficial, un fallo aislado de herramienta o una primera hipótesis de inaccesibilidad (§8.1 del Revisor).
- Afirmar que algo no existe tras buscar en una sola fuente o repositorio.
- Preguntar al Soberano antes de agotar las vías.
- Eludir controles de acceso, provocar efectos no autorizados o acceder a recursos sensibles o destructivos para cumplir el agotamiento.

## Registro de vías (se adjunta a la revisión)

```
VÍAS AGOTADAS
- [vía]: qué se buscó · qué se hizo · resultado · motivo de descarte o restricción
- ...
```

Si tras ese registro procede parar, se usa literalmente el formato **SEMÁFORO ROJO — PARADA OBLIGATORIA** del §8.5 del Revisor v1.4.0. El trabajo hecho se conserva y se reanuda desde el punto exacto cuando el Soberano aporte la solución (§8.3 y §8.4).

## Versiones

- **v2.0.0 (6-12-2026):** alineación con el Revisor v1.4.0. Sustituye BLOQUEADO y PARCIAL como salidas por SEMÁFORO ROJO; adopta los campos de documentación del §8.2 y el formato del §8.5; extiende la búsqueda a todos los repositorios del ecosistema; enlaza con las reglas 4 y 9 de la sección 3 del CÓDEX FIEL v1.3.0.
- **v1 (23-11-2026):** versión inicial, redactada cuando estaba vigente el Revisor v1.2.0. Se conserva en el historial de git.
