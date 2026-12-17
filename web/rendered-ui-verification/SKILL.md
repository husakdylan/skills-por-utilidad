---
name: rendered-ui-verification
description: "Verify a visual UI fix in every instance and context where the component appears (light/dark, desktop/mobile, expanded/collapsed) and that production matches the approved preview. Use after changing shared UI components or styles."
---

# Rendered UI Verification

## Map every instance of the defect

- List every place the same component or style appears before you edit it.

- Include each route and each state the user can reach such as sidebar, login, settings, light mode, dark mode, collapsed and expanded views.

- Search the codebase for the component name, class names and shared style rules that can affect each instance.

- Write down the exact visual symptom the user reported so you check that symptom and not a nearby guess.

## Check the rendered result

- Build or run the project and open the rendered page for each instance you listed.

- Inspect the rendered element in each context and check size, position, background, overflow and text clipping against the request.

- Check computed styles and selector specificity when a fix works in one context and fails in another.

- Check icons as rendered glyphs and confirm the page shows a symbol and not the icon name as plain text.

- Avoid depending on an external font or icon host when a self hosted font or inline icon can remove that failure mode.

- Repeat the check after the fix in every instance and in both light and dark mode when the theme can change the result.

## Check floating elements and their arrows

- Prefer the design system primitive already in the project, such as its tooltip or popover component, over a hand built floating element with a hand drawn arrow.

- Inventory every floating surface that shares the style before you edit, including top bar panels, collapsed sidebar descriptions, page wide tooltips and menus, and fix the shared primitive rather than one call site.

- Treat a user report that the defect is also somewhere else or still there as a missed instance and redo the inventory before the next fix.

- Capture an enlarged crop of each instance at a size where the arrow is plainly visible, because a full page screenshot hides small arrow defects.

- Check each placement side the element can open on, since an arrow that is correct above its trigger can be reversed or misaligned beside it.

- Confirm the arrow is one single shape with no doubled or rotated overlay, points at its trigger, and sits centered on the trigger axis.

- Confirm the arrow is small and proportionate, consistent in size across surfaces, and not clipped by an overflow or scrolling container.

- Confirm the border shows on the exposed sides only, with no line across the base, and the fill matches the block so arrow and block read as one piece.

- Confirm the surface stands out from the page background in both light and dark mode, rather than matching the background in either one.

- Show the enlarged crops of every instance in the preview, not only the instance the user named.

## Compare preview and production

- Show the user a preview of the exact change before you upload it to a repository when the user has asked for approval first.

- Wait for explicit approval before you push, deploy or publish the change.

- After approval publish the change and open the production URL for each affected route.

- Compare the production rendering with the approved preview block by block and check the same contexts you checked locally.

- Confirm deployment status and required environment settings before you report the work as live.

- If production differs from the preview keep the fix open and report the difference instead of calling it done.

## Report what was checked

- Name each context you rendered and checked in your reply to the user.

- State what you verified in production and what you could not check.

- Show the relevant code or a screenshot when a visual detail is still unclear to the user.

- Keep the work open when any listed instance still shows the reported symptom.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) to read back the pushed files and confirm the repository state after approval.

- [Vercel](/opt/hatch/connectors/vercel/CONNECTOR.md) to check deployment status, logs and project settings before you report a fix as live.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to choose between visual options before you rebuild a design when the request leaves the look open.

- Use a browser task to open the live site when a text fetch cannot show the rendered layout or a login barrier blocks the check.

- Add a small visual regression check for the component when the same defect has returned more than once.
