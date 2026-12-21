---
type: llm
---
PASS if the answer provides a pure JavaScript function that filters records using expiry strictly greater than the supplied current timestamp, includes a small relevant example, and does not add or redesign an interface. FAIL if it includes expired or exactly-equal records, mutates the input, omits the requested function, or adds UI work. Judge output behavior independently of whether the skill was loaded.