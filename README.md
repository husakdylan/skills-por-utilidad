# Skills por utilidad

## In English

Agent skills organized by use: web, apps, editing, security, admin,
studying, legal, and general. Install them from your terminal:

```bash
npx skills add husakdylan/skills-por-utilidad
```

Start with `empezar/` ("get started"): it asks what kind of project
you are working on, loads only the skills for that use, and before
starting it recommends how to spend fewer tokens on that project,
each recommendation with its reason. The agent adapts its language
to the person using it: it replies in your language and at your
level, even though the skills themselves are written in Spanish.
Third-party skills are listed in `CATALOGO.md` with their official
source; MIT-licensed ones may also be copied into this repo, always
with credit and their license. MIT license overall.

Skills para agentes de código, organizadas por el tipo de trabajo.
Cada skill es una carpeta con un `SKILL.md`.

## Instalar desde la terminal

```bash
npx skills add husakdylan/skills-por-utilidad
```

El instalador te deja elegir cuáles y para qué agente. Opciones útiles:

- `--list` — ver qué skills trae, sin instalar nada.
- `--skill roadmap` — instalar solo esa.
- `-g` — instalar para todos tus proyectos, no solo el actual.

También podés copiar cualquier carpeta a mano a `.agents/skills/` o a
la carpeta de skills de tu agente.

**Empezá por `empezar/`**: es la skill principal. Pregunta para qué
proyecto es (web, aplicaciones, edición, seguridad, administración, estudiar, legal o
general), carga solo las skills de esa utilidad y, antes de trabajar,
recomienda lo necesario para gastar menos tokens en ese proyecto,
cada recomendación con su porqué. El agente adecúa el lenguaje al de
la persona que lo usa: responde en su idioma y con su nivel, aunque
las skills estén escritas en español.

## Web — páginas y aplicaciones web

- `rendered-ui-verification` — verificar arreglos visuales en todas las
  instancias y contextos (claro/oscuro, PC/mobile) y que producción
  coincida con el preview aprobado.
- `deployment-environment-verification` — confirmar que local, preview
  y producción apuntan a la base y al proyecto correctos antes de probar.
- `identidad-propia` — páginas con identidad propia, sin plantilla.
- `auditar-interfaz` — auditar accesibilidad, claridad y responsive.
- `react-rapido` — React/Next.js rápido y simple, medido.
- `componentes-correctos` — usar bien una biblioteca de componentes.

Skills externas que uso en proyectos web, desde su fuente oficial:
`frontend-design` (anthropics/skills), `web-design-guidelines`,
`vercel-react-best-practices` y `vercel-composition-patterns`
(vercel-labs/agent-skills) y `shadcn` (shadcn/ui).

## Aplicaciones — apps de escritorio

- `windows-media-capture` — captura y codificación por hardware en
  Windows, con los frames en la GPU y el código inseguro aislado.
- `streaming-keys-security` — claves de transmisión tratadas como
  contraseñas: cifradas localmente y con reconexión por destino.
- `low-ram-performance` — presupuesto de memoria medido y buffers
  compartidos para PCs con poca RAM.
- `publicar-windows` — entregar un `.exe` que cualquiera pueda abrir.
- `errores-claros` — errores en simple: qué pasó y qué hacer.

## Edición — video, audio e imagen

- `editar-corto` — grabación cruda a Short/Reel/TikTok con motor liviano (Python + ffmpeg).
- `clips-desde-largo` — cortos que se entienden solos, desde un video largo.
- `miniatura-clara` — portada que se entiende en chico.

## Seguridad — login, permisos y secretos

- `login-seguro` — primero preguntar si la página o aplicación es
  cerrada o abierta, y diseñar el ingreso según eso.
- `permisos-por-rol` — cada rol ve solo lo suyo, verificado en el servidor.
- `secretos-seguros` — claves fuera del código y archivos privados.
- `revisar-archivos` — verificar que un archivo no traiga virus ni cosas raras.
- `revisar-links` — verificar que un enlace sea el sitio verdadero.
- `descargar-seguro` — descargar de la terminal seguro y verificable.
- `auditar-seguridad` — revisar todo junto y corregir por tandas.
- `probar-ataques` — intentar hackear lo propio, arreglar y re-probar.

## Administración — panel, usuarios y copias

- `panel-claro` — resumen con pendientes importantes y tarjetas cortas.
- `usuarios-sin-borrar` — cuentas que se desactivan, no se borran.
- `copias-y-registro` — copias probadas restaurando y registro de acciones.

## Estudiar — aprender y preparar exámenes

- `roadmap` — el camino por etapas para aprender algo nuevo.
- `resumen-claro` — resumir en simple sin inventar.
- `practicar` — ejercicios de a uno con corrección explicada.
- `repasar` — tarjetas con repaso espaciado.
- `plan-de-estudio` — repartir temas según fecha y tiempo real.

## Legal — términos, privacidad y licencias

- `legal-basico` — lo legal básico de un proyecto, en simple y sin inventar.

## General — reglas de trabajo

- `example-first-rule-clarification` — confirmar a qué se refiere un pedido
  ambiguo con un ejemplo concreto antes de ofrecer opciones o implementar.
- `preguntar-antes` — preguntas con recomendación antes de diseñar o cambiar.
- `subir-con-ok` — preview y aprobación antes de publicar.
- `ahorrar-tokens` — leer solo lo necesario y responder lo que importa.
- `antes-de-pagar` — avisar si pide registro o pago y recomendar con opciones.

Externas copiadas con crédito en `general/externas/`: Matt Pocock y
Ponytail. Referencia externa: [mattpocock/skills](https://github.com/mattpocock/skills),
colección de skills de ingeniería y productividad (MIT), instalable con
`npx skills add mattpocock/skills`.

## Catálogo externo

En `CATALOGO.md` están las skills de otros autores por utilidad, con su
fuente oficial y comando de instalación. Las de licencia MIT también
pueden estar copiadas en el repo, siempre con crédito y su licencia.

## Licencia

MIT. Las skills copiadas de otros autores conservan su licencia original,
que va en su carpeta.
