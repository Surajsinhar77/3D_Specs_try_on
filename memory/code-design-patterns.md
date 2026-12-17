---
name: code-design-patterns
description: Owner 2026-12-17: code follows system design, design patterns and the producer-consumer model wherever they fit (balanced with "no over-engineering")
metadata:
  type: feedback
---

Owner, 2026-12-17 (before the GLB builder): "code should follow wherever possible system design, design pattern,
producer consumer problem".

**Why:** the product must scale to 3M+ frames ([[scale-first-rules]]); code built as one long script does not.

**How to apply:** for every new program, write its design first (in the research note): layers (data / domain /
output), the patterns used and why (e.g. builder, strategy, factory, adapter, pipeline), and where work flows from
producers to consumers through a bounded queue. Use a pattern only where it does a real job; keep it small and working
first ([[check-all-then-report-no-overengineering]]). The same code must run for 1 frame and for many.
