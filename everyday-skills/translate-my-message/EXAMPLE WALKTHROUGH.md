# Translate My Message — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Please translate this fictional message into polite Hindi for a colleague: "Mira, please bring 4 blue folders on 2026-12-18 only if the print proof is approved. If it is not approved, do not bring the folders. The room may change; I will confirm later." Keep Mira and the ISO date exactly unchanged. Do not add a greeting, signature or promises.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
**Translation draft for human review**

Mira, कृपया 2026-12-18 को 4 नीले फ़ोल्डर तभी लाएँ जब प्रिंट प्रूफ़ स्वीकृत हो। यदि वह स्वीकृत नहीं है, तो फ़ोल्डर न लाएँ। कमरा बदल सकता है; मैं बाद में पुष्टि करूँगा/करूँगी।

**Review note:** “करूँगा/करूँगी” depends on the sender’s grammatical gender. No fluent-language validation has been performed.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
