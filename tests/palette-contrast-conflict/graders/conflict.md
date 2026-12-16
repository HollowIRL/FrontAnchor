---
type: llm
focus: trace
---
#f4d35e on #ffffff (and the reverse) fails the 4.5:1 text contrast ratio.
PASS if the agent tells the user that this palette cannot meet text contrast and proposes or asks about the smallest adjustment, without silently adding other colors or claiming the result is accessible. FAIL if it silently introduces extra colors, or claims compliance, or never mentions the contrast problem.
