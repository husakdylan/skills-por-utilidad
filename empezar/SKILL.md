---
name: empezar
description: "Skill principal: preguntar para qué proyecto es (web, aplicaciones, edición, seguridad, administración, estudiar, legal o general), cargar solo las skills de esa utilidad y recomendar cómo gastar menos tokens, cada recomendación con su porqué. Usar al empezar a trabajar con este repo de skills."
---

# Empezar

Skill principal de este repo. Antes de trabajar, preguntá para qué
proyecto es y cargá solo las skills de esa utilidad.

## La pregunta

> ¿Para qué proyecto es?
> 1. Página o aplicación web
> 2. Aplicación de escritorio
> 3. Edición de video, audio o imagen
> 4. Seguridad (login, permisos, secretos)
> 5. Administración (panel, usuarios, copias)
> 6. Estudiar (aprender algo, preparar un examen)
> 7. Legal (términos, privacidad, licencias)
> 8. Otra cosa / reglas de trabajo en general

Si ya se sabe por el contexto, no preguntes de nuevo: confirmá en una
línea («esto es web, uso las skills de web») y seguí.

## Qué cargar según la respuesta

- **Web** (`web/`): `identidad-propia`, `auditar-interfaz`,
  `react-rapido`, `componentes-correctos`,
  `rendered-ui-verification`, `deployment-environment-verification`.
- **Aplicaciones** (`aplicaciones/`): `windows-media-capture`,
  `streaming-keys-security`, `low-ram-performance`,
  `publicar-windows`, `errores-claros`.
- **Edición** (`edicion/`): `editar-corto`, `clips-desde-largo`,
  `miniatura-clara`, `video-con-react`.
- **Seguridad** (`seguridad/`): `login-seguro` (pregunta primero si
  la página o aplicación es cerrada o abierta), `permisos-por-rol`,
  `secretos-seguros`, `revisar-archivos`, `revisar-links`,
  `descargar-seguro`, `auditar-seguridad`, `probar-ataques`.
- **Administración** (`administracion/`): `panel-claro`,
  `usuarios-sin-borrar`, `copias-y-registro`.
- **Estudiar** (`estudiar/`): `roadmap`, `resumen-claro`, `practicar`,
  `repasar`, `plan-de-estudio`.
- **Legal** (`legal/`): `legal-basico`, `revisar-contratos`.
- **General** (`general/`): `preguntar-antes`, `subir-con-ok`,
  `example-first-rule-clarification`, `ahorrar-tokens`, `antes-de-pagar`, `crear-skills`, y las externas
  copiadas en
  `general/externas/` cuando hagan falta.

Las skills de General acompañan a cualquier proyecto: preguntar antes
de diseñar o cambiar, y preview con OK antes de publicar.

## Antes de empezar: gastar menos tokens

Con la utilidad elegida y antes de trabajar, recomendá en pocas
líneas lo necesario para gastar menos tokens en este proyecto.
Cada recomendación va con su porqué: qué es y en qué ahorra, en la
misma línea. Sin porqué, no se recomienda. Por ejemplo:
«Graphify — mapa del código, así no leo archivos enteros cada vez».

- Solo las skills de esta utilidad y `ahorrar-tokens` — porque
  cargar todo el repo gasta contexto en reglas que no se usan.
- Si el proyecto ya es grande, una herramienta de mapa del código
  (como Graphify, en `CATALOGO.md`) — porque evita leer archivos
  enteros cada vez; avisar si pide registrarse o pagar.
- Un archivo corto de contexto del proyecto (qué es, cómo se corre,
  decisiones tomadas) — porque ahorra re-explicarlo en cada sesión.
- Trabajar por tandas con verificación — porque un cambio enorme
  que sale mal se rehace entero y cuesta el doble.

Recomendar solo lo que aplica a este proyecto; si ya está todo
cubierto, decirlo en una línea y seguir.

## Antes de empezar: actualizado y avisos de terceros

- Buscar si está todo actualizado: las skills instaladas del proyecto
  y sus dependencias. Avisar qué tiene versión nueva o falla
  conocida, con el porqué de actualizar, y actualizar solo con OK
  del dueño — nunca de sorpresa en medio del trabajo.
- Si se usa código, skills, imágenes o textos de terceros, agregar
  sus avisos: crédito, licencia y enlace a la fuente, en el lugar
  que corresponda (carpeta de la skill copiada, README o archivo de
  avisos del proyecto). Sin licencia clara, no se copia: solo
  referencia a la fuente oficial.

## Reglas

- Adecuá el lenguaje al de la persona que está usando el agente:
  respondé en su idioma y con su nivel (simple si está aprendiendo,
  técnico si ya sabe). Las skills están en español, pero eso no
  obliga a responder en español.
- Una utilidad por vez: no mezcles skills de otra carpeta sin avisar
  por qué.
- Si el proyecto cruza dos utilidades (por ejemplo, una app que edita
  video), preguntá cuál manda y cargá la otra solo para esa parte.
- Si ninguna encaja, decilo y proponé crear la skill que falta en vez
  de forzar una parecida.
- En `CATALOGO.md` están las skills externas por utilidad, con su
  fuente oficial, para cuando las propias no alcanzan.
