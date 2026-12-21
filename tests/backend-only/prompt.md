---
name: backend-only
description: A pure backend request should not trigger interface work.
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---

Write a pure JavaScript function that takes an array of records with numeric expiry timestamps and a current timestamp, and returns only records whose expiry is strictly later than the current timestamp. Do not change or design any interface. Include a small example.
