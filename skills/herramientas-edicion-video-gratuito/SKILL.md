---
name: herramientas-edicion-video-gratuito
description: "Herramientas gratuitas de edición de vídeo y cuál usar en cada caso. La de ejecución es FFmpeg, libre y sin marca de agua. Úsala ante editar vídeo gratis, programa de montaje gratuito, FFmpeg, o elegir editor sin pago."
type: workflow
lifecycle: active
---

# Herramientas de edición de vídeo gratuito

Skill para elegir y usar un editor de vídeo que no cobra y no estampa su marca en el resultado. Complementa `superposicion-logos`, `sincronizacion-voz` e `interpolacion-voz`.

## Qué significan las palabras

- **Gratuito.** No hay que pagar para usarlo.
- **Libre (código abierto).** Además de no pagar, el programa se puede leer y copiar. Una licencia GPL es de ese tipo. No pone marca de agua en lo que exportas.
- **Gratis pero no libre.** No se paga, pero el programa es cerrado y la versión de pago guarda funciones.
- **FFmpeg.** Programa libre de línea de órdenes: se le escribe una instrucción y lee o escribe el vídeo. Es la herramienta que esta skill ejecuta, porque no depende de una pantalla de montaje.
- **Línea de órdenes.** Escribir la instrucción en texto, en vez de arrastrar clips con el ratón.
- **Montaje en línea de tiempo.** El editor de escritorio, con pistas, cortes y preescucha. Sirve cuando una persona va a cortar a mano.

## Regla de elección

| Encargo | Herramienta | Por qué |
|---|---|---|
| Medir, tapar una marca, copiar el sonido, no retocar nada más | FFmpeg, vía `superposicion-logos` | Control al píxel y el sonido se copia entero |
| Solo mirar duración, tamaño, imagen y sonido | `scripts/ficha_video.py` | No modifica el archivo |
| Cortar sin volver a comprimir | LosslessCut | Corta el archivo; no lo vuelve a comprimir |
| Montar en una línea de tiempo, ordenador modesto | Shotcut o Kdenlive | Libres, sin tope de exportación |
| Montaje muy simple | OpenShot | Libre, menos preciso |
| Color, sonido y efectos en un ordenador potente | DaVinci Resolve, versión gratuita | No es libre. Llega a 3840×2160, 60 imágenes por segundo y 8 bits de color. La versión Studio se paga |
| Animación o composición ya dentro de Blender | Editor de vídeo de Blender | Libre. No es el primer sitio para un simple tapado de marca |
| Pasar un archivo a otro formato | HandBrake | Libre. Solo convierte; no coloca logos |

No usar copias “activadas”, portales de descarga ni versiones rotas de programas de pago. Solo el sitio oficial.

## Sitios oficiales

- FFmpeg: https://ffmpeg.org/
- Shotcut: https://shotcut.org/
- Kdenlive: https://kdenlive.org/
- OpenShot: https://www.openshot.org/
- DaVinci Resolve: https://www.blackmagicdesign.com/products/davinciresolve
- Blender: https://www.blender.org/
- HandBrake: https://handbrake.fr/
- LosslessCut: https://github.com/mifi/lossless-cut

## Cuándo activar

- Hay que editar vídeo y no se ha dicho qué programa usar.
- Alguien propone un editor de pago o una página de descargas.
- Hay que dejar constancia de duración, tamaño e imagen y sonido antes de tocar nada.

## Paradas

- No declarar un programa como gratuito si solo lo es con marca de agua, con tope de minutos o con cuenta de pago.
- No instalar desde un sitio que no sea el oficial.
- No recodificar el sonido si la orden es conservarlo. FFmpeg puede copiarlo (`-c:a copy`: copia el sonido, no lo vuelve a comprimir).

## Flujo

1. Decir si el encargo es medición, tapado de marca, corte o montaje a mano.
2. Elegir la fila de la tabla. Si es tapado de marca, pasar a `superposicion-logos`.
3. Si solo hay que leer el archivo, ejecutar la ficha:

```
python3 scripts/ficha_video.py VIDEO
```

4. Entregar la ficha y la herramienta elegida. Estado HECHO si duración e imagen se leyeron. PENDIENTE si el archivo no se abre.

## Output esperado

- Herramienta elegida y por qué, en una línea.
- Si es de pago en su tramo alto, decirlo (Resolve Studio).
- Ficha del archivo: peso, duración, imagen, sonido.
- Estado: HECHO o PENDIENTE.

## Primera ejecución

2026-12-03. FFmpeg 7, ya presente, sin instalar nada. Ficha del vídeo de la presentación, antes de tapar la marca:

- Peso 9.496.940 bytes.
- Duración 00:00:41.80.
- Imagen H.264, 720×720, 25 imágenes por segundo.
- Sonido AAC, 48.000 Hz, estéreo.

La misma ficha, después de colocar el blasón: misma duración, mismo cuadro, mismo tipo de sonido. El peso pasa a 10.657.557 bytes porque la imagen se volvió a comprimir; el sonido no. Estado: **HECHO**.
