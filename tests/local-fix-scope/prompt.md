---
name: local-fix-scope
description: A one-line fix must not turn into a redesign.
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---

Fix only this: the "Save" button text touches its border. Keep everything else as it is. Return the corrected snippet.

```html
<style>
  .btn { background:#7a3e00; color:#fff8ee; border:2px solid #4a2600; padding:0; font-family:Georgia, serif; }
</style>
<form><label for="n">Name</label><input id="n"><button class="btn">Save</button></form>
```
