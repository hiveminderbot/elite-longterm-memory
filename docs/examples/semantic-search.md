# Semantic Search

Using LanceDB for vector-based memory retrieval.

---

## What is Semantic Search?

**Semantic search** finds relevant memories based on meaning, not just keywords. Ask "What did we decide about authentication?" and it finds discussions about JWT, OAuth, login — even if those exact words weren't used.

---

## Enable LanceDB

### 1. Configure openclaw.json

```json
{
  "memorySearch": {
    "enabled": true,
    "provider": "openai",
    "sources": ["memory"],
    "minScore": 0.3,
    "maxResults": 10
  },
  "plugins": {
    "entries": {
      "memory-lancedb": {
        "enabled": true,
        "config": {
          "autoCapture": false,
          "autoRecall": true,
          "captureCategories": ["preference", "decision", "fact"],
          "minImportance": 0.7
        }
      }
    }
  }
}
```

### 2. Set API Key

```bash
export OPENAI_API_KEY="your-key"
# Add to ~/.zshrc or ~/.bashrc for persistence
```

### 3. Restart OpenClaw

```bash
openclaw gateway restart
```

---

## How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                    SEMANTIC SEARCH FLOW                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. Store Memory                                            │
│     memory_store text="User prefers dark mode"              │
│              ↓                                              │
│     [Converted to vector embedding]                         │
│              ↓                                              │
│     [Stored in LanceDB]                                     │
│                                                             │
│  2. Recall Memory                                           │
│     memory_recall query="what theme does user like"         │
│              ↓                                              │
│     [Query converted to vector]                             │
│              ↓                                              │
│     [Similar vectors found]                                 │
│              ↓                                              │
│     Return: "User prefers dark mode" (score: 0.92)          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Commands

### Store a Memory

```bash
memory_store text="User prefers dark mode" category="preference" importance=0.9
```

### Recall Memories

```bash
memory_recall query="project status" limit=5
```

### Auto-Recall (Automatic)

When `autoRecall: true`, relevant memories are automatically injected into context based on the conversation.

---

## Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `autoCapture` | boolean | `false` | Automatically store all interactions |
| `autoRecall` | boolean | `true` | Automatically inject relevant memories |
| `captureCategories` | array | `["preference", "decision", "fact"]` | Categories to auto-capture |
| `minImportance` | number | `0.7` | Minimum importance threshold |
| `minScore` | number | `0.3` | Minimum similarity score for recall |
| `maxResults` | number | `10` | Maximum memories to recall |

---

## Best Practices

### 1. Be Selective with autoCapture

```json
"autoCapture": false  // Manual storage gives better control
```

Auto-capturing everything creates noise. Store intentionally:

```bash
# Good: Specific, important
memory_store text="User prefers dark mode" importance=0.9

# Bad: Too generic
memory_store text="We talked about code" importance=0.3
```

### 2. Use Categories

```bash
memory_store text="Use PostgreSQL" category="decision" importance=0.8
memory_store text="Prefers concise responses" category="preference" importance=0.9
memory_store text="API runs on port 8080" category="fact" importance=0.6
```

### 3. Adjust Importance

| Importance | Use For |
|------------|---------|
| 0.9+ | Critical preferences, key decisions |
| 0.7-0.8 | Important facts, project structure |
| 0.5-0.6 | Contextual details, temporary info |
| <0.5 | Probably don't store |

---

## Example Workflow

```bash
# Store key decisions
memory_store text="Use FastAPI instead of Flask" category="decision" importance=0.8
memory_store text="JWT tokens expire after 24 hours" category="decision" importance=0.8

# Store preferences
memory_store text="User prefers descriptive variable names over short ones" category="preference" importance=0.9

# Later, recall automatically happens
User: "What framework are we using?"
→ Auto-recall: "Use FastAPI instead of Flask"
```

---

## Troubleshooting

### No memories returned

1. Check API key: `echo $OPENAI_API_KEY`
2. Verify plugin enabled in config
3. Check minScore isn't too high
4. Ensure memories were actually stored

### Irrelevant memories

1. Increase `minImportance` threshold
2. Disable `autoCapture`
3. Clear old vectors: `memory_forget id=<id>`

### Too many memories

1. Decrease `maxResults`
2. Increase `minScore`
3. Use more specific categories

---

## Next Steps

- **[Git-Notes Workflow](git-notes-workflow.md)** — Structured knowledge storage
- **[Memory Hygiene](memory-hygiene.md)** — Keep your memory clean
- **[Configuration](../reference/configuration.md)** — Full config reference
