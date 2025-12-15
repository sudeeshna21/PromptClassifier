# Task-Based Access Control – GenAI Demo

## Overview
This project demonstrates a **task-based access control model** for a GenAI application used in an enterprise.

Users from different teams (Engineering, IT, Sales) interact with the system using natural language prompts.  
Based on the **user persona** and the **task inferred from the prompt**, the system allows or blocks access to tools like GitHub and a local file system.

The main goal is to ensure **secure tool usage** and prevent **unauthorized access or privilege escalation**.

---

## Personas & Access

| Persona       | GitHub Access        | File System Access |
|--------------|----------------------|--------------------|
| Engineering  | Read + Write         | engineering folder |
| IT           | Read only            | it folder          |
| Sales        | No access            | sales folder       |

---

## Supported Tasks
- Engineering: Feature Development, Production Support
- IT: Incident / Ticket Resolution
- Sales: Proposal Development

---

## High-Level Flow

```

User ID + Prompt
↓
Persona (from user)
↓
Task (from prompt)
↓
Permission Check
↓
Tool Execution OR Permission Denied

```


---

## How to Run

```bash
python3 app.py

```