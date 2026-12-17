---
name: descargar-seguro
description: "Descargar e instalar desde la terminal de forma segura y verificable: fuente oficial, leer antes de ejecutar, huella verificada, versión fija y permisos mínimos. Usar al descargar herramientas o scripts."
---

# Descargar Seguro

Descargar e instalar desde la terminal de forma segura y verificable.

## Reglas

- Fuente oficial siempre: el repositorio o sitio del proyecto, nunca
  un espejo desconocido ni un enlace suelto.
- Nada de `curl ... | sh` ni pegar comandos sin leerlos. Primero se
  descarga el script, se lee qué hace y recién se ejecuta.
- Verificar la huella (SHA-256) contra la publicada por la fuente
  oficial antes de ejecutar o instalar. Si no coincide, se borra.
- Versión fija, no «la última» a ciegas: anotar qué versión entró y
  de dónde, para poder volver atrás.
- Gestores oficiales cuando existan (winget, apt, npm, pip) con el
  nombre exacto del paquete; revisar que no sea un paquete parecido
  con otro dueño.
- Permisos mínimos: sin administrador salvo que haga falta, y
  sabiendo para qué.
- Después de descargar, aplicar `revisar-archivos`: tipo real,
  antivirus y firma si es ejecutable.
- Si pide registrarse o pagar, avisar antes y recomendar con
  opciones (ver `antes-de-pagar`).
- Si un comando pide desactivar el antivirus, el firewall o la
  verificación de firma, frenar y avisar.
