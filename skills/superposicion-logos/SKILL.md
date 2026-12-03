---
name: superposicion-logos
description: "Técnica para colocar un logo encima de una marca de agua, al tamaño justo y durante todo el vídeo, sin redibujar el logo ni retocar el resto. Úsala ante superponer logo, tapar marca de agua, blasón sobre HeyGen, overlay de emblema o cubrir un sello."
type: workflow
lifecycle: active
---

# Superposición de logos — Tapar la marca, no retocar el vídeo

Skill para poner un logo ya dado encima de una marca, de forma que la tape entera y no cambie nada más. Complementa `herramientas-edicion-video-gratuito`. No sustituye al blasón oficial ni lo redibuja.

## Cuándo activar

- Hay que tapar una marca de agua con un logo o un blasón que ya existe como archivo.
- La orden dice copiar y pegar: mismo tamaño de imagen, misma duración, mismo sonido.
- No hay orden de reencuadrar, recolorear, acelerar ni rehacer el vídeo.

## Qué significan las palabras que usa esta ficha

- **Píxel.** Un punto de la imagen. En un cuadro de 720×720 hay 720 puntos de ancho y 720 de alto.
- **Imágenes por segundo (fps).** Cuántos cuadros caben en un segundo. 25 fps es el ritmo del vídeo de origen.
- **Transparencia.** Las zonas del archivo del logo que no se pintan. Si no las hay, el logo trae un fondo propio y taparía un rectángulo, no solo el emblema.
- **H.264.** La compresión de la imagen. Es la misma familia que trae el original. Al poner el logo hay que volver a comprimir solo la imagen.
- **CRF 15.** El número de esa compresión. Más bajo, más fiel y más peso. 15 mantiene el rostro sin hinchar el archivo.
- **AAC.** La compresión del sonido. No se vuelve a hacer: se copia.
- **Huella del sonido.** Un sello calculado sobre el audio. Si el original y el resultado dan el mismo sello, el sonido no cambió.

## Reglas

1. El logo se usa tal cual. No se redibuja, no se recolorea, no se le recorta el borde.
2. El resto del vídeo no se toca: ni color, ni encuadre, ni velocidad, ni sonido.
3. La marca tiene que quedar tapada en todos los cuadros, no solo en uno.
4. El tamaño es el justo: el emblema cubre la marca y un margen de 7 píxeles. No más.
5. Si una mano cruza esa esquina, el logo se queda encima. Si no, la marca vuelve a verse.
6. Solo sobre material del que William es dueño, o que haya autorizado por escrito. No sirve para quitar marcas ajenas.

## Paradas

Parar y decirlo. No improvisar.

- El archivo del logo no tiene transparencia.
- En la zona indicada no hay marca medible.
- El círculo necesario tapa la cara o ocupa más del 40 % del lado corto.
- El emblema se saldría del cuadro. No se recorta para que quepa.
- No se puede copiar el sonido. No se recodifica el audio para “salir del paso”.

## Flujo

1. Leer la orden y la zona aproximada de la marca. No adivinar la posición a ojo.
2. Sacar un fotograma y medir los píxeles de la marca (claros, poco saturados, sobre zona oscura).
3. Calcular el círculo más pequeño que los cubre y sumar 7 píxeles de margen.
4. Escalar el logo para que su parte visible, no el lienzo vacío, tenga ese diámetro.
5. Aplicar el logo quieto durante todo el vídeo. Imagen en H.264 con CRF 15. Sonido copiado.
6. Verificar: mismo ancho, mismo alto, misma duración, mismas imágenes por segundo, misma huella de sonido, y la marca por debajo del 40 % de los puntos medidos. Lo que quede suele ser el brillo del propio emblema, no la marca.

La herramienta es el programa libre FFmpeg, llamado desde `scripts/superponer_logo.py`.

```
python3 scripts/superponer_logo.py medir VIDEO --zona x0,y0,x1,y1
python3 scripts/superponer_logo.py colocar VIDEO LOGO --zona x0,y0,x1,y1
python3 scripts/superponer_logo.py aplicar VIDEO LOGO SALIDA --zona x0,y0,x1,y1
python3 scripts/superponer_logo.py verificar ORIGINAL RESULTADO --zona x0,y0,x1,y1
```

## Output esperado

- Caja de la marca en píxeles y círculo usado.
- Tamaño y posición del logo.
- Verificación: HECHO o PENDIENTE, con la huella del sonido.
- Si hay parada, el motivo, sin archivo a medias presentado como final.

## Primera ejecución

2026-12-03. Presentación de William grabada con HeyGen. Cuadro 720×720, duración 00:00:41.80, 25 imágenes por segundo.

Medición en la zona 470,540,700,710, segundo 10:

- 4931 puntos de marca.
- Caja 504,572–655,660 (152×89).
- Círculo centro 577.93, 601.78, radio 77.36.
- Blasón oficial, sin alterar: 171×170 píxeles, colocado en 492,517. Diámetro visible 168.7. Margen 7.

Verificación contra el vídeo ya entregado: tamaño, duración e imágenes por segundo iguales. Huella de sonido `MD5=3a6d78d2f24173d5b74b4a1dd85367d8`, igual en los dos archivos. Puntos de marca 4931 antes y 341 después. Esos 341 son el brillo del blasón, no las letras de la marca. Estado: **HECHO**.

La misma orden, ejecutada de nuevo por el script sobre un segundo de prueba, coloca el blasón en la misma posición.
