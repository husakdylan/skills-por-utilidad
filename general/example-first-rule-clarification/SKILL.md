---
name: example-first-rule-clarification
description: "Confirm what an ambiguous request refers to with a concrete example or screen before offering options, planning or implementing. Use when a short request could mean a section, a rule or something else."
---

# Example-First Rule Clarification

## Pin down the referent before options

- Treat a short request as ambiguous when its key word is also the name of a screen or section in the product being built, such as summary, home, profile, or settings.

- List the plausible referents from the recent work first, including the in-product section the user may be looking at, before outside meanings such as marketing copy or a profile text.

- Build the first option set from those actual screens and sections, and never offer a closed list that omits a plausible referent, because the user may pick the closest wrong option.

- Ask the split plainly when both readings fit, for example whether they mean the named section of the page or a text to use outside it.

- Discard content produced for the wrong referent when the user corrects it, and reconfirm the new referent before drafting or building again.

## Spot the ambiguous model

- Pause before option questions when a short request could attach an action or status to more than one entity.

- Identify the actor, the action, the object it acts on, and the consequence the user expects.

- Treat words such as complete, approved, closed, counted, visible, or available as ambiguous until you know which entity carries that state.

- Check whether the request changes a domain rule, a permission, a progress calculation, or only the wording on screen.

## Confirm with one concrete example

- Restate your understanding as one concrete scene with named roles and a visible result.

- Make the example test the exact boundary that could be wrong, such as whether approval completes one item, a group of items, or a whole module.

- Ask the user to confirm or correct that scene before you present implementation options.

- Keep the confirmation short and in plain language so the user can correct the model without reading a technical plan.

- Repeat the example with the corrected entity when the user changes the model, and confirm the new scene before moving on.

## Offer options after the referent and model are confirmed

- Present choices only after the referent, actor, object, and consequence are settled.

- Give a recommendation and the reason for it when the remaining choice is about design, placement, or workflow.

- Separate a change to the underlying rule from a change to labels, buttons, or screens so one choice does not silently decide the other.

- Name what will not change under the confirmed model when a nearby entity could be mistaken for the one being updated.

## Carry the confirmed model into the plan

- Write the confirmed example at the top of the plan in plain language.

- Map each planned data change, permission check, and screen update back to that example.

- Stop and reconfirm with a new example when implementation reveals another entity that could carry the state.

- Verify the finished behavior against the confirmed scene, including the nearby entity that should remain unchanged.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Show two contrasting scenes when one example cannot expose the difference between the possible models.

- Use a screenshot, mockup, or production screen when the ambiguity is visual rather than about the underlying rule.

- Ask for the user's own example when your scene keeps missing the entity they mean.
