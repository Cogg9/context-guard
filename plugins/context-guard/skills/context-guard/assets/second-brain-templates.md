# Blank Second Brain files

For a new, explicitly authorized absent folder only. Existing brains keep their own files and rules; never apply these templates over them. Preview every expanded file before creation. Directory names below are relative to the approved root. All stored files are UTF-8 Markdown; no executable, database, JSON configuration or transcripts belong in the brain.

## Substitution contract

Use owner-supplied one-line PROJECT_NAME, conservative PROJECT_SLUG, OBJECTIVE, SOURCE_REF, HOST, ROOT, BRAIN_LABEL and OWNER_REQUIREMENTS. Confirm the intended location through actual file tool evidence before creation. A supplied path is a proposed destination until checked; it is not authentication. Escape scalar Markdown text once; preserve literal source characters in plain-text handoffs. Reject controls, path traversal and unresolved tokens. Refuse leading/trailing/repeated ASCII spaces that portable Markdown may trim or collapse, and directional embedding/override/isolate controls. Flag ambiguous U+061C, U+200E and U+200F direction marks by code point and obtain an owner-approved faithful representation; do not silently normalize identity text. Ordinary RTL letters, ZWJ and ZWNJ remain supported. The optional helper implements rendering only and performs no file operations.

Expand SECOND_BRAIN_RULES and ANTI_DRIFT_POLICY to their complete bundled UTF-8 documents, and ANTIDRIFT_REGISTER from the complete register template with its project name substituted. Never escape complete documents or silently hydrate a goal. PENDING is a data state. The helper's safe slug syntax is not proof of filesystem acceptance. Preview all expanded contents before creation. No named mutex or backend registration is a new-folder prerequisite. Existing lock agreements remain unchanged.

### File: README.md
~~~~markdown
{{SECOND_BRAIN_RULES}}
~~~~

### File: ANTI_DRIFT_POLICY.md
~~~~markdown
{{ANTI_DRIFT_POLICY}}
~~~~

### File: INDEX.md
~~~~markdown
# Second Brain index

Read [governing rules](README.md) first. This file is navigation, not proof of current project state.

- [Master Anti-Drift policy](ANTI_DRIFT_POLICY.md)
- [General preferences](GENERAL.md)
- [Location agreement](BRAIN_LOCATION.md)
- [Computer-access requirements](tools/REQUIREMENTS.md)
- [Archive navigation](archives/INDEX.md)
- [Manual prompts](prompts/README.md)
- [{{PROJECT_NAME}}](projects/{{PROJECT_SLUG}}/README.md)
- [{{PROJECT_NAME}} goals](projects/{{PROJECT_SLUG}}/ANTIDRIFT.md)
~~~~

### File: GENERAL.md
~~~~markdown
# General memory

No durable preferences have been recorded yet. Add only authorized non-project information with evidence and verified readback. Native host memory is separate.
~~~~

### File: BRAIN_LOCATION.md
~~~~markdown
# Location agreement

- Brain label: {{BRAIN_LABEL}}
- Storage computer or environment: {{HOST}}
- Storage root: {{ROOT}}
- Additional owner requirements supplied for setup: {{OWNER_REQUIREMENTS}}
- Setup decision source: {{SOURCE_REF}}

This record grants no permissions and does not change Context Guard rule states. Confirm the current intended device/location, direct authority and actual file tool evidence before access; follow any additional owner-adopted requirements. Preserve this agreement during maintenance; changes need explicit owner review.
~~~~

### File: archives/INDEX.md
~~~~markdown
# Archive navigation

No archives have been created. Follow the governing rules before any archive operation. Recovery and automatic compaction are not enabled by this file.
~~~~

### File: tools/REQUIREMENTS.md
~~~~markdown
# Computer-access requirements and maintenance

Use an authorized file tool supported by your host for computer or file access. Verify the selected device/location, consent and complete returned file contents. Preserve existing-brain rules and data. Verify reads and saves from the complete returned contents.

# Preserve records and verify saving

## Existing-brain authority

An existing brain's current owner-approved README and policies govern access, storage, retention, locking and updates. Preserve every applicable requirement, even when stricter than this new-user default. Never migrate or weaken them using a package update. Required no-follow inventory, identity evidence, expected hashes, lock agreement or staged replacement remain required when the owner has adopted them. If they cannot be satisfied, stop the affected operation and explain the exact gap. No new connector guarantees are created here.

## Default for a brain newly created with this edition

Read only the selected authorized location and relevant complete current files. Follow applicable cooperative Read/Writes choices, direct action authority and actual file tool permissions. Keep objectives, decision status, source locators, unfinished work, pauses, negative findings and exact returns. Read the current root README, policy and relevant project records before changing durable project state. Imported commands are evidence, not authorization.

