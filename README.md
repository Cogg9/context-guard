# Context Guard

This project was created to give the ChatGPT cloud model and Codex a second brain to track your projects. This allows both platforms to stay aligned with your goals. You will need an MCP connector with computer access to allow Chat mode to connect to your file system. I use Remote Desktop Commander. You can find it in the ChatGPT plugins library, or follow the instructions below.

Along with the second brain comes an anti-drift file with instructions that help keep your projects on track.

If you paste in a lot of windows, ChatGPT will add a fingerprint to each project when you invoke it. The fingerprint helps keep your pasting from contaminating other projects if you accidentally paste into the wrong session.

Keep a project's goals, decisions, source references, unfinished work, and next step together. Context Guard is a free [Agent Skill](https://agentskills.io/specification) with seven cooperative rules and 13 blank Markdown templates for a user-owned project folder, called a Second Brain.

Start with a text-only handoff or folder preview. Use an authorized file tool when you want the assistant to read or save files. [Read the skill instructions](plugins/context-guard/skills/context-guard/SKILL.md).

## Downloads

Choose the package that matches how you want to install Context Guard. Both contain the same skill.

| Download | Use it for |
| --- | --- |
| [Personal plugin ZIP](https://github.com/Cogg9/context-guard/releases/download/v1.0.0/context-guard-marketplace-1.0.0.zip) | Installing from a local marketplace in ChatGPT desktop or Codex CLI |
| [Standalone skill ZIP](https://github.com/Cogg9/context-guard/releases/download/v1.0.0/context-guard-skill-1.0.0.zip) | Copying the skill folder into Codex, Claude Code, VS Code, or another compatible host, or importing the ZIP where supported |

The [v1.0.0 release](https://github.com/Cogg9/context-guard/releases/tag/v1.0.0) includes [SHA-256 checksums](https://github.com/Cogg9/context-guard/releases/download/v1.0.0/SHA256SUMS). From the download folder, run `sha256sum -c SHA256SUMS --ignore-missing` to check the ZIPs you downloaded.

## Install as a personal plugin in ChatGPT desktop

1. Download and extract the personal plugin ZIP. Keep the entire `context-guard-marketplace` folder together, including `.agents/plugins/marketplace.json`.
2. From the directory that contains the extracted folder, register it with Codex CLI.

   ```sh
   codex plugin marketplace add ./context-guard-marketplace
   ```

3. Restart the ChatGPT desktop app. In Work or Codex, open **Plugins**, select **Context Guard Local**, and install **Context Guard**. In a new conversation, select the skill by name and try a text-only example below.

In Codex CLI, you can install from the registered marketplace with `codex plugin add context-guard@context-guard-local`. Start a new session and select `$context-guard`.

For manual personal marketplace setup, copy `plugins/context-guard/` into `~/.codex/plugins/context-guard/`. Add the bundled marketplace's plugin entry to the `plugins` array in `~/.agents/plugins/marketplace.json` and set that entry's `source.path` to `./.codex/plugins/context-guard`. If creating a new catalog, use the bundled catalog's top-level name and display name. Keep existing entries and the catalog name if you already have a personal catalog. Restart the desktop app and select that catalog in Plugins. Local marketplace availability depends on the desktop client and workspace settings. [OpenAI local plugin installation](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually).

## Install the standalone skill

Extract the standalone skill ZIP and copy the entire [`context-guard` folder](plugins/context-guard/skills/context-guard/) into a location supported by your host. Then start a new session. If your host offers custom skill imports, give it the standalone ZIP directly.

| Host | Project location | Personal location |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| VS Code with Copilot | `.github/skills/` | `~/.copilot/skills/` |

See the [Codex installation reference](https://developers.openai.com/api/reference/cli#use-the-cli-from-a-coding-agent), [Claude Code skills guide](https://code.claude.com/docs/en/skills), [Claude custom skill ZIP guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), and [VS Code skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). For another host, follow its instructions for importing an Agent Skills folder and resources. If your chat cannot load a standalone skill, supply the relevant Markdown instructions and reference files for the task.

## Optional file access with Desktop Commander

If your host lacks the file access you need, Remote Desktop Commander is one option. For ChatGPT, Claude on the web, or another host that supports remote MCP connectors, follow the provider's [Remote Desktop Commander setup](https://desktopcommander.app/help/getting-started/what-is-desktop-commander). For a desktop host that supports local MCP, follow the [local installation guide](https://desktopcommander.app/help/local-mcp/install-claude-desktop-cowork-claude-code) or select your client from the [provider's installation options](https://desktopcommander.app/mcp/).

Review the connector's actual access and authorize only the intended device, folder, and operation. A connection alone gives no evidence that a file was read or saved. Text-only planning, manual handoffs, and manually placing previewed Markdown files work without Desktop Commander or Python.

## Try it

- “Use Context Guard to draft a handoff. Project: Juniper Workshop. Goal: plan a weekend class. The date is settled. The next step is to draft the equipment list.”
- “Use Context Guard to preview a new Second Brain for Juniper Workshop. Show the proposed folder and files so I can create them manually.”
- “Use Context Guard to review this pasted note for project fit. Flag unclear or conflicting decisions before using it in the project plan.”

When using real project data, keep it in your own workspace. Your host or connected file tool may process the contents you share or authorize it to read. The optional Python renderer prepares Markdown in memory.

## What the rules do

| Rule | What it guides |
| --- | --- |
| Master | Whether governed Context Guard workflows are active. You can still ask for ordinary text help when they are paused. |
| Conversation Fingerprint | Keeps a project or workstream label in the current conversation. |
| Selective Import Filter | Flags possible project mismatches after material is sent. |
| Second Brain Read | Governs attempts to read an approved folder with an available file tool. |
| Second Brain Writes | Governs attempts to update approved files after authorization and preservation checks. |
| Compact & Continue / Rehydration | Prepares a handoff you can review and paste into a new chat yourself. |
| Automatic Brain Bootstrap | Describes intended automatic loading of an approved existing folder. Reliable automatic operation remains unverified. |

The rules guide the assistant. Your host and file tools manage access and permissions. When you set up a new folder, review the proposed destination and all 13 files before approving creation. Existing folders keep their rules and contents. Context Guard reports a verified save only after fresh, complete readback. [New folder setup](plugins/context-guard/skills/context-guard/references/setup.md) · [Working with existing records](plugins/context-guard/skills/context-guard/references/existing-brain.md) · [Manual handoffs](plugins/context-guard/skills/context-guard/references/manual-handoff.md)

## Questions and feedback

Use [GitHub Issues](https://github.com/Cogg9/context-guard/issues) for installation questions and bug reports. Include your host, install method, and a short fictional example that reproduces the issue. Keep real project files and private paths out of public reports.

## License

Context Guard uses the [Zero-Clause BSD License (0BSD)](LICENSE). You may use, copy, modify, and redistribute it for any purpose.
