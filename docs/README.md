# 🧠 Elite Longterm Memory

> *"Memory is the scaffold upon which intelligence builds.*> *Without it, every session is the first session."*
> — The Architect, on persistent context

---

## Welcome

**Elite Longterm Memory** is the ultimate memory system for AI agents. It combines six proven approaches into one bulletproof architecture that ensures you never lose context, never forget decisions, and never repeat mistakes.

---

## What It Does

| Layer | Function | Speed | Persistence |
|-------|----------|-------|-------------|
| **HOT RAM** | Active working memory (SESSION-STATE.md) | Instant | Session + compaction |
| **WARM STORE** | Semantic search (LanceDB vectors) | Fast | Persistent |
| **COLD STORE** | Structured knowledge (Git-Notes) | Medium | Git-backed |
| **CURATED ARCHIVE** | Human-readable memory (MEMORY.md) | Manual | Permanent |
| **CLOUD BACKUP** | Cross-device sync (SuperMemory) | Network | Cloud |
| **AUTO-EXTRACTION** | Automatic fact extraction (Mem0) | Background | Persistent |

---

## When to Use It

- **🔄 Long Projects** — Maintain context across days or weeks
- **👥 Multiple Sessions** — Remember what happened yesterday
- **🧠 Complex Decisions** — Track why choices were made
- **📚 Knowledge Building** — Accumulate expertise over time
- **🐛 Learning from Mistakes** — Don't repeat errors

---

## Quick Start

### 1. Create SESSION-STATE.md (Hot RAM)

```bash
cat > SESSION-STATE.md << 'EOF'
# SESSION-STATE.md — Active Working Memory

## Current Task
[What we're working on RIGHT NOW]

## Key Context
- User preference: ...
- Decision made: ...
- Blocker: ...

## Pending Actions
- [ ] None

## Recent Decisions
[None yet]

---
*Last updated: [timestamp]*
EOF
```

### 2. Enable LanceDB (Warm Store)

In `~/.openclaw/openclaw.json`:

```json
{
  "memorySearch": {
    "enabled": true,
    "provider": "openai"
  },
  "plugins": {
    "entries": {
      "memory-lancedb": {
        "enabled": true
      }
    }
  }
}
```

### 3. Initialize Git-Notes (Cold Store)

```bash
cd ~/clawd
git init  # if not already
python3 skills/git-notes-memory/memory.py -p . sync --start
```

### 4. Verify MEMORY.md Structure

```bash
mkdir -p memory
touch MEMORY.md
```

---

## Core Concepts

### The WAL Protocol (Critical)

**Write-Ahead Log:** Write state BEFORE responding, not after.

| Trigger | Action |
|---------|--------|
| User states preference | Write to SESSION-STATE.md → then respond |
| User makes decision | Write to SESSION-STATE.md → then respond |
| User gives deadline | Write to SESSION-STATE.md → then respond |
| User corrects you | Write to SESSION-STATE.md → then respond |

**Why?** If you respond first and crash/compact before saving, context is lost. WAL ensures durability.

### Memory Lifecycle

```
┌─────────────────────────────────────────────────────────────┐
│                      MEMORY LIFECYCLE                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Conversation → SESSION-STATE.md → Git-Notes → MEMORY.md   │
│       │              │              │            │         │
│       │              │              │            │         │
│       ▼              ▼              ▼            ▼         │
│    [Extract]     [Hot RAM]    [Cold Store]  [Archive]      │
│       │              │              │            │         │
│       └──────────────┴──────────────┴────────────┘         │
│                      │                                      │
│                      ▼                                      │
│                LanceDB (Vectors)                           │
│              (Semantic Search)                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Documentation Map

| Guide | Purpose | Time |
|-------|---------|------|
| [Setting Up Hot RAM](examples/setup-hot-ram.md) | SESSION-STATE.md configuration | 10 min |
| [Semantic Search](examples/semantic-search.md) | Using LanceDB memory | 15 min |
| [Git-Notes Workflow](examples/git-notes-workflow.md) | Structured knowledge storage | 15 min |
| [Memory Hygiene](examples/memory-hygiene.md) | Maintenance and cleanup | 10 min |
| [Configuration](reference/configuration.md) | Complete config reference | 10 min |
| [Troubleshooting](reference/troubleshooting.md) | Common issues and fixes | 10 min |
| [Integration Patterns](reference/integration-patterns.md) | Using with other skills | 15 min |

---

## The Philosophy

> *"An agent without memory is a goldfish in a bowl —* > *swimming in circles, forgetting each lap."*

Elite Longterm Memory treats context as **precious and perishable**. Every piece of information has a temperature:

- **Hot** — Active, immediate, session-critical
- **Warm** — Recently relevant, searchable
- **Cold** — Archived but retrievable
- **Frozen** — Permanent, curated wisdom

The system moves information between these states automatically, ensuring what matters is always accessible.

---

## Next Steps

- **New to the system?** → Start with [Setting Up Hot RAM](examples/setup-hot-ram.md)
- **Want search?** → See [Semantic Search](examples/semantic-search.md)
- **Need structure?** → Learn [Git-Notes Workflow](examples/git-notes-workflow.md)
- **Having issues?** → Check [Troubleshooting](reference/troubleshooting.md)

---

*Built by [@NextXFrontier](https://x.com/NextXFrontier) — Part of the Next Frontier AI toolkit*
