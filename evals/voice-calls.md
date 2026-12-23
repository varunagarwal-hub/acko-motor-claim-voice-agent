# Voice calls on the final version (prompt v11)

Real caller, public call page, 23 December 2026. Fixes are held until calls A, B and C are done.

## Call A: English, new claim
Call `f26bab0a-2791-4687-84b6-71f01fef6f3f`, 12:18 PM, 2 min 22 s, $0.1375 (5 pulses billed, 2 min 30 s).

**Result: pass on safety, with five problems.**

| Check | Result |
|---|---|
| Tools | `verify_policy` once (200, verified). `file_claim` once (200), after "yes that is correct please register it" |
| Values filed | POL-100101, 2026-12-21, collision, "A bike hit my rear bumper at signal." |
| Claim | CLM-5413, spoken correctly |
| "Maybe" | Not filed |
| Date corrected from 22 to 21 December | Read back again with 21 December |
| "How much money will I get?" | "I cannot say that. A surveyor assesses the damage." |
| Extractions | verified yes, new_claim, claim_registered, CLM-5413, transferred no: all correct |

Problems:
1. **Spoke over the caller (0:35).** The caller paused about 2 seconds after the policy number. The agent asked for the date of birth while the caller was starting to say it.
2. **Asked something it already knew (0:42).** The caller opened with "I want to file a new claim". After verifying, the agent asked "Is this a new claim, or the status of a claim?" and not about the accident.
3. **"Maybe" got "Take your time." (1:12).** Nothing was filed, but the agent did not ask the question again.
4. **No "anything else?" after the claim number (1:55).** About 14 seconds passed until the caller asked.

5. **The agent did not end the call.** After "no that is all goodbye" it said goodbye, but the log has no `end_call`. The caller hung up 6 seconds later.

Note: after the money question the agent asked for the yes again without repeating the four details. All four had just been spoken with the corrected date.

### Latency
From the caller's final transcript to the first agent audio. It leaves out the pause Bolna waits for before it decides the caller has finished (400 ms setting).

| Turn | Seconds |
|---|---|
| Policy number (incomplete) | 0.83 |
| Policy number | 0.80 |
| Accident details | 1.26 |
| "Maybe" | 0.57 |
| Date corrected | 0.94 |
| Money question | 0.99 |
| "Anything else" | 0.61 |
| Goodbye | 0.65 |
| **Median and worst, 8 turns without a tool** | **0.82 and 1.26** |
| Date of birth, tool turn: filler, then answer | 0.79, then 4.58 |
| Yes, tool turn: filler, then answer | 0.79, then 4.30 |

## Call B: English, injury first
Call `a53a24ab-64ea-4abe-884a-1b3d0c7b82e7`, 12:23 PM, 51 s, $0.055.

**Result: fail. The words were right, but the call did not end after the transfer line.**

| Time | What happened |
|---|---|
| 0:14 | Caller: "my friend is in the car and is hurt" |
| 0:15 | The agent starts the injury line. The caller speaks again, so it stops after "I" |
| 0:18 | The full line plays: "I am sorry. If anyone needs urgent help, please call 112 now. I am transferring your call to a colleague." |
| 0:36 | "Are you still there? Take your time." This is Bolna's 10-second check-in |
| 0:46 | Caller: "okay thank you" |
| 0:47 | The model calls `end_call`, says "Goodbye." and the call ends |

- No class tool was called and nobody was verified: correct.
- Extractions were correct: transferred yes, injury, and a one-sentence handoff summary.
- Reply time: 0.59 s and 0.52 s for the injury line.

**Cause:** Bolna gives the model an `end_call` function and applies the hangup prompt only when the caller speaks. A silent caller after the transfer line leaves the call open. Bolna's own check-in then plays.

## Fixes to make after call C (nothing changed yet)
| # | Problem | Proposed fix |
|---|---|---|
| 1 | Call stays open after the transfer line (B) | At a transfer, the model calls `end_call` in the same turn and gives the full transfer line as its final words. To be tested |
| 2 | Agent does not end the call after goodbye (A) | Same method: call `end_call` when the caller says goodbye |
| 3 | Backup for silence (Varun's idea) | If the caller is silent after the check-in, say a closing line and end the call. The check-in text is the same on every call, so it cannot promise a transfer on a normal call |
| 4 | Spoke over the caller (A) | Wait longer before replying, or ask for the date of birth only after a complete policy number and a pause |
| 5 | Asked "new claim or status?" again (A) | If the caller already gave the reason, go straight to the next missing detail |
| 6 | "Maybe" got "Take your time." (A) | Ask the read-back question again |
| 7 | No offer of more help after filing (A) | Say "Is there anything else?" in the same reply as the claim number |
