---
name: copias-y-registro
description: "Copias de seguridad probadas restaurando y registro de acciones de quién hizo qué. Usar al cuidar datos y auditar una plataforma."
---

# Copias y Registro

Copias de seguridad que sirven y registro de quién hizo qué.

## Reglas

- Copia automática programada, fuera del mismo servidor o servicio
  que la base principal.
- Una copia no probada no es una copia: restaurar en un entorno de
  prueba y contar tablas y filas antes de darla por buena.
- Registro de acciones importantes: quién, qué, cuándo y sobre qué,
  sin guardar contraseñas ni tokens. Solo lo ve el administrador.
- Aviso si el sitio se cae: chequeo periódico y alerta a la persona
  dueña, no solo un registro que nadie mira.
- Antes de un cambio de esquema, copia fresca y migración que se
  pueda deshacer o corregir sin perder datos.
- Versión visible de la aplicación, para saber qué está corriendo en
  producción.
