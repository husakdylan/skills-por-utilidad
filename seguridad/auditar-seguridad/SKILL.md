---
name: auditar-seguridad
description: "Auditar la seguridad de un proyecto propio de punta a punta: login, permisos, secretos, archivos privados, límites y dependencias. Reportar lo que está bien y lo que falta por gravedad, y corregir por tandas. Usar antes de publicar o tras un cambio grande."
---

# Auditar Seguridad

Revisar todo junto, no pieza por pieza.

## Qué revisar

- Login y sesiones: contraseñas con hash fuerte, error genérico,
  límites de intentos, sesiones que vencen y se pueden cerrar,
  segundo factor para administradores.
- Permisos: cada acción verificada en el servidor según el rol, no
  solo escondida en la pantalla. Datos de una persona inaccesibles
  para otra cambiando un número en la dirección.
- Secretos: claves fuera del código y del repositorio, `.env` sin
  subir, nada secreto en variables públicas del navegador.
- Archivos privados: nunca con enlace público; se sirven solo a su
  dueño tras verificar permiso, con tipo y tamaño controlados.
- Entradas: todo lo que llega del usuario se valida en el servidor;
  textos que se muestran escapados, consultas sin pegar texto crudo.
- Límites: intentos, envíos y descargas con tope por persona y por
  tiempo, para que nadie sature ni pruebe contraseñas sin freno.
- Dependencias: versiones al día y sin fallas conocidas graves;
  actualizar o reemplazar lo que ya no se mantiene.
- Copias y registro: copia probada restaurando, registro de acciones
  importantes sin guardar contraseñas.

## Cómo reportar y corregir

- Separar lo que ya está bien de lo que falta; no inventar fallas
  para llenar la lista.
- Ordenar por gravedad real: primero lo que deja entrar a otro o
  expone datos, después lo demás.
- Corregir por tandas que el dueño elige, verificando cada tanda
  (tests, tipos, build) antes de seguir.
- Nunca bajar la seguridad para que algo funcione: si una protección
  molesta, se busca la forma correcta de convivir con ella.
- Cerrar con `probar-ataques`: la auditoría mira, el ataque confirma.
