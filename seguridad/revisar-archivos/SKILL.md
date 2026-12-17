---
name: revisar-archivos
description: "Verificar que un archivo que vino de otro lado sea lo que dice ser y no traiga virus ni cosas raras, sin ejecutarlo para probar. Usar antes de abrir, ejecutar o subir archivos externos."
---

# Revisar Archivos

Antes de abrir, ejecutar o subir un archivo que vino de otro lado,
verificar que sea lo que dice ser y que no traiga nada raro.

## Reglas

- Nunca ejecutar para «probar». Primero se revisa, después se decide.
- Origen primero: ¿de dónde salió? Fuente oficial o persona conocida
  no es lo mismo que un enlace suelto. Si el origen no cierra, no se
  abre.
- Tipo real contra extensión: un «PDF» o una «foto» que por dentro es
  un ejecutable es señal de alarma. Revisar el tipo verdadero del
  archivo, no solo el nombre.
- Doble extensión (`factura.pdf.exe`), nombres con espacios raros o
  caracteres que esconden la extensión: no abrir.
- Huella (hash) contra la publicada por la fuente oficial cuando
  exista; si no coincide, no se usa.
- Antivirus actualizado sobre el archivo y, si es un programa, firma
  digital del editor. Sin firma, avisar antes de ejecutar.
- Archivos comprimidos: listar el contenido antes de extraer, y
  revisar que no escriba fuera de su carpeta ni traiga ejecutables
  escondidos entre documentos.
- Documentos con macros, scripts o enlaces que piden descargar otra
  cosa: tratar como sospechosos hasta demostrar lo contrario.
- En una plataforma: validar en el servidor tipo real, tamaño y
  dueño al subir (ver `secretos-seguros`), y servir privado.
- Si algo da sospechoso, se frena y se avisa en simple qué se
  encontró. No se «prueba igual» ni se sube a otro lado para ver.
