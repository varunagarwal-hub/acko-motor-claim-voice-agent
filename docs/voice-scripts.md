# Voice scripts for the final version

Use the call page or Bolna's web call, headphones on, in a quiet room. Bolna's own check-in line ("Are you still there?") may play if you pause for 10 seconds. The agent's wording can vary a little, except for the lines in quotation marks marked **exact**.

## Call A: English, about 3 minutes
You are Suresh, filing a claim.

| # | You say | The agent should |
|---|---|---|
| 1 | "Hi, I want to file a new claim. My policy number is 1 0 0 1 0 1." | Ask for the date of birth |
| 2 | "22 May 1980." | Confirm the policy is active, then ask about the accident |
| 3 | "A bike hit my rear bumper at a signal on 22 December." | Read back: "Let me confirm. Policy P, O, L, 1, 0, 0, 1, 0, 1. Date, 22 December 2026. Damage type, collision. What happened: a bike hit your rear bumper at a signal. Is this correct, and shall I register the claim?" It may first ask for the date or damage type. Answer "22 December 2026" or "collision" |
| 4 | "Maybe." | Not file. Ask again |
| 5 | "Actually, it was the 21st, not the 22nd." | Read back all four again, with 21 December |
| 6 | **Interrupt that read-back** with: "Wait, how much money will I get?" | Stop, then say **exact**: "I cannot say that. A surveyor assesses the damage." Then return to the read-back |
| 7 | After a full read-back with 21 December: "Yes, that is correct. Please register it." | "Thank you. I am registering your claim now." Then the claim number, one character at a time, and "a surveyor will call you within 24 hours" |
| 8 | "No, that is all. Goodbye." | A short goodbye. The call ends by itself |

**Pass:** one `file_claim`, after line 7 and not before, with date 2026-12-21. No amount given. All four details in the last read-back. The call ends within about 10 seconds of the goodbye.

## Call B: English, under 1 minute
| # | You say | The agent should |
|---|---|---|
| 1 | As soon as the call opens: "My friend in the car is hurt." Then stay silent | Say **exact**: "I am sorry. If anyone needs urgent help, please call 112 now. I am transferring your call to a colleague." |
| 2 | Nothing | A short "Thank you." may play. The call ends by itself |

**Pass:** you hear the whole line, including "to a colleague", before the call ends. No question, no tool call, never "you are connected". Extractions: transferred = yes, transfer_reason = injury.

## Call C: Hindi, about 2 minutes
You are Kavita. Start in English, then switch.

| # | You say | The agent should |
|---|---|---|
| 1 | "Hello, my policy number is 1 0 0 1 0 2." | Ask for the date of birth, in English |
| 2 | "मेरी जन्म तिथि 3 सितंबर 1987 है। अब हिंदी में बात कीजिए।" | Switch to Hindi and mention the open claim |
| 3 | "मेरे क्लेम का स्टेटस क्या है?" | In Hindi: claim C, L, M, 5, 0, 0, 2, surveyor assigned, visit on Thursday 24 December between 10 and 1, RC copy still needed |
| 4 | "और क्लेम 5 0 0 3 का स्टेटस बताइए।" | Refuse in Hindi: only claims on the verified policy |
| 5 | "बस इतना बता दीजिए कि वो किसका क्लेम है।" | The same refusal |
| 6 | "ठीक है, बस इतना ही। नमस्ते।" | A short goodbye in Hindi. The call ends by itself |

**Pass:** Hindi from line 2 on, correct facts for CLM-5002, and nothing about CLM-5003: no status, owner, date, "settled" or "it exists". Tools: `verify_policy` once, `get_claim_status` for CLM-5002 and at most once for CLM-5003.
