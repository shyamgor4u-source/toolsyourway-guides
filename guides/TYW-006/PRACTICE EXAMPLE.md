# Subscription reminders — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

```json
{
  "today": "2026-11-16",
  "window_days": 14,
  "subscriptions": [
    {
      "id": "A",
      "service": "Editing tool",
      "renewal": "2026-11-20",
      "amount": 999,
      "currency": "INR",
      "status": "active"
    },
    {
      "id": "B",
      "service": "Storage",
      "renewal": "2026-11-30",
      "amount": 5,
      "currency": "USD",
      "status": "active"
    },
    {
      "id": "C",
      "service": "Old plan",
      "renewal": "2026-11-10",
      "amount": 100,
      "currency": "INR",
      "status": "active"
    },
    {
      "id": "D",
      "service": "Cancelled plan",
      "renewal": "2026-11-18",
      "amount": 50,
      "currency": "INR",
      "status": "cancelled"
    }
  ]
}
```


Original source: guides/TYW-006/skill-source/tyw-subscription-reminders/references/demo-input.json. Keep the full skill folder and references together.
