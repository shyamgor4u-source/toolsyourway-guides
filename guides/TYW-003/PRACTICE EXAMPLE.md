# Time blocking — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

```json
{
  "date": "2026-11-16",
  "time_zone": "Asia/Kolkata",
  "windows": [
    {
      "start": "09:00",
      "end": "10:00"
    },
    {
      "start": "10:30",
      "end": "11:30"
    }
  ],
  "tasks": [
    {
      "id": "A",
      "title": "Client edit",
      "duration_minutes": 45,
      "priority": 5,
      "status": "open"
    },
    {
      "id": "B",
      "title": "Invoice",
      "duration_minutes": 30,
      "priority": 4,
      "status": "open"
    },
    {
      "id": "C",
      "title": "Long export check",
      "duration_minutes": 90,
      "priority": 3,
      "status": "open"
    },
    {
      "id": "D",
      "title": "Await feedback",
      "duration_minutes": 20,
      "priority": 5,
      "status": "blocked"
    }
  ]
}
```


Original source: guides/TYW-003/skill-source/tyw-time-blocking/references/demo-input.json. Keep the full skill folder and references together.
