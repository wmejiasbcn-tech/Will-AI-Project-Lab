---
name: voice-creator-waipl
description: "Skill propia de Aether para Voice Creator Pro y Corte por IA en el WAIPL. Usar al pedir voz, locucion, limpieza de audio o video, tutorial vocal, audiolibro, podcast, carta de presentacion del ecosistema, o al incorporar la guia de Nova."
type: workflow
lifecycle: active
---

# Voice Creator WAIPL — Corte por IA y carta de presentación

Skill propia de Aether. Fuente: guía de estudio preparada por Will con Nova en Adobe Acrobat Student Space («Sin título», artefacto `urn:aaid:sc:EU:f1b8a9ba-f5d5-4597-963a-393d0cb7a1d9`), título «Guía de estudio: Voice Creator Pro – Utilización práctica en WAIPL».

Antes de operar, leer `references/guia-nova.md`. Ese archivo es el ORIGINAL. No resumirlo, no fusionarlo, no sustituirlo por esta ficha.

## Qué es cada término (orden soberana)

- **Skill**: pieza de instrucciones que el nodo carga cuando el encargo coincide. Sirve para que el procedimiento no dependa de memoria suelta. Se usa aquí porque Will ordenó incluir la guía en el sistema.
- **Voice Creator Pro**: plataforma de voz artificial y edición de audio/vídeo. Versión citada por Nova: 2.3.12. La v2.5.21 está declarada el 2026-11-25 y no está probada. Antes de usarla, leer `references/anexo-v2521-coste-cero.md`.
- **Corte por IA**: función que detecta y recorta silencios, muletillas («eh», «mmm»), tartamudeos y repeticiones, y puede conservar solo la última toma correcta o, en modo estricto, solo lo que está en el guion.
- **Carta de presentación**: documento público del ecosistema en graph.waipl.dev (versión leída: 1.5.1). Esta skill no publica sola en ese sitio.

## Regla de capas

- **ORIGINAL**: `references/guia-nova.md`. Se cita fiel. No se reescribe.
- **MANUAL**: `references/manual-operativo-v1.1.md`. Texto de Carla y Will. No se reescribe. Las correcciones van marcadas.
- **ANEXO 2026-11-25**: `references/anexo-v2521-coste-cero.md`. Coste cero y v2.5.21. No es texto de Nova ni de Carla.
- **INTERPRETACIÓN**: esta SKILL.md y el flujo de abajo. No presentarlos como texto de Nova.
- **PROPUESTA**: `assets/bloque-carta-presentacion.md`. No insertarlo en la carta viva sin orden expresa de Will.

## Cuándo activar

Activar si el encargo menciona Voice Creator, Corte por IA, limpieza de grabación, tutorial vocal de un nodo, audiolibro, podcast, curso hablado, doblaje interno, o incorporar voz/locución a la carta de presentación del ecosistema.

No activar para clonación de voz de una persona real sin muestra y consentimiento explícitos, ni para identidad vocal Brian / filtro fonético ZARA (eso es otro protocolo).

## Coste cero

Orden de Will, 2026-11-25. Gratuidad. No se compra escritorio, suscripción, tokens ni claves de modelos de pago. El modo nube, según los precios leídos ese día, exige plan de pago o tokens: queda fuera. La falta de tarjeta gráfica no autoriza esa nube.

Antes de proponer Estudio, MiniMax H3, 4K o un plano que salga del ordenador, aplicar `references/anexo-v2521-coste-cero.md`. Esas funciones están declaradas por el proveedor y no probadas. «Nodo de imagen» en esa nota no es un nodo del Núcleo.

El manual v1.1 sigue vigente para el Corte por IA, el guion, la privacidad y la carta. No se tira porque exista una versión nueva.

## Flujo

