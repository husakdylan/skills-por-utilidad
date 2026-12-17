---
name: publicar-windows
description: "Entregar una aplicación de Windows que cualquiera pueda bajar y abrir: compilación, instalador, firma, SmartScreen y actualizaciones. Usar al publicar o distribuir un .exe."
---

# Publicar en Windows

Entregar una aplicación de Windows que cualquiera pueda bajar y abrir
sin miedo ni vueltas.

## Reglas

- Compilá en Windows real o en CI de Windows, nunca des por bueno un
  ejecutable compilado en otro sistema sin probarlo en Windows.
- Un solo archivo o instalador simple. Nada de pedir que instalen
  runtimes a mano si se puede empaquetar.
- Sin firma digital, SmartScreen va a advertir «editor desconocido».
  Avisalo en la página de descarga con el paso exacto para seguir
  («Más información» → «Ejecutar de todas formas»), sin esconderlo.
- Versión visible dentro de la app y en el nombre del archivo.
- Actualizaciones: avisar adentro de la app y descargar de la fuente
  oficial; nunca reemplazar el ejecutable en silencio.
- Probá en una PC limpia o máquina virtual: sin herramientas de
  desarrollo, con poca RAM y con Windows 10 si prometés soportarlo.
- El paquete no lleva claves, archivos de configuración personales ni
  rutas de tu computadora. Revisá el contenido antes de publicar.
- Publicar es con OK de la persona dueña: mostrá qué versión sale y
  qué cambió, en simple, antes de subirla.
