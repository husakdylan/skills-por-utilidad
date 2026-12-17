---
name: secretos-seguros
description: "Tratar claves y archivos privados como secretos: fuera del código y del repo, .env protegido y archivos privados nunca con enlace público. Usar al manejar claves, tokens o archivos privados."
---

# Secretos Seguros

Claves y archivos privados tratados como lo que son: secretos.

## Reglas

- Ninguna clave en el código ni en el repositorio. Van en variables
  de entorno del servidor; el repo solo lleva `.env.example` sin
  valores reales.
- `.gitignore` cubre `.env` y variantes antes del primer commit.
- Las claves que el navegador puede ver no son secretas: nada
  sensible con prefijos públicos tipo `NEXT_PUBLIC_`.
- Archivos privados (PDFs, entregas, documentos) en almacenamiento
  privado, servidos solo a quien tiene permiso. Nunca enlace
  público adivinable.
- Subidas validadas en el servidor: tipo real de archivo, tamaño
  máximo y dueño. El nombre que trae el archivo no se confía.
- Si una clave se filtró, se rota: cambiarla y revocar la vieja.
  Borrarla del repo no alcanza.
- Cuentas de demostración con contraseña conocida van limitadas y
  se borran o se les cambia la clave antes de abrir a gente real.
- Dependencias y secretos revisados en CI: auditoría de paquetes y
  escaneo de claves filtradas.
