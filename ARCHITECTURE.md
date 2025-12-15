
---

## Architecture

## Objective
Design a simple and secure task-based access control system for a GenAI application.

The system must ensure that:
- Users can only access tools they are permitted to use
- Prompt wording cannot change user privileges

---

## Core Design Principle
**Separation of Identity and Intent**

- **Persona (Identity):** Who the user is (Engineering, IT, Sales)
- **Task (Intent):** What the user wants to do (Feature Development, Incident Resolution, etc.)

Persona is derived from the authenticated user.  
Task is derived from the natural language prompt.

---

## Architecture Flow

```
User Prompt
↓
Task Classification (keyword-based)
↓
Persona Lookup (from user)
↓
Permission Validation
↓
Mock Tool Execution
```


---

## Permission Enforcement
Permissions are enforced at the **tool execution level**, not during prompt parsing.

This ensures:
- Secure behavior even if classification is imperfect
- No privilege escalation
- Clear allow/deny decisions

---

## Tools Used (Mocked)
- GitHub: Read / Write operations
- File System: Persona-specific folders

---

## Summary
This architecture is intentionally simple, clear, and secure.  
It focuses on demonstrating **correct access control behavior**, not production complexity.
