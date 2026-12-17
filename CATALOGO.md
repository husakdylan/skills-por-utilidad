# Catálogo de skills externas

Skills de otros autores, organizadas por utilidad, con su fuente oficial
y el comando para instalarlas. Las que tienen licencia MIT también están
copiadas en este repo, con crédito; las demás solo se referencian.

## Web

- `frontend-design` — diseño visual con identidad propia, sin plantillas.
  Fuente: https://github.com/anthropics/skills
  Instalar: `npx skills add anthropics/skills`
- `web-design-guidelines` — revisión de interfaces contra guías de diseño.
  Fuente: https://github.com/vercel-labs/agent-skills
  Instalar: `npx skills add vercel-labs/agent-skills`
- `vercel-react-best-practices` — rendimiento y patrones de React/Next.js.
  Fuente: https://github.com/vercel-labs/agent-skills
- `vercel-composition-patterns` — composición de componentes React.
  Fuente: https://github.com/vercel-labs/agent-skills
- `shadcn` — componentes shadcn/ui.
  Fuente: https://github.com/shadcn-ui/ui
- Colección `bergside/awesome-design-skills` (MIT) — 67 sistemas de diseño listos para usar (minimal, brutalism, glassmorphism, retro y más).
  Fuente: https://github.com/bergside/awesome-design-skills
  Instalar uno: `npx typeui.sh pull <nombre>`
- `web-design-engineer` de `ConardLi/garden-skills` (MIT) — diseño front-end con recetas de estilo.
  Fuente: https://github.com/ConardLi/garden-skills
  Instalar: `npx skills add ConardLi/garden-skills`

## General

Colección de Matt Pocock (MIT): https://github.com/mattpocock/skills
Instalar todo: `npx skills add mattpocock/skills`

Copiadas en `general/externas/mattpocock/`, con su licencia:

- `grill-me` — el agente pregunta hasta entender qué querés, antes de codear.
- `tdd` — tests primero, ciclo rojo-verde-refactor.
- `diagnosing-bugs` — depurar con un método, paso a paso.
- `code-review` — revisión del código en dos ejes: estándares y spec.

- `ponytail` de DietrichGebert (MIT) — escribir solo el código que la
  tarea necesita; auditoría y revisión incluidas. Copiada en
  `general/externas/ponytail/`.
  Fuente: https://github.com/DietrichGebert/ponytail

Otras colecciones generales, solo como referencia:

- `VoltAgent/claude-code-skills` (MIT) — lista curada de más de 1000 skills oficiales y de la comunidad.
  Fuente: https://github.com/VoltAgent/claude-code-skills
- `TerminalSkills/skills` (Apache-2.0) — biblioteca de skills sueltas: PDF, Excel, seguridad, CI/CD y más.
  Fuente: https://github.com/TerminalSkills/skills
  Instalar una: `npx terminal-skills install <nombre>`
- `Graphify-Labs/graphify` (Apache-2.0) — convierte un proyecto en un
  mapa de cómo se conecta todo, para que el agente entienda el código
  sin leerlo entero. Es una herramienta con skill: necesita Python y
  se instala aparte, gratis sin tarjeta según su README.
  Fuente: https://github.com/Graphify-Labs/graphify
  Instalar: `uv tool install graphifyy` y después `graphify install`

## Aplicaciones

Todavía sin referencias externas; las skills propias están en `aplicaciones/`.

## Edición

- [Melvynx/video-agent-skills](https://github.com/Melvynx/video-agent-skills) — pack completo para guionar, editar y publicar Shorts, Reels, TikTok y YouTube, con motor propio (MIT). `npx skills add Melvynx/video-agent-skills`
- De `ConardLi/garden-skills` (MIT): `motion-showreel` (video corto generado por código), `web-video-presentation` (presentaciones web grabables como video), `gpt-image-2` (imágenes), `figure-studio` (diagramas) y `sound-studio` (sonido).
  Fuente: https://github.com/ConardLi/garden-skills

## Legal

- Plugin `legal` de Anthropic (Apache-2.0) — revisar contratos,
  clasificar NDAs, cumplimiento y riesgo.
  Fuente: https://github.com/anthropics/knowledge-work-plugins
- `anthropics/claude-for-legal` (Apache-2.0) — suite por área:
  comercial, privacidad, laboral, propiedad intelectual y más.
  Todo borrador para revisión de un abogado, no asesoramiento legal.
  Fuente: https://github.com/anthropics/claude-for-legal
