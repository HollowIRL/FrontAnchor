# FrontAnchor evaluations

These cases compare the same requests with and without FrontAnchor using `claude plugin eval`. Each folder holds one case: `prompt.md` is the request and `graders/` holds the checks. The plugin manifest points the eval runner at this directory.

| Case | What it checks |
| --- | --- |
| `new-interface-vague` | A vague request still gets grounded research or a stated limitation, with no invented facts. |
| `local-fix-scope` | A one-line fix stays local and keeps the existing colors and fonts. |
| `no-fake-research` | Without web tools, the agent says it could not research instead of naming sites it never visited. |
| `brainstorm-levels` | `anchor-brainstorm` returns five distinct directions from Radical to Subtle without writing code. |
| `operational-queue` | A work tool gets filters, actions and an empty state instead of a marketing layout. |
| `palette-contrast-conflict` | An exclusive palette that fails contrast is reported instead of silently changed. |

## Run

From the repository root:

```bash
claude plugin eval .
```

The runner adds a baseline arm without the plugin and reports the score difference. Each case runs three times by default and every run uses your own Claude credential, so a full pass has a real cost. Use `--case <name>` to run one case, `--runs 1` for a quick check, and `--max-cost-usd` for a hard limit.

Results are written to `tests/results/`, which is ignored by Git. Record a summary of a run you want to keep, including the date, model and score delta, in a new Markdown file here.

## Graders

- `skill.md` in each case is an indicator of whether FrontAnchor loaded. It does not count toward the score in a two-arm run.
- `llm` graders read the final message, the trace or the written files and return pass or fail against the rubric in the file body.
- `file_exists` and `regex` graders check outputs without a model.

No results have been recorded yet. A higher score for the plugin arm supports a change; it does not prove that FrontAnchor improves design quality in general.
