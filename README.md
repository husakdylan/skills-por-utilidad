# Skills por utilidad

Skills para agentes de código, organizadas por el tipo de trabajo.
Cada skill es una carpeta con un `SKILL.md`: copiala a tu proyecto
(por ejemplo a `.agents/skills/`) o a la carpeta de skills de tu agente.

## Web — páginas y aplicaciones web

- `rendered_ui_verification` — verificar arreglos visuales en todas las
  instancias y contextos (claro/oscuro, PC/mobile) y que producción
  coincida con el preview aprobado.
- `deployment_environment_verification` — confirmar que local, preview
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

## Edición — video, audio e imagen

Vacía por ahora.

## General — reglas de trabajo

- `example_first_rule_clarification` — confirmar a qué se refiere un pedido
  ambiguo con un ejemplo concreto antes de ofrecer opciones o implementar.

Referencia externa: [mattpocock/skills](https://github.com/mattpocock/skills),
colección de skills de ingeniería y productividad (MIT), instalable con
`npx skills add mattpocock/skills`.
