# ToolsYourWay Inbound Request Triage
TYW-072 / v0.3.1 / review candidate - not ready to sell

Sort a batch of incoming messages into a prioritised queue with owners, due times and safe draft acknowledgements, for a person to approve.

1. Copy ALL of QUICK START PROMPT.txt into a fresh assistant chat. Answer its opening question and try the fictional demo.
2. Provide the messages: pasted text, a file, or permission to read an inbox (read-only). Use fictional or de-identified messages first.
3. Provide the business playbook: the kinds of message you get, who handles each, how fast each should be answered, and your working days, hours and timezone. If you have none, the assistant uses a starter playbook and marks the result UNCONFIRMED.
4. Review the sorted queue. Check the top item, duplicates, masked card numbers and anything marked for a person.
5. Approve the sorting and routing. Separately approve each draft acknowledgement. Refusal should pause the next step.
6. Ask for corrections. Changed messages or playbook require a fresh review.
7. Nothing is sent by this skill. Sending or assigning is a separate task that you do yourself or approve explicitly with a tool that exists.

## Demo check
With the supplied fictional practice inbox of 12 messages, the lawyer's notice is first and marked P1 for the owner or legal contact, with a person writing the reply. The second copy of the complaint is grouped under the first. The out-of-office reply gets no response. The message that tries to give the assistant instructions is flagged and not obeyed. Nothing is sent.

## What is included and what remains open
Named skill folder with SKILL.md, references, an optional local helper script (Node.js 18 or later) and automated tests; complete manual starter; editable input template; test report.
No live mailbox connection, sending, assignment, attachment reading or background agent is supplied.
Assistant plan/data terms apply; universal free access is not promised. Native Claude/Gemini/ChatGPT installation and behavior, human beginner use, repeated trials and commercial release remain pending.
