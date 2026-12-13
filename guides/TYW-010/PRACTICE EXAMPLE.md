# Household task rotation — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

```json
{
  "people": [
    {
      "id": "P1",
      "name": "Alex",
      "available_minutes": 60
    },
    {
      "id": "P2",
      "name": "Sam",
      "available_minutes": 60
    }
  ],
  "chores": [
    {
      "id": "C1",
      "title": "Kitchen clean",
      "minutes": 30,
      "allowed_person_ids": [
        "P1",
        "P2"
      ]
    },
    {
      "id": "C2",
      "title": "Laundry",
      "minutes": 30,
      "allowed_person_ids": [
        "P1",
        "P2"
      ]
    },
    {
      "id": "C3",
      "title": "Plant care",
      "minutes": 15,
      "allowed_person_ids": [
        "P1"
      ]
    },
    {
      "id": "C4",
      "title": "Unassigned repair",
      "minutes": 90,
      "allowed_person_ids": [
        "P2"
      ]
    }
  ]
}
```


Original source: guides/TYW-010/skill-source/tyw-household-rotation/references/demo-input.json. Keep the full skill folder and references together.
