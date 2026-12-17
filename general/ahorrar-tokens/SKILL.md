---
name: ahorrar-tokens
description: "Trabajar bien gastando menos contexto: cargar solo lo necesario, leer la parte que hace falta y responder breve, sin recortar verificación ni seguridad. Usar siempre que el contexto importa."
---

# Ahorrar Tokens

Trabajar bien gastando menos contexto: leer solo lo necesario y
responder solo lo que importa.

## Reglas

- Cargá solo las skills de la utilidad del proyecto (ver la skill
  principal `empezar`), no todas.
- Antes de leer un archivo entero, buscá la parte que hace falta
  (`grep`, rangos de líneas) y leé eso.
- No releas lo que ya está en contexto ni repitas en la respuesta lo
  que la persona ya vio.
- Salidas de comandos cortas: filtrá, contá o resumí antes de
  mostrar. Nada de volcar registros enteros.
- Cambios chicos y puntuales en vez de reescribir archivos enteros.
- Respuestas breves por defecto: resultado primero, detalle solo si
  cambia una decisión. Sin preámbulos ni cierres de relleno.
- Una pregunta bien hecha ahorra tres idas y vueltas: opciones con
  recomendación, como en `preguntar-antes`.
- Lo que se repite entre sesiones va a un archivo corto de contexto
  del proyecto, no se vuelve a explicar en cada chat.
- Ahorrar no es recortar calidad: verificación, seguridad y lo que la
  persona pidió no se saltean por ahorrar.
