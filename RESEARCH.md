# Research & Trade-offs

## Prompt Classification
A simple rule-based approach is used to map prompts to tasks.

**Why:**
- Easy to understand
- Deterministic behavior
- No dependency on external models

**Trade-off:**
- Less flexible than LLM-based intent detection

---

## Mock Tools
GitHub and file system interactions are mocked.

**Why:**
- Keeps focus on access control logic
- Avoids API and authentication complexity

**Trade-off:**
- Not a real integration

---

## Permission Design
Permissions are enforced at the tool level.

**Why:**
- Prevents privilege escalation
- Matches enterprise security practices

---

## Future Improvements
- Use LLMs or embeddings for task detection
- Integrate real MCP tools
- Add audit logging and monitoring
