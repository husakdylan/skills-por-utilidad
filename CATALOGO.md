# Catálogo de skills externas

Skills de otros autores, organizadas por utilidad, con su fuente oficial
y, cuando consta, el comando para instalarlas. Solo algunas están copiadas
en este repo con crédito y su licencia; el resto son referencias a la fuente
oficial, también cuando la licencia permitiría copiarlas, para no quedar
con una versión vieja.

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
- `design-taste-frontend` (MIT) — dirección de arte anti-plantilla,
  de las más instaladas en diseño.
  Fuente: https://github.com/Leonxlnx/taste-skill
  Instalar: `npx skills add Leonxlnx/taste-skill`
- `emil-design-eng` (MIT) — animación y pulido de interfaz.
  Fuente: https://github.com/emilkowalski/skills
  Instalar: `npx skills add emilkowalski/skills`
- `ui-ux-pro-max` (MIT) — generador de sistema de diseño UI/UX.
  Fuente: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
  Instalar: `npx skills add nextlevelbuilder/ui-ux-pro-max-skill`
- `impeccable` (Apache-2.0) — crítica y pulido de diseño.
  Fuente: https://github.com/pbakaus/impeccable
  Instalar: `npx skills add pbakaus/impeccable`
- `webapp-testing` de Anthropic (Apache-2.0 por skill) — probar la
  web renderizada con Playwright.
  Fuente: https://github.com/anthropics/skills
  Instalar: `npx skills add anthropics/skills --skill webapp-testing`


## Aplicaciones

- `rust-best-practices` de Apollo (MIT) — buenas prácticas de Rust,
  la más instalada del nicho.
  Fuente: https://github.com/apollographql/skills
  Instalar: `npx skills add apollographql/skills@rust-best-practices`
- BeautifulRust (MIT) — escribir, revisar y portar Rust idiomático.
  Fuente: https://github.com/morganlinton/BeautifulRust
  Instalar: `npx skills add morganlinton/BeautifulRust`
- `desktop-apps` (MIT) — aplicaciones de escritorio con Electron/Tauri.
  Fuente: https://github.com/miles990/claude-software-skills
  Instalar: `npx skills add miles990/claude-software-skills --skill desktop-apps`
- `tauri-desktop` (MIT) — aplicaciones Tauri 2.0, comunicación con el
  sistema y actualizaciones.
  Fuente: https://github.com/travisjneuman/.claude


## Edición

