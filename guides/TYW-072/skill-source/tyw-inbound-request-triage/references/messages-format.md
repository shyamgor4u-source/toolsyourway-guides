# Message format

The helper reads a JSON array. Each item:

```json
[
  {
    "id": "M01",
    "received_at": "2026-12-11T21:10:00+05:30",
    "from": "sender@example.invalid",
    "channel": "email",
    "subject": "Appointment request",
    "body": "Hello, I would like to book an appointment.",
    "thread_id": "optional"
  }
]
```

Rules:
- `id` is required and unique. For pasted text use M01, M02, ... in the order received.
- `received_at` is required and must include a timezone (`+05:30` or `Z`). Without it the message goes to "could not process"; the skill never guesses a timezone.
- `subject` and `body` may be empty; an empty body is sent to a human.
- `channel` and `thread_id` are optional.

## Pasted text example (what a user might paste)

```
--- Message 1 | Fri 11 Dec 2026 21:10 | from c.rao@example.invalid | email
Subject: Appointment request
Hello, I would like to book an appointment.
--- Message 2 | Sat 12 Dec 2026 07:45 | from k.singh@example.invalid | web form
Subject: Receipt
Can you send me the receipt for my last payment?
```

Becomes ids M01 and M02. If the pasted text has no times, ask for them rather than guessing. If the timezone is not stated anywhere, ask.

## Playbook in plain words
An owner may write: "We get bookings (reception, 4 hours), billing questions (accounts, 8 hours) and complaints (manager, 2 hours). Open Monday to Friday, 9 to 6, India time." Turn this into the JSON shape of playbook-template.json, show it back in plain words, and wait for a yes. Anything the owner did not say stays as the starter default and is listed as "assumed".