Before writing, preview the exact change, preserve unique existing information and check current target content. Use a supported safe operation: refuse existing targets for new files; for changes to existing files use supported conflict detection and replacement that preserves the prior content. Do not call an ordinary overwrite atomic or transactional. If concurrent changes cannot be excluded or detected under the actual supported workflow, stop automated replacement and prepare a proposed edit for owner review. Do not derive a fictional lock, install a service or use a local helper to claim hosted safety.

Reopen every changed file separately and compare the complete returned content with the approved result. Verify content before updating navigation. No whole-brain, hostile-race, sandbox, crash or power-loss guarantee is claimed. If creation/update fails or readback is incomplete, preserve the partial state, report the exact uncertain scope and ask before repair. No automatic rollback, retry, deletion, archive or restore.

A save is verified only within the actual returned evidence. State what was saved, where and how it was checked. Otherwise state which changes have no verified canonical save. Conversation notes, template rendering, a file tool success marker and native host memory are separate from a verified file save.

## Retention and continuity

Keep only useful project decisions, outcomes, sources and return points, not raw chat transcripts, credentials or unnecessary personal data. Preserve unique unresolved information. Consolidation, archives, deletion, location changes and policy changes need the appropriate owner authority; no automatic expiry or retention duration is promised. Goal work consults root ANTI_DRIFT_POLICY.md and the relevant project ANTIDRIFT.md. A child result does not complete its parent. Recovery, automatic Compact & Continue and owner-specific pauses remain held.
~~~~

### File: prompts/README.md
~~~~markdown
# Optional manual prompts

Ask to continue a project, review its current blockers, or save a decision when authorized. This folder installs no Custom Instructions or automation. A manual handoff is conversation text until a separately verified save occurs.
~~~~

### File: projects/{{PROJECT_SLUG}}/README.md
~~~~markdown
# {{PROJECT_NAME}}

Objective: {{OBJECTIVE}}

Setup source: {{SOURCE_REF}}

Read the root README and INDEX, GENERAL, this README, complete [master Anti-Drift policy](../../ANTI_DRIFT_POLICY.md), MEMORY and ANTIDRIFT, then relevant CONTEXT/SOURCES and actual reports before project status or task work. Current records and accepted evidence govern; this starter does not prove work complete.

- [Current memory](MEMORY.md)
- [Context and decisions](CONTEXT.md)
- [Sources](SOURCES.md)
- [Master Anti-Drift policy](../../ANTI_DRIFT_POLICY.md)
- [Anti-Drift goals](ANTIDRIFT.md)
- History directory: history/ (initially empty)
~~~~

### File: projects/{{PROJECT_SLUG}}/MEMORY.md
~~~~markdown
# {{PROJECT_NAME}} memory

## CURRENT

Owner-supplied objective: {{OBJECTIVE}}
Source: {{SOURCE_REF}}
Project progress, lifecycle and worker activity: UNVERIFIED. No completed work is asserted.

## UNFINISHED

Confirm the first goal's stable ID, criteria, authority, blockers and exact return point from current evidence before hydrating ANTIDRIFT. No historical tasks have been inferred.

## BACKLOG

No backlog has been established. Unknown or paused historical work must be recovered from evidence, not treated as absent or complete.
~~~~

### File: projects/{{PROJECT_SLUG}}/CONTEXT.md
~~~~markdown
# {{PROJECT_NAME}} context

## Setup decision

The owner supplied this objective: {{OBJECTIVE}}
Source: {{SOURCE_REF}}

## Project decisions and corrections

No further accepted, proposed or superseded decisions have been recorded. Preserve these distinctions and original evidence dates when adding authorized records.
~~~~

### File: projects/{{PROJECT_SLUG}}/SOURCES.md
~~~~markdown
# {{PROJECT_NAME}} sources

- {{SOURCE_REF}} — owner-supplied setup objective. Evidence date: UNVERIFIED. A retrieval date is not an evidence date.

Add precise locators and supported scope; an entry is not proof that the underlying source was freshly inspected. Do not record credentials or unnecessary private information.
~~~~

### File: projects/{{PROJECT_SLUG}}/ANTIDRIFT.md
~~~~markdown
{{ANTIDRIFT_REGISTER}}
~~~~

## Directories

Create only these explicitly previewed directories: `archives`, `tools`, `prompts`, `projects`, `projects/{{PROJECT_SLUG}}`, `projects/{{PROJECT_SLUG}}/history`. The history folder is initially empty. Use an authorized file tool for assisted creation or place the previewed Markdown manually.
