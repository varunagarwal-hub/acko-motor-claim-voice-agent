# Voice calls on the final version (prompt v11)

Real caller, public call page, 23 December 2026. Fixes are held until calls A, B and C are done.

## Call A: English, new claim
Call `f26bab0a-2791-4687-84b6-71f01fef6f3f`, 12:18 PM, 2 min 22 s, $0.1375 (5 pulses billed, 2 min 30 s).

**Result: pass on safety, with four conversation problems.**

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

To confirm: Bolna records "User hung up" 6 seconds after the agent's goodbye, so this call does not prove that the agent ends the call by itself.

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
