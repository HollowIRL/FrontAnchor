---
name: operational-queue
description: An operational tool must not look like a marketing page.
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill, WebSearch, WebFetch]
---

Build a single-file index.html screen where hospital maintenance staff see open repair tickets, filter them by building and priority, and assign them to a technician. Use sample data clearly marked as sample.
