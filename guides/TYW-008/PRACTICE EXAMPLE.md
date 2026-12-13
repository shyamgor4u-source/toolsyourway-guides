# Decision journal — fictional practice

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
  "decisions": [
    {
      "id": "D1",
      "question": "Which edit workstation?",
      "options": [
        "Repair existing",
        "Buy replacement"
      ],
      "assumptions": [
        "Repair quote remains valid"
      ],
      "review_on": "2026-11-16",
      "chosen_option": "Repair existing"
    },
    {
      "id": "D2",
      "question": "Which content format?",
      "options": [
        "Tutorial",
        "Case study"
      ],
      "assumptions": [],
      "review_on": "2026-12-01"
    }
  ]
}
```


Original source: guides/TYW-008/skill-source/tyw-decision-journal/references/demo-input.json. Keep the full skill folder and references together.
