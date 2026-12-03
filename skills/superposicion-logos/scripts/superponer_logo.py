#!/usr/bin/env python3
"""Superpone un logo sobre una marca, sin recortar el logo ni tocar el sonido.

Tres pasos: medir la marca, calcular el tamaño justo, aplicar y verificar.
No recorta el logo. No redibuja. Si el archivo del logo no tiene transparencia,
se detiene.
"""

from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Falta Pillow, la librería que lee imágenes. No se puede medir.", file=sys.stderr)
    sys.exit(2)


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def sonda(path: Path) -> dict:
    """Lee tamaño, duración e imágenes por segundo. No modifica el archivo."""
    proc = run(["ffmpeg", "-hide_banner", "-i", str(path)])
    text = proc.stderr
    info = {"ruta": str(path), "texto": text}
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("Duration:"):
            # Duration: 00:00:41.80, start: ...
            dur = line.split("Duration:", 1)[1].split(",", 1)[0].strip()
            h, m, s = dur.split(":")
            info["duracion_s"] = int(h) * 3600 + int(m) * 60 + float(s)
            info["duracion"] = dur
        if "Video:" in line and "fps" in line:
            # ... 720x720 ... 25 fps
            if "x" in line:
                for token in line.replace(",", " ").split():
                    if "x" in token and token.replace("x", "").isdigit():
                        w, h = token.split("x")
                        info["ancho"] = int(w)
                        info["alto"] = int(h)
                        break
            for token in line.split(","):
                token = token.strip()
                if token.endswith(" fps"):
                    info["fps"] = float(token.split()[0])
                if token.startswith("Video:"):
                    info["video"] = token
        if "Audio:" in line:
            info["audio"] = line
    return info


def huella_audio(path: Path) -> str:
    """Huella del sonido copiado, sin volver a comprimirlo."""
    proc = run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", "-c", "copy", "-f", "md5", "-"])
    if proc.returncode != 0 or "MD5=" not in proc.stdout:
        return ""
    return proc.stdout.strip()


def cruz(o, a, b) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def casco(puntos: list[tuple[int, int]]) -> list[tuple[int, int]]:
    pts = sorted(set(puntos))
    if len(pts) <= 1:
        return pts
    lower: list[tuple[int, int]] = []
    for p in pts:
        while len(lower) >= 2 and cruz(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[int, int]] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cruz(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def distancia(a, b) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def circulo2(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, distancia(a, b) / 2)


def circulo3(a, b, c):
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-8:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy, math.hypot(ux - ax, uy - ay))


def cubre(c, p, eps=0.05) -> bool:
    return distancia((c[0], c[1]), p) <= c[2] + eps


def circulo_minimo(casco_pts: list[tuple[int, int]]):
    mejor = None
    n = len(casco_pts)
    for i in range(n):
        for j in range(i + 1, n):
            c = circulo2(casco_pts[i], casco_pts[j])
            if all(cubre(c, p) for p in casco_pts):
                if mejor is None or c[2] < mejor[2]:
                    mejor = c
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                c = circulo3(casco_pts[i], casco_pts[j], casco_pts[k])
                if c and all(cubre(c, p) for p in casco_pts):
                    if mejor is None or c[2] < mejor[2]:
                        mejor = c
    return mejor


def pixeles_marca(path: Path, zona: tuple[int, int, int, int]) -> list[tuple[int, int]]:
    """Píxeles claros y poco saturados: la marca gris o blanca sobre ropa oscura."""
    imagen = Image.open(path).convert("RGB")
    px = imagen.load()
    x0, y0, x1, y1 = zona
    x1 = min(x1, imagen.size[0])
    y1 = min(y1, imagen.size[1])
    brutos = []
    for y in range(max(0, y0), y1):
        for x in range(max(0, x0), x1):
            r, g, b = px[x, y]
            luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
            mx = max(r, g, b)
            mn = min(r, g, b)
            sat = (mx - mn) / (mx + 1e-6)
            if 80 <= luma <= 210 and sat < 0.18 and abs(int(r) - int(g)) < 25 and abs(int(g) - int(b)) < 25:
                brutos.append((x, y))
    conjunto = set(brutos)
    nucleo = []
    for x, y in brutos:
        vecinos = 0
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                if (x + dx, y + dy) in conjunto:
                    vecinos += 1
        if vecinos >= 8:
            nucleo.append((x, y))
    return nucleo


