# Weekly review — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

```json
{
  "week_start": "2026-11-09",
  "week_end": "2026-11-15",
  "tasks": [
    {
      "id": "A",
      "title": "Deliver draft",
      "status": "done",
      "completed_on": "2026-11-12"
    },
    {
      "id": "B",
      "title": "Await feedback",
      "status": "blocked",
      "blocker": "Client response",
      "next_action": "Ask for review date"
    },
    {
      "id": "C",
      "title": "Edit sequence",
      "status": "open",
      "next_action": ""
    },
    {
      "id": "D",
      "title": "Older delivery",
      "status": "done",
      "completed_on": "2026-11-01"
    }
  ]
}
```


Original source: guides/TYW-002/skill-source/tyw-weekly-review/references/demo-input.json. Keep the full skill folder and references together.
