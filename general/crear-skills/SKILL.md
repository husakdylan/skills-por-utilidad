---
name: crear-skills
description: "Crear o mejorar una skill propia para agentes: nombre corto, descripción que dice cuándo usarla, reglas concretas con su porqué y prueba con un caso real. Usar cuando un procedimiento se repite y conviene guardarlo como skill."
---

# Crear skills

Una skill guarda un procedimiento que se repite, para no explicarlo
de cero cada vez. Si solo sirve una vez, no es skill: es una tarea.

## Antes de escribir

- Nombrá el problema en una frase: qué sale mal cuando el agente no
  tiene esta skill. Si no hay problema concreto, no la crees.
- Buscá si ya existe una skill parecida instalada o en un catálogo
  conocido. Duplicar confunde al agente; mejorar la existente suele
  ser mejor.
- Si la idea viene de una skill ajena sin licencia clara, escribí la
  tuya desde cero con tus palabras y tus reglas. Nunca copies ni
  traduzcas el texto original.

## Cómo escribirla

- Carpeta con guión medio y nombre corto y descriptivo, en el idioma
  de quien la va a usar.
- Encabezado con `name` y `description` entre comillas. La
  descripción dice qué hace y cuándo usarla: es lo que el agente lee
  para decidir si la carga.
- Reglas concretas y comprobables, cada una con su porqué en la
  misma línea. Nada de consejos vagos tipo «hacelo bien».
- Incluí los límites: qué no hacer, cuándo preguntar y cuándo frenar.
- Corta y al punto: una skill larga se carga entera y gasta tokens
  en cada uso. Lo que no cambia la conducta, afuera.

## Probarla

- Probala con un caso real o inventado parecido al problema original
  y mirá si el agente hace lo que la skill dice.
- Si el agente la ignora, casi siempre la descripción no dice bien
  cuándo usarla: arreglá eso antes de agregar más reglas.
- Anotá la licencia de la tuya y, si referencia trabajo ajeno, su
  crédito y fuente.