def caja_de(puntos: list[tuple[int, int]]) -> tuple[int, int, int, int]:
    xs = [p[0] for p in puntos]
    ys = [p[1] for p in puntos]
    return min(xs), min(ys), max(xs), max(ys)


def opaco(logo: Image.Image) -> tuple[int, int, int, int]:
    alfa = logo.convert("RGBA").getchannel("A")
    caja = alfa.getbbox()
    if caja is None:
        raise SystemExit("El logo no tiene ningún píxel visible.")
    hist = alfa.histogram()
    if hist[0] == 0:
        raise SystemExit(
            "PARADA. El logo no tiene transparencia. No se recorta ni se redibuja. "
            "Hace falta el archivo con fondo transparente, o una orden distinta."
        )
    return caja


def geometria(logo_path: Path, centro, radio: float, margen: float) -> dict:
    logo = Image.open(logo_path)
    caja = opaco(logo)
    ancho_opaco = caja[2] - caja[0]
    alto_opaco = caja[3] - caja[1]
    diametro = (radio + margen) * 2
    escala = diametro / max(ancho_opaco, alto_opaco)
    destino_w = max(1, round(logo.size[0] * escala))
    destino_h = max(1, round(logo.size[1] * escala))
    # El centro del disco visible (no el del lienzo) cae sobre el centro de la marca.
    ocx = (caja[0] + caja[2]) / 2
    ocy = (caja[1] + caja[3]) / 2
    ox = round(centro[0] - ocx * (destino_w / logo.size[0]))
    oy = round(centro[1] - ocy * (destino_h / logo.size[1]))
    return {
        "escala": escala,
        "ancho": destino_w,
        "alto": destino_h,
        "x": ox,
        "y": oy,
        "diametro": diametro,
        "caja_opaca": caja,
    }


def fotograma(video: Path, segundo: float, destino: Path) -> None:
    proc = run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-ss", str(segundo), "-i", str(video), "-frames:v", "1", str(destino),
    ])
    if proc.returncode != 0 or not destino.is_file():
        raise SystemExit(f"No se pudo sacar un fotograma: {proc.stderr[-400:]}")


def cmd_medir(args) -> int:
    zona = tuple(int(v) for v in args.zona.split(","))
    if len(zona) != 4:
        print("La zona se escribe x0,y0,x1,y1.", file=sys.stderr)
        return 2
    foto = Path(args.foto) if args.foto else Path("/tmp/superponer_logo_medir.png")
    fotograma(Path(args.video), args.segundo, foto)
    puntos = pixeles_marca(foto, zona)
    if len(puntos) < 30:
        print("PENDIENTE. En esa zona no hay marca clara suficiente para medir. No se coloca nada.")
        return 1
    x0, y0, x1, y1 = caja_de(puntos)
    circ = circulo_minimo(casco(puntos))
    if circ is None:
        print("PENDIENTE. No se pudo cerrar el círculo de la marca.")
        return 1
    print(f"puntos {len(puntos)}")
    print(f"caja {x0},{y0},{x1},{y1}")
    print(f"ancho {x1 - x0 + 1}")
    print(f"alto {y1 - y0 + 1}")
    print(f"circulo {circ[0]:.2f},{circ[1]:.2f},{circ[2]:.2f}")
    print(f"fotograma {foto}")
    return 0