- [Melvynx/video-agent-skills](https://github.com/Melvynx/video-agent-skills) — pack completo para guionar, editar y publicar Shorts, Reels, TikTok y YouTube, con motor propio (MIT). `npx skills add Melvynx/video-agent-skills`
- De `ConardLi/garden-skills` (MIT): `motion-showreel` (video corto generado por código), `web-video-presentation` (presentaciones web grabables como video), `gpt-image-2` (imágenes), `figure-studio` (diagramas) y `sound-studio` (sonido).
  Fuente: https://github.com/ConardLi/garden-skills
- `hyperframes` de HeyGen (Apache-2.0) — crear y editar video
  escribiendo HTML y renderizar MP4. Local gratis; su Studio pide
  cuenta y tiene plan pago opcional.
  Fuente: https://github.com/heygen-com/hyperframes
  Instalar: `npx skills add heygen-com/hyperframes --skill hyperframes`
- `remotion-best-practices` — video con React, skills oficiales de
  Remotion. Sin licencia clara en el repo: solo referencia. Remotion
  cobra licencia a empresas de 4 o más personas.
  Versión propia en este repo: `edicion/video-con-react`.
  Fuente: https://github.com/remotion-dev/skills
  Instalar: `npx skills add remotion-dev/skills`
- `ffmpeg-skill` (MIT) — editor de video local con ffmpeg: cortes,
  subtítulos, volumen y exportaciones. Sin cuenta ni clave.
  Fuente: https://github.com/kajisho5/ffmpeg-skill
  Instalar: `npx ffmpeg-skill`


## Seguridad

- `security-audit` de Cloudflare (MIT) — auditoría de código por fases
  con hallazgos verificados por un segundo agente. Una auditoría
  completa gasta bastantes tokens del modelo.
  Fuente: https://github.com/cloudflare/security-audit-skill
  Instalar: `npx skills add cloudflare/security-audit-skill --skill security-audit`
- Skills de Trail of Bits (CC BY-SA 4.0) — auditoría de código,
  contratos y cadena de suministro, de una firma de seguridad.
  Fuente: https://github.com/trailofbits/skills
  Instalar: `/plugin marketplace add trailofbits/skills`
- `reverse-skill` (MIT) — pentesting autorizado e ingeniería inversa.
  Solo sobre sistemas propios o con permiso explícito.
  Fuente: https://github.com/zhaoxuya520/reverse-skill
  Instalar: `npx skills add zhaoxuya520/reverse-skill`
- `Claude-BugHunter` (código MIT, contenido CC BY 4.0) — bug hunting
  autorizado con patrones de reportes reales. Solo con permiso.
  Fuente: https://github.com/elementalsouls/Claude-BugHunter
  Instalar: `/plugin marketplace add elementalsouls/Claude-BugHunter`


## Administración

- `supabase-postgres-best-practices` (MIT) — rendimiento, esquema,
  índices y seguridad por filas en Postgres/Supabase. El servicio
  pide registro, con plan gratis.
  Fuente: https://github.com/supabase/agent-skills
  Instalar: `npx skills add supabase/agent-skills --skill supabase-postgres-best-practices`
- `prisma-database-setup` (MIT) — configurar Prisma ORM y consultas
  correctas.
  Fuente: https://github.com/prisma/skills
  Instalar: `npx skills add prisma/skills --skill prisma-database-setup`
- `neon-postgres` (Apache-2.0) — Postgres serverless: conexiones,
  migraciones y ramas. El servicio pide registro, con plan gratis.
  Fuente: https://github.com/neondatabase/agent-skills
  Instalar: `npx skills add neondatabase/agent-skills --skill neon-postgres`


## Estudiar

- `teach` de Matt Pocock (MIT) — la skill de estudio más instalada;
  viene en su colección, referenciada en General.
  Fuente: https://github.com/mattpocock/skills
- `tutor-skills` (MIT) — convierte PDFs y apuntes en un entorno de
  estudio con notas, preguntas y seguimiento.
  Fuente: https://github.com/bevibing/tutor-skills
  Instalar: `npx skills add bevibing/tutor-skills`
- `study-flashcards` de Microsoft (MIT) — apuntes a tarjetas y quiz
  con repetición espaciada.
  Fuente: https://github.com/microsoft/cat-agent-skills
  Instalar: `npx skills add microsoft/cat-agent-skills --skill study-flashcards`


## Legal

- Plugin `legal` de Anthropic (Apache-2.0) — revisar contratos,
  clasificar NDAs, cumplimiento y riesgo.
  Fuente: https://github.com/anthropics/knowledge-work-plugins
- `anthropics/claude-for-legal` (Apache-2.0) — suite por área:
  comercial, privacidad, laboral, propiedad intelectual y más.
  Todo borrador para revisión de un abogado, no asesoramiento legal.
  Fuente: https://github.com/anthropics/claude-for-legal
- `contract-review` (MIT) — revisión de contratos con detección de
  riesgos y comparación con el mercado.
  Fuente: https://github.com/evolsb/claude-legal-skill
- `contract-and-proposal-writer` (MIT) — contratos freelance,
  propuestas, NDA y acuerdos por jurisdicción.
  Fuente: https://github.com/alirezarezvani/claude-skills
  Instalar: `npx skills add alirezarezvani/claude-skills --skill contract-and-proposal-writer`
- Catálogo Lawve (lista CC BY-NC-ND 4.0) — 276 skills legales
  curadas por abogados; cada una con su propia licencia.
  Fuente: https://github.com/lawve-ai/awesome-legal-skills
  Instalar: `npx skills add lawve-ai/awesome-legal-skills`
- No recomendada: `ai-legal-claude` — es de las más estrelladas en
  legal, pero no tiene licencia clara y su instalación usa un script
  remoto. Queda solo nombrada como aviso, sin comando de instalación.
  Fuente: https://github.com/zubair-trabzada/ai-legal-claude
  Versión propia en este repo: `legal/revisar-contratos`.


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
- Superpowers de obra (MIT) — flujo completo: diseño aprobado, plan
  en tareas chicas, tests primero y revisión.
  Fuente: https://github.com/obra/superpowers
  Instalar una: `npx skills add obra/superpowers --skill brainstorming`
- `find-skills` de Vercel (MIT) — busca skills en el índice skills.sh
  y ofrece el comando de instalación; la más instalada de todas.
  Fuente: https://github.com/vercel-labs/skills
  Instalar: `npx skills add vercel-labs/skills --skill find-skills`
- `spec-driven-development` de Addy Osmani (MIT) — spec, plan, tareas
  e implementación con revisión por fase.
  Fuente: https://github.com/addyosmani/agent-skills
  Instalar: `npx skills add addyosmani/agent-skills --skill spec-driven-development`
- `skill-creator` de Anthropic — crear y mejorar skills propias.
  Revisar la licencia de su carpeta antes de copiarla.
  Fuente: https://github.com/anthropics/skills
  Instalar: `npx skills add anthropics/skills --skill skill-creator`
  Versión propia en este repo: `general/crear-skills`.
- `rtk` (Apache-2.0) — herramienta que recorta la salida de comandos
  para gastar muchos menos tokens; gratis, sin registro.
  Fuente: https://github.com/rtk-ai/rtk
