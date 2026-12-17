---
name: login-seguro
description: "Diseñar el ingreso a una página o aplicación preguntando primero si es cerrada o abierta, y según eso: registro, contraseñas temporales, sesiones, 2FA y límites de intentos. Usar al crear o revisar un login."
---

# Login Seguro

## Primero preguntar

Antes de diseñar el ingreso, preguntá:

> ¿La página o aplicación es **cerrada** (solo entra quien tiene
> cuenta creada por un administrador) o **abierta** (cualquiera se
> puede registrar)?

Recomendá según el caso: cerrada si es para un grupo conocido
(alumnos, equipo, clientes); abierta si busca público nuevo. No
sigas hasta que la persona elija.

## Si es cerrada

- Sin registro público: el administrador crea las cuentas.
- Contraseña temporal al crear o resetear, con cambio obligatorio en
  el primer ingreso. La temporal se muestra una sola vez.
- «¿Olvidaste tu contraseña?» avisa al administrador; no manda
  enlaces de reseteo a cualquiera.
- Todo lo de adentro exige sesión, también las APIs y los archivos.

## Si es abierta

- Registro con verificación de correo y límites contra cuentas
  falsas y spam.
- Recuperación de contraseña por correo, con enlace de un solo uso
  y vencimiento corto.
- Lo público se ve sin cuenta; lo personal, nunca.

## Siempre

- Contraseñas guardadas con hash fuerte, nunca en texto plano.
- Error de ingreso genérico: «correo o contraseña incorrectos», sin
  decir cuál de los dos falló.
- Límite de intentos por cuenta y por IP, sin bloquear para siempre
  a la persona real.
- Sesiones con vencimiento, cierre de sesión real y «cerrar en todos
  los dispositivos». Cambiar la contraseña o el rol cierra las demás
  sesiones.
- Verificación en dos pasos para administradores, con códigos de
  respaldo de un solo uso.
- Cookies de sesión seguras (`HttpOnly`, `Secure`, `SameSite`) y
  cabeceras de seguridad en producción.