def leer_circulo(args, video: Path):
    if args.circulo:
        cx, cy, radio = (float(v) for v in args.circulo.split(","))
        return (cx, cy), radio
    if not args.zona:
        print("Hace falta --zona x0,y0,x1,y1 o --circulo cx,cy,radio.", file=sys.stderr)
        raise SystemExit(2)
    zona = tuple(int(v) for v in args.zona.split(","))
    foto = Path("/tmp/superponer_logo_base.png")
    fotograma(video, args.segundo, foto)
    puntos = pixeles_marca(foto, zona)
    if len(puntos) < 30:
        print("PARADA. No hay marca medible en la zona. No se inventa la posición.")
        raise SystemExit(1)
    circ = circulo_minimo(casco(puntos))
    if circ is None:
        print("PARADA. No se pudo cerrar el círculo.")
        raise SystemExit(1)
    caja = caja_de(puntos)
    print(f"marca caja {caja[0]},{caja[1]},{caja[2]},{caja[3]} puntos {len(puntos)}")
    print(f"circulo {circ[0]:.2f},{circ[1]:.2f} radio {circ[2]:.2f}")
    return (circ[0], circ[1]), circ[2]


def cmd_colocar(args) -> int:
    video = Path(args.video)
    geo = geometria(Path(args.logo), *leer_circulo(args, video), args.margen)
    sonda_v = sonda(video)
    print(f"logo {geo['ancho']}x{geo['alto']} en {geo['x']},{geo['y']}")
    print(f"diametro_visible {geo['diametro']:.1f}")
    print(f"video {sonda_v.get('ancho')}x{sonda_v.get('alto')} {sonda_v.get('duracion')} {sonda_v.get('fps')} fps")
    alto = sonda_v.get("alto") or 0
    ancho = sonda_v.get("ancho") or 0
    if geo["diametro"] > 0.40 * min(ancho, alto):
        print("AVISO. El logo ocuparía más del 40 % del lado corto. Revisar antes de aplicar.")
    if geo["y"] < alto * 0.45 and alto:
        print("AVISO. El logo entra en la mitad superior. Puede tapar la cara. Parar si no hay orden.")
    return 0


