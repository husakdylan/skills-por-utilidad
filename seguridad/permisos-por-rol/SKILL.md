---
name: permisos-por-rol
description: "Cada rol ve y hace solo lo suyo, verificado en el servidor y nunca solo escondiendo botones. Usar en plataformas con roles como admin, profesor y estudiante."
---

# Permisos por Rol

Cada rol ve y hace solo lo suyo, verificado en el servidor.

## Reglas

- Esconder un botón no es un permiso. Cada página, acción y API
  verifica sesión, rol y que el dato sea de esa persona, en el
  servidor, en cada pedido.
- Permisos por acción concreta (`usuarios:administrar`,
  `cursos:crear`), no «es admin, pasa todo» repartido por el código.
- Lo que no está publicado o no le corresponde, para ese rol no
  existe: mismo error que si no existiera.
- Cada rol ve solo sus pendientes y sus datos; ni el resumen de otro
  rol ni preguntas de ayuda que no sean de su rol.
- Cambiar un rol cierra las sesiones de esa cuenta.
- Nadie se quita su propio rol de administrador ni se desactiva a sí
  mismo; dar rol de administrador pide confirmación extra.
- Tests de permisos: por cada rol, qué puede y qué no puede, contra
  el servidor real. Corren antes de publicar.
- Vista previa «como otro rol» solo lectura: no guarda nada a nombre
  de nadie.