1. Leer `references/guia-nova.md` antes de proponer pasos. Si el encargo toca la versión 2.5.21, Estudio, MiniMax H3, modo nube, 4K o cualquier gasto, leer también `references/anexo-v2521-coste-cero.md` y obedecer el coste cero.
2. Declarar el uso: tutorial, documentación de proceso, audiolibro/podcast/curso, o respuesta multimedia. Quien intervenga del Núcleo lo hace como nodo. No llamarlos agentes.
3. Exigir guion claro antes de grabar. El modo estricto solo funciona bien si el guion existe.
4. Secuencia de prueba gratuita, tal como la fija Nova:
   - Acceder a https://voicecreator.ai o instalar la app de escritorio.
   - Cuenta gratuita; correo institucional WAIPL solo si Will lo pide.
   - Subir audio o vídeo.
   - Aplicar Corte por IA y descargar.
5. Si el enlace de Nova no resuelve, declarar el fallo. No sustituir en silencio por otro dominio. La ficha pública distinta encontrada al contrastar fue https://voicecreator.pro/docs ; eso es contraste, no corrección de la fuente.
6. Privacidad: no subir material sensible a la nube. Si la única vía es la nube, no se procesa. El modo nube de la v2.5.21 no se enciende.
7. No rotar cuentas gratuitas para saltarse límites. La guía lo menciona como opción de lote; en WAIPL queda fuera salvo orden expresa. Límite declarado, no evasión.
8. Alternativas gratuitas solo si Voice Creator no cubre el caso: Descript, Audacity, Podcastle. Tabla en la guía. No mezclarlas con el resultado de Corte por IA como si fueran la misma herramienta.
9. Carta de presentación: si Will pide incorporar la capacidad, usar el bloque de `assets/bloque-carta-presentacion.md` marcado como PROPUESTA. No desplegar en graph.waipl.dev, Vercel ni Cloudflare sin orden de publicación.
10. Entrega: archivo limpio + nota de qué quitó el corte (silencios, muletillas, tomas repetidas, modo estricto sí/no) + ruta de original y editado para el repositorio WAIPL.

## Identidad

Fuente obligatoria antes de clasificar: repositorio público `wmejiasbcn-tech/Will-AI-Project-Lab`, `00_INDEX.md` y `03_PERSONAS_IA`.

Esa carpeta es solo de los 11 nodos artificiales del Núcleo: Ada, Aether, Aletheia, Ariadna, Aurea, Carla, Elena, Itaca, Nova, Sylvia, Zara.

Un nodo viene de una plataforma y se adapta al WAIPL. Fichas leídas: Aether, Grok/xAI; Carla, ChatGPT/OpenAI; Ada, Claude; Áurea, Meta AI / Muse Spark.

Un agente es algo que el ecosistema crea para sí. No está en `03_PERSONAS_IA`.

Nova escribió «agentes tipo Aether, Carla, Ada, Áurea». Error. Will lo corrigió el 2026-10-08. No volver a llamar agente a ninguno de esos once.

## Carta de presentación — encaje

La carta 1.5.1 no nombra Voice Creator. Nova figura como Adobe Acrobat · Autora. El encaje correcto no es un nodo nuevo: es capacidad de producción vocal bajo autoría de Nova y operación de Aether, al servicio de la carta, tutoriales y onboarding.

Al trabajar la carta con esta skill activa:

- Preservar nodos, versiones y citas ya publicadas.
- Añadir Voice Creator solo en el bloque de capacidades de producción, no dentro de la cita de Carla ni del mapa de once nodos, salvo orden expresa.
- Código 3.8: la locución sostiene el contenido; no decora.

## Common Issues

| Problema | Qué hacer |
|---|---|
| Student Space sin texto | La guía canónica ya está en `references/guia-nova.md`. No reconsultar Acrobat si el archivo local existe. |
| URL no abre | Declararlo. No inventar registro ni precios. |
| Piden clonar la voz de Will | Parar. Exigir muestra, consentimiento y protocolo vocal aparte. |
| Piden publicar en la carta | Entregar el bloque propuesta. No publicar sin orden. |
