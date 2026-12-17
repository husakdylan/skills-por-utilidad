#!/usr/bin/env python3
"""Motor liviano de edición de videos cortos verticales.

Solo necesita ffmpeg. Opcional: whisper para subtítulos automáticos.
Uso: python3 editar.py grabacion.mp4 [--subtitulos texto.srt]
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def correr(comando: list[str]) -> None:
    resultado = subprocess.run(comando, capture_output=True, text=True)
    if resultado.returncode != 0:
        print(resultado.stderr[-2000:], file=sys.stderr)
        sys.exit("ffmpeg falló; arriba está el error tal cual.")


def subtitulos_automaticos(video: Path) -> Path | None:
    """Genera un .srt con whisper si está instalado; si no, avisa y sigue."""
    if shutil.which("whisper") is None:
        print("Sin whisper: sigo sin subtítulos automáticos.")
        return None
    correr(
        [
            "whisper",
            str(video),
            "--model",
            "tiny",
            "--output_format",
            "srt",
            "--output_dir",
            str(video.parent),
        ]
    )
    srt = video.with_suffix(".srt")
    return srt if srt.exists() else None


def main() -> None:
    parser = argparse.ArgumentParser(description="Editar un video corto vertical.")
    parser.add_argument("video", type=Path)
    parser.add_argument("--subtitulos", type=Path, help="Archivo .srt para quemar.")
    parser.add_argument(
        "--sin-cortar-silencios", action="store_true", help="No cortar silencios."
    )
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("Falta ffmpeg. Instalalo y volvé a intentar.")
    if not args.video.exists():
        sys.exit(f"No existe {args.video}")

    srt = args.subtitulos or subtitulos_automaticos(args.video)
    salida = args.video.with_name(args.video.stem + "-corto.mp4")

    # Video: recorte centrado a vertical 1080x1920.
    filtros_video = "crop='min(iw,ih*9/16)':ih,scale=1080:1920"
    if srt:
        # Letra grande, pocas palabras, dentro de la zona segura.
        estilo = "FontSize=22,PrimaryColour=&HFFFFFF,Outline=2,MarginV=180"
        ruta = str(srt).replace("\\", "/").replace(":", "\\:")
        filtros_video += f",subtitles='{ruta}':force_style='{estilo}'"

    # Audio: cortar silencios largos y normalizar a -14 LUFS.
    filtros_audio = "loudnorm=I=-14:TP=-1.5:LRA=11"
    if not args.sin_cortar_silencios:
        silencio = (
            "silenceremove=start_periods=1:start_threshold=-45dB:"
            "stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB"
        )
        filtros_audio = f"{silencio},{filtros_audio}"

    correr(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(args.video),
            "-vf",
            filtros_video,
            "-af",
            filtros_audio,
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            str(salida),
        ]
    )
    print(f"Listo: {salida}")


if __name__ == "__main__":
    main()
