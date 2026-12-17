---
name: deployment-environment-verification
description: "Confirm local, preview and production point to the correct database and project before testing or changing data. Use before verifying a deployment or running anything against an environment."
---

# Deployment Environment Verification

## Map each environment to its database

- List each environment the project uses such as local, preview and production before you run tests or change data.

- Record the intended database or branch for each environment in plain terms without copying any secret value into notes or replies.

- Treat a shared database across local, preview and production as a risk to resolve before you write test data.

- Ask the user to approve any move that separates environments when the change affects their data or their hosted project.

## Check local files Next will load

- List the environment files present in the project folder and check which file Next will load for the mode you are about to run.

- Move production values out of any file Next loads in local development and keep them in a file Next does not load or in the hosted project settings.

- Confirm the local file points at the preview or development database before you start a local server for tests.

- Check that environment files stay out of version control and that only a safe example file is committed.

- Restart the local server after you change an environment file and confirm the running process uses the intended database.

## Verify hosted environment variables after a branch change

- Inspect the hosted project settings for each environment after you create a branch, change a default branch or reconnect a database.

- Read the environment variables for Development, Preview and Production through the Vercel connector and compare each one with its intended database.

- Query the target database through the project code or a safe read to confirm it holds the expected tables and not the production data.

- Update the hosted variables for the affected environment when a branch change leaves an old database value in place.

- Redeploy or restart the affected deployment after you change hosted variables so the new values take effect.

## Confirm the project and deployment before reporting live

- List the hosted projects and confirm the expected project exists before you report a URL as live.

- Check the latest deployment status and open the production URL for each affected route after you publish.

- Compare the live project name, deployment status and environment settings with the approved preview before you call the work done.

- Report the project and deployment you checked and state what you could not check when access is missing.

- Keep the work open when the project is missing or an environment still points at the wrong database.

## Available connectors

- [Vercel](/opt/hatch/connectors/vercel/CONNECTOR.md) to inspect projects, deployments and environment settings before you report a deployment as live.

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) to confirm the pushed files and the ignored environment files after approval.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a separate preview database branch for each pull request when the hosted platform supports it so test data stays out of production.

- Add a startup check that logs the environment name and database branch without printing secret values when the project allows it.
