# Workspace Map

## Overview
This map shows the folder structure of your OpenClaw workspace (`/root/.openclaw/workspace`).  
To start a task, describe it in plain English. I will route it by placing instructions/files in the appropriate workspace folder and referencing the paths.

## Folder Tree
```
/
├── AGENTS.md                 # Your workspace home – notes on how to treat this folder
├── HEARTBEAT.md              # Heartbeat configuration (empty = no periodic checks)
├── IDENTITY.md               # Who you are (name, creature, vibe, emoji, avatar)
├── MEMORY.md                 # Long‑term memory (curated insights)
├── SOUL.md                   # Core truths and personality
├── TOOLS.md                  # Local notes (camera names, SSH aliases, TTS prefs, etc.)
├── USER.md                   # About your human (name, timezone, notes, context)
├── avatars/                  # Avatar images (e.g., orgo.png)
├── memory/                   # Daily raw logs (YYYY‑MM‑DD.md)
│   └── 2026-03-16.md
├── skills/                   # Agent skills you have created
│   ├── expert-coding/
│   ├── quantum-computing/
│   ├── high-level-research/
│   ├── scraping-trading/
│   └── storychain-dev/
├── workspaces/               # Domain‑specific workspaces (CONTEXT.md defines routing)
│   ├── content-creation/
│   │   └── CONTEXT.md
│   ├── data-analysis/
│   │   └── CONTEXT.md
│   ├── devops/
│   │   └── CONTEXT.md
│   ├── research/
│   │   └── CONTEXT.md
│   └── trading/
│       └── CONCEPT.md
└── WORKSPACE_MAP.md          # This file – visual tree and routing explanation
```

## How Routing Works
1. **Read the task description** you give me.
2. **Match keywords** against the `CONTEXT.md` files in each workspace under `workspaces/`.
   - Example: If you say “create a weekly blog post from YouTube ideas”, keywords `blog`, `YouTube` match the **content-creation** workspace.
3. **Place any generated files or instructions** inside that workspace’s folder (or a sub‑folder you create there).
4. **Reference the path** in my reply so you know where to find it (e.g., `Source: workspaces/content-creation/blog-ideas.md#ln1`).
5. If no clear match exists, I will place the output in the workspace root and note it as a general task.

## Using This Map
- Treat this file as the **default context provider** for all future conversations.
- When you add a new workspace, add a folder under `workspaces/` with its own `CONTEXT.md` and update the tree above.
- Keep this map up‑to‑date; it helps both you and me route work efficiently without guesswork.

---
*This map is now the canonical navigation aid for your OpenClaw agent.*  