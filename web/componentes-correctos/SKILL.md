---
name: componentes-correctos
description: "Usar bien una biblioteca de componentes (botones, tarjetas, diálogos, menús, descripciones flotantes): componente oficial antes que hecho a mano, un solo sistema y estados completos en claro y oscuro, PC y celular. Usar al construir interfaces con componentes."
---

# Componentes Correctos

Usar al construir interfaces con una biblioteca de componentes
(botones, tarjetas, diálogos, menús, descripciones flotantes).

## Reglas

- Preferir el componente oficial de la biblioteca antes que uno hecho a
  mano: el oficial ya resolvió foco, teclado, capas y accesibilidad.
- Un solo sistema de componentes por proyecto; no mezclar dos
  bibliotecas que hacen lo mismo.
- Personalizar con las variables del tema (colores, radios, sombras),
  no pisando estilos componente por componente.
- Cada componente interactivo: estado normal, al pasar por encima, con
  foco, deshabilitado y cargando, en claro y en oscuro.
- Las descripciones flotantes y paneles: flecha chica, centrada con su
  icono, con borde y como parte del mismo bloque, sin línea que la separe.
- En celular, agrupar acciones secundarias (editar, eliminar) en un menú
  de tres puntos y dejar visibles solo las acciones rápidas.

## Verificación

- Probar cada componente en todas las pantallas donde aparece, no solo
  en la primera, y en PC y celular antes de darlo por terminado.
