# Setting Up Hot RAM

Configure SESSION-STATE.md for active working memory.

---

## What is Hot RAM?

**Hot RAM** is your agent's active working memory — the SESSION-STATE.md file that survives compaction and restarts. It's like RAM for a computer: fast, temporary, but durable enough to withstand crashes.

---

## Create SESSION-STATE.md

```bash
cat > SESSION-STATE.md << 'EOF'
# SESSION-STATE.md — Active Working Memory

This file is the agent's "RAM" — survives compaction, restarts, distractions.

## Current Task
[None]

## Key Context
[None yet]

## Pending Actions
- [ ] None

## Recent Decisions
[None yet]

## Blockers
[None]

---
*Last updated: [timestamp]*
EOF
```

---

## The WAL Protocol

**Write-Ahead Log** is critical: write BEFORE responding.

### Example Workflow

```
User: "Let's use Tailwind for this project, not vanilla CSS"

Agent (internal):
1. Write to SESSION-STATE.md: "Decision: Use Tailwind, not vanilla CSS"
2. THEN respond: "Got it — Tailwind it is..."
```

### Why WAL Matters

| Without WAL | With WAL |
|-------------|----------|
| Respond → Crash → Context lost | Write → Respond → Context preserved |
| User repeats themselves | Conversation flows naturally |
| Agent seems forgetful | Agent seems attentive |

---

## When to Write

| Trigger | What to Write |
|---------|---------------|
| User states preference | `User prefers X over Y` |
| User makes decision | `Decision: [what was decided]` |
| User gives deadline | `Deadline: [date] for [task]` |
| User corrects you | `Correction: [what was wrong]` |
| New task started | `Current Task: [description]` |
| Task completed | Move to "Recent Decisions" |

---

## Template Sections

### Current Task

```markdown
## Current Task
Implement user authentication system with JWT tokens
- Priority: High
- Deadline: 2026-03-10
```

### Key Context

```markdown
## Key Context
- User prefers: Python over Node.js for backend
- Framework chosen: FastAPI (decided 2026-03-05)
- Database: PostgreSQL on AWS RDS
```

### Pending Actions

```markdown
## Pending Actions
- [ ] Set up JWT middleware
- [ ] Create login endpoint
- [ ] Write tests for auth flow
- [ ] Document API endpoints
```

### Recent Decisions

```markdown
## Recent Decisions
- 2026-03-05: Use FastAPI instead of Flask (performance + async)
- 2026-03-05: JWT tokens expire after 24 hours
- 2026-03-04: PostgreSQL over MongoDB (ACID requirements)
```

### Blockers

```markdown
## Blockers
- Waiting for AWS credentials from DevOps team
- Blocked on: API rate limit increase request
```

---

## Maintenance

### Daily

- Update "Current Task" as work progresses
- Check off completed pending actions
- Add new blockers immediately

### Weekly

- Archive completed tasks to MEMORY.md
- Clear resolved blockers
- Review and update "Key Context"

---

## Example Session

```markdown
# SESSION-STATE.md — Active Working Memory

## Current Task
Build REST API for user management
- Phase: Implementing CRUD endpoints
- Progress: 3/5 endpoints complete

## Key Context
- Framework: FastAPI
- Database: PostgreSQL with SQLAlchemy
- Auth: JWT tokens (24h expiry)
- User prefers descriptive variable names

## Pending Actions
- [x] Create user model
- [x] Implement POST /users
- [x] Implement GET /users
- [ ] Implement GET /users/{id}
- [ ] Implement PUT /users/{id}
- [ ] Implement DELETE /users/{id}
- [ ] Write tests

## Recent Decisions
- 2026-03-05: Use Pydantic v2 for validation
- 2026-03-05: Soft deletes (deleted_at field) not hard deletes

## Blockers
- None

---
*Last updated: 2026-03-05T14:30:00Z*
```

---

## Next Steps

- **[Semantic Search](semantic-search.md)** — Add vector search to your memory
- **[Git-Notes Workflow](git-notes-workflow.md)** — Structured long-term storage
- **[Memory Hygiene](memory-hygiene.md)** — Keep your memory clean and fast
