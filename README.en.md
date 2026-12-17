# Skills by use

[Español](README.md) · English

Coding agent skills, organized by the kind of work. Each skill is a
folder with a `SKILL.md`. The skills themselves are written in
Spanish, but the agent adapts its language to the person using it:
it replies in your language and at your level.

## Install from your terminal

```bash
npx skills add husakdylan/skills-por-utilidad
```

The installer lets you choose which skills and for which agent.
Useful options:

- `--list` — see which skills it includes, without installing.
- `--skill roadmap` — install only that one.
- `-g` — install for all your projects, not just the current one.

You can also copy any folder by hand into `.agents/skills/` or your
agent's skills folder.

**Start with `empezar/`** ("get started"): it is the main skill. It
asks what kind of project you are working on (web, apps, editing,
security, admin, studying, legal, or general), loads only the skills
for that use, and before starting it recommends how to spend fewer
tokens on that project, each recommendation with its reason.

## Web — websites and web apps

- `rendered-ui-verification` — verify visual fixes in every instance
  and context (light/dark, desktop/mobile) and that production
  matches the approved preview.
- `deployment-environment-verification` — confirm local, preview,
  and production point to the right database and project before testing.
- `identidad-propia` — pages with their own identity, no template look.
- `auditar-interfaz` — audit accessibility, clarity, and responsiveness.
- `react-rapido` — fast, simple React/Next.js, measured.
- `componentes-correctos` — use a component library the right way.

External skills I use on web projects, from their official source:
`frontend-design` (anthropics/skills), `web-design-guidelines`,
`vercel-react-best-practices` and `vercel-composition-patterns`
(vercel-labs/agent-skills), and `shadcn` (shadcn/ui).

## Apps — desktop applications

- `windows-media-capture` — hardware capture and encoding on
  Windows, frames staying on the GPU and unsafe code isolated.
- `streaming-keys-security` — stream keys treated like passwords:
  encrypted locally, reconnecting per destination.
- `low-ram-performance` — measured memory budget and shared buffers
  for PCs with little RAM.
- `publicar-windows` — ship an `.exe` anyone can open.
- `errores-claros` — errors in plain words: what happened, what to do.

## Editing — video, audio, and images

- `editar-corto` — raw recording to Short/Reel/TikTok with a light
  engine (Python + ffmpeg).
- `clips-desde-largo` — shorts that stand on their own, from a long video.
- `miniatura-clara` — a thumbnail that reads at small size.
- `video-con-react` — videos coded with React, one scene per component.

## Security — login, permissions, and secrets

- `login-seguro` — first ask whether the site or app is closed or
  open, then design sign-in accordingly.
- `permisos-por-rol` — each role sees only its own, checked on the server.
- `secretos-seguros` — keys out of the code, private files kept private.
- `revisar-archivos` — check a file for viruses or anything odd.
- `revisar-links` — check that a link is the real site.
- `descargar-seguro` — download from the terminal safely and verifiably.
- `auditar-seguridad` — review everything together, fix in batches.
- `probar-ataques` — try to hack your own project, fix, and re-test.

## Admin — dashboard, users, and backups

- `panel-claro` — summary with important pending items and short cards.
- `usuarios-sin-borrar` — accounts get deactivated, never deleted.
- `copias-y-registro` — backups proven by restoring, plus an action log.

## Studying — learn and prepare for exams

- `roadmap` — the path in stages to learn something new.
- `resumen-claro` — summarize plainly, without inventing.
- `practicar` — exercises one at a time with explained corrections.
- `repasar` — flashcards with spaced repetition.
- `plan-de-estudio` — spread topics by exam date and real available time.

## Legal — terms, privacy, and licenses

- `legal-basico` — the basic legal side of a project, plainly and
  without inventing.
- `revisar-contratos` — what you are signing, risks, and exit, plainly.

## General — working rules

- `example-first-rule-clarification` — confirm what an ambiguous
  request refers to with a concrete example before offering options
  or implementing.
- `preguntar-antes` — questions with a recommendation before designing
  or changing.
- `subir-con-ok` — preview and approval before publishing.
- `ahorrar-tokens` — read only what is needed, answer what matters.
- `antes-de-pagar` — warn if something needs sign-up or payment, and
  recommend with options.
- `crear-skills` — create or improve your own skill and test it.

External skills copied with credit in `general/externas/`: Matt
Pocock and Ponytail. External reference:
[mattpocock/skills](https://github.com/mattpocock/skills), a
collection of engineering and productivity skills (MIT), installable
with `npx skills add mattpocock/skills`.

## External catalog

`CATALOGO.md` lists other authors' skills by use, with their
official source and install command. MIT-licensed ones may also be
copied into this repo, always with credit and their license.

## License

MIT. Skills copied from other authors keep their original license,
which lives in their folder.