def cmd_aplicar(args) -> int:
    video = Path(args.video)
    salida = Path(args.salida)
    centro, radio = leer_circulo(args, video)
    geo = geometria(Path(args.logo), centro, radio, args.margen)
    info = sonda(video)
    alto = info.get("alto") or 0
    ancho = info.get("ancho") or 0
    if not args.forzar:
        if geo["diametro"] > 0.40 * min(ancho or 1, alto or 1):
            print("PARADA. El logo queda demasiado grande. Repetir con --forzar solo si hay orden.")
            return 1
        if alto and geo["y"] < alto * 0.45:
            print("PARADA. El logo entra en la mitad superior. Repetir con --forzar solo si hay orden.")
            return 1
        if geo["x"] < 0 or geo["y"] < 0 or geo["x"] + geo["ancho"] > ancho or geo["y"] + geo["alto"] > alto:
            print("PARADA. El logo se saldría del cuadro. No se recorta el emblema.")
            return 1
    filtro = (
        f"[1:v]scale={geo['ancho']}:{geo['alto']}:flags=lanczos,format=rgba[lg];"
        f"[0:v][lg]overlay={geo['x']}:{geo['y']}:format=auto:eof_action=repeat[v]"
    )
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    if args.segundos:
        cmd += ["-t", str(args.segundos)]
    cmd += ["-i", str(video), "-i", str(args.logo), "-filter_complex", filtro,
            "-map", "[v]", "-map", "0:a:0",
            "-c:v", "libx264", "-crf", str(args.crf), "-preset", "slow",
            "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "copy", "-movflags", "+faststart", str(salida)]
    print(f"aplicando {geo['ancho']}x{geo['alto']} en {geo['x']},{geo['y']} margen {args.margen}")
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        print("PARADA. La herramienta no pudo escribir el vídeo.", file=sys.stderr)
        return proc.returncode
    print(f"escrito {salida}")
    return 0


def cmd_verificar(args) -> int:
    original = Path(args.original)
    resultado = Path(args.resultado)
    a = sonda(original)
    b = sonda(resultado)
    fallos = []
    if a.get("ancho") != b.get("ancho") or a.get("alto") != b.get("alto"):
        fallos.append(f"tamaño {a.get('ancho')}x{a.get('alto')} frente a {b.get('ancho')}x{b.get('alto')}")
    if abs(a.get("duracion_s", -1) - b.get("duracion_s", -2)) > 0.05:
        fallos.append(f"duración {a.get('duracion')} frente a {b.get('duracion')}")
    if abs(a.get("fps", -1) - b.get("fps", -2)) > 0.01:
        fallos.append(f"imágenes por segundo {a.get('fps')} frente a {b.get('fps')}")
    ha = huella_audio(original)
    hb = huella_audio(resultado)
    audio_ok = bool(ha) and ha == hb
    if not audio_ok:
        fallos.append("el sonido no es el mismo")
    marca = "no medida"
    if args.zona:
        zona = tuple(int(v) for v in args.zona.split(","))
        foto_a = Path("/tmp/superponer_logo_ver_a.png")
        foto_b = Path("/tmp/superponer_logo_ver_b.png")
        fotograma(original, args.segundo, foto_a)
        fotograma(resultado, args.segundo, foto_b)
        na = len(pixeles_marca(foto_a, zona))
        nb = len(pixeles_marca(foto_b, zona))
        marca = f"puntos de marca {na} antes, {nb} después"
        if na >= 30 and nb > na * 0.4:
            fallos.append(f"la marca sigue visible ({nb} de {na} puntos)")
    print(f"original {a.get('ancho')}x{a.get('alto')} {a.get('duracion')} {a.get('fps')} fps")
    print(f"resultado {b.get('ancho')}x{b.get('alto')} {b.get('duracion')} {b.get('fps')} fps")
    print(f"audio {'IGUAL' if audio_ok else 'DISTINTO'} {ha}")
    print(marca)
    if fallos:
        print("PENDIENTE")
        for f in fallos:
            print(f"- {f}")
        return 1
    print("HECHO")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Superponer un logo sin retocar el resto.")
    sub = parser.add_subparsers(dest="orden", required=True)

    p = sub.add_parser("medir")
    p.add_argument("video")
    p.add_argument("--zona", required=True, help="x0,y0,x1,y1")
    p.add_argument("--segundo", type=float, default=10)
    p.add_argument("--foto", default="")
    p.set_defaults(func=cmd_medir)

    p = sub.add_parser("colocar")
    p.add_argument("video")
    p.add_argument("logo")
    p.add_argument("--zona", default="")
    p.add_argument("--circulo", default="", help="cx,cy,radio si la marca ya está medida")
    p.add_argument("--margen", type=float, default=7)
    p.add_argument("--segundo", type=float, default=10)
    p.set_defaults(func=cmd_colocar)

    p = sub.add_parser("aplicar")
    p.add_argument("video")
    p.add_argument("logo")
    p.add_argument("salida")
    p.add_argument("--zona", default="")
    p.add_argument("--circulo", default="")
    p.add_argument("--margen", type=float, default=7)
    p.add_argument("--segundo", type=float, default=10)
    p.add_argument("--crf", type=int, default=15)
    p.add_argument("--segundos", type=float, default=0)
    p.add_argument("--forzar", action="store_true")
    p.set_defaults(func=cmd_aplicar)

    p = sub.add_parser("verificar")
    p.add_argument("original")
    p.add_argument("resultado")
    p.add_argument("--zona", default="")
    p.add_argument("--segundo", type=float, default=10)
    p.set_defaults(func=cmd_verificar)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
