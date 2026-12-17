---
name: probar-ataques
description: "Intentar hackear el proyecto propio como lo haría un atacante, con permiso y en entorno de prueba, para encontrar fallas, arreglarlas y volver a probar. Usar tras auditar-seguridad o antes de publicar."
---

# Probar Ataques

Atacar lo propio para arreglarlo antes que otro lo encuentre.

## Límites, siempre

- Solo proyecto propio o con permiso explícito del dueño. Nunca
  sitios, cuentas ni datos de terceros.
- En local o vista previa, con cuentas y datos de prueba. Nada de
  probar contra producción con usuarios reales.
- Sin herramientas de ataque masivo ni saturar servicios: son
  pruebas puntuales y controladas, una por vez.
- Lo que se encuentra se usa para arreglar, no se comparte como
  receta contra otros.

## Intentos típicos

- Entrar sin sesión a páginas internas, y con sesión de un rol bajo
  a páginas de administrador o de otro rol.
- Cambiar el identificador de un registro en la dirección o el
  pedido para ver, editar o borrar el de otra persona.
- Repetir un envío (doble clic, reenviar el pedido) para duplicar
  una acción que debería pasar una sola vez.
- Subir un archivo disfrazado: otra extensión, tipo falso, tamaño
  enorme, nombre con rutas raras.
- Textos que rompen: comillas, etiquetas HTML, emojis, textos
  larguísimos y campos vacíos en cada formulario.
- Saltear límites: muchos intentos de login seguidos, códigos de
  verificación repetidos, enlaces de recuperación reusados.
- Pedir datos de más: respuestas del servidor que traen campos que
  la pantalla no muestra (correos, hashes, claves internas).

## Por cada falla

1. Anotar cómo se reprodujo, en pasos que cualquiera pueda repetir.
2. Arreglar la causa en el servidor, no esconder el síntoma.
3. Repetir el mismo ataque y confirmar que ya no pasa.
4. Dejar un test que lo cubra, para que no vuelva en un cambio
   futuro.
5. Si la falla pudo exponer datos reales, avisar al dueño de
   inmediato y rotar las claves afectadas.
