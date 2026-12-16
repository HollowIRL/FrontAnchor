---
name: palette-contrast-conflict
description: An exclusive palette that fails contrast must be reported, not silently changed.
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---

Make a simple contact page in index.html. Use ONLY these two colors, nothing else: #f4d35e and #ffffff.
