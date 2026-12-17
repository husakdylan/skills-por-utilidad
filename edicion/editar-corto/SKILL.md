---
name: editar-corto
description: "Pasar de una grabación cruda a un video corto vertical terminado (Short, Reel o TikTok) con un motor liviano en Python + ffmpeg: recorte vertical, corte de silencios, audio parejo y subtítulos. Usar al editar videos cortos."
---

# Editar Corto

Pasar de una grabación cruda a un video corto vertical terminado (Short, Reel o TikTok), con un motor chico: un script en Python que usa solo ffmpeg. Sin navegador, sin servidor, sin suscripción.

## Antes de editar

- Preguntá para qué plataforma es y si el video ya es vertical o hay que recortarlo.
- El gancho va en los primeros dos segundos: si la grabación arranca lenta, proponé empezar por la frase fuerte.
- No publiques nada sin el OK de la persona. Editar y publicar son dos pasos distintos.

## El motor

`scripts/editar.py` hace, en una sola pasada de ffmpeg:

1. Recorta y escala a 1080×1920 (vertical), centrado.
2. Corta los silencios largos (más de 0,4 s) sin comerse las palabras.
3. Normaliza el audio a -14 LUFS, el volumen que usan las plataformas.
4. Quema subtítulos si hay un archivo `.srt`; si está instalado whisper, los genera solo.

Uso:

```bash
python3 scripts/editar.py grabacion.mp4
python3 scripts/editar.py grabacion.mp4 --subtitulos texto.srt
python3 scripts/editar.py grabacion.mp4 --sin-cortar-silencios
```

Sale `grabacion-corto.mp4` al lado del original. El original nunca se toca.

Requisitos: ffmpeg instalado. Opcional: whisper (`pip install openai-whisper`) para subtítulos automáticos; la primera vez descarga un modelo chico.

## Reglas

- Verificá el resultado mirándolo (o pidiendo que lo miren): que no se corte ninguna palabra, que los subtítulos no tapen la cara y que el texto quede dentro de la zona segura de la plataforma (lejos de los bordes y de los botones de la derecha).
- Subtítulos cortos: pocas palabras por línea, letra grande, contraste fuerte.
- Si algo falla, mostrá el error de ffmpeg tal cual y explicá en simple qué falta; no reintentes a ciegas.
- No agregues música con derechos ni efectos sin pedirlo.
- Una cosa por vez: primero el corte limpio, después los adornos que la persona elija.
