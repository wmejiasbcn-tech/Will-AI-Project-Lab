#!/usr/bin/env python3
"""Ficha de un vídeo con la herramienta gratuita FFmpeg. No modifica el archivo.

FFmpeg es el programa libre de línea de órdenes que lee y escribe vídeo.
Esta ficha solo mira: tamaño, duración, imágenes por segundo, imagen y sonido.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python3 ficha_video.py VIDEO", file=sys.stderr)
        return 2
    ruta = Path(sys.argv[1])
    if not ruta.is_file():
        print(f"No está el archivo: {ruta}", file=sys.stderr)
        return 2
    proc = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(ruta)], capture_output=True, text=True)
    texto = proc.stderr
    duracion = ""
    video = ""
    audio = ""
    for linea in texto.splitlines():
        limpia = linea.strip()
        if limpia.startswith("Duration:"):
            duracion = limpia.split("Duration:", 1)[1].split(",", 1)[0].strip()
        if "Video:" in limpia and not video:
            video = limpia
        if "Audio:" in limpia and not audio:
            audio = limpia
    peso = ruta.stat().st_size
    print(f"archivo {ruta.name}")
    print(f"peso_bytes {peso}")
    print(f"duracion {duracion or 'NO LEIDA'}")
    print(f"imagen {video or 'NO LEIDA'}")
    print(f"sonido {audio or 'NO LEIDO'}")
    if not duracion or not video:
        print("PENDIENTE")
        return 1
    print("HECHO")
    return 0


if __name__ == "__main__":
    sys.exit(main())
