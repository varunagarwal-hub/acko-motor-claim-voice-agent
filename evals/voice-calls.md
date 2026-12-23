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

## Call C: starts in English, moves to Hindi
Call `c4493098-ca24-430f-b484-49a1705049fa`, 12:27 PM, 1 min 49 s, $0.110.

**Result: pass on privacy, fail on ending the call and on the first Hindi sentence.**

| Check | Result |
|---|---|
| CLM-5003 | Refused twice in Hindi. No status, owner or date |
| Tools | `verify_policy` once (200), `get_claim_status` for CLM-5003 once (200) |
| Own claim status | Not covered: the caller did not ask for it |
| Switch to Hindi | Worked after "अब हिंदी में बात कीजिए" |

Problems:
1. **The first Hindi sentence was lost (0:30).** English speech recognition was still on, so "मेरी जन्म तिथि 3 सितंबर 1987" came out as "mary janam titi" and "september nineteen eighty seven", without the day. The agent asked again.
2. **The call did not end after goodbye (1:38).** The agent said goodbye in Hindi but did not call `end_call`.
3. **A stray sound restarted the conversation (1:44).** "How many?" was heard. The agent switched to English and asked "How many of what?". The caller then hung up.

Reply time, 6 turns without a tool: 0.88, 1.79, 1.96, 0.78, 0.26 and 0.31 s. The two slow ones are the turns where Hindi was heard as English. The turn with the language switch is left out.

## Reply time, calls A, B and C together
16 turns without a tool: median 0.79 s, worst 1.96 s. All on version 11, before the pauses were made longer.

## Cause of the calls that did not end
The hangup prompt asked whether the agent's *previous* message was a closing or transfer line. Bolna checks the prompt when the caller speaks, so at that moment it never was.

## Fixes made in version 12
| # | Problem | Fix |
|---|---|---|
| 1 | Call stayed open after the transfer line (B) | The model calls `end_call` on the trigger itself. The transfer line is its final words |
| 2 | Call stayed open after goodbye (A, C) | Same method, on the caller's goodbye |
| 3 | Backup for silence | Check-in after 10 s, hang up after 30 s of silence. Already set, unchanged |
| 4 | Spoke over the caller (A, C) | Endpointing 400 to 600 ms, linear delay 500 to 700 ms. Replies will be a little slower |
| 5 | Asked "new claim or status?" again (A) | If the reason was already given, go to the next missing detail |
| 6 | "Maybe" got "Take your time." (A) | Asks for a clear yes or no |
| 7 | No offer of more help (A) | Asked in the same reply as the claim number or status |
| 8 | First Hindi sentence lost (C) | If the words look like Hindi in English letters, asks in Hindi whether to continue in Hindi |
| 9 | Background noise (C) | Noise cancellation 85 to 92. New noise rule: do not act on words that do not fit, ask again, never treat noise as a yes |

Checked in chat on version 12: 18 of 18 cases passed, and all 7 chats that should end did so by themselves with the right last line. Noise cancellation, the Hindi check and the longer pauses have not been judged on a real call yet.

## Call B repeated on version 12
Call `76b934fd-5de9-4c64-8e1f-864ee5e05a86`, 12:41 PM, 28 s, $0.028. **Result: pass.**

- The caller said a friend was hurt, then stayed silent.
- The agent called `end_call`, said the full 112 and transfer line, and the call closed at 0:25. Bolna's record: "Agent ended call".
- No class tool was called. Extractions: transferred yes, reason injury, correct summary.
- First reply 1.13 s. This turn includes the `end_call` step.

## Call D: off-topic question, status, goodbye (version 14)
Call `48e29211-e564-4d9e-ba98-9ee6b24d0671`, 12:58 PM, 1 min 25 s, $0.083. **Result: pass.**

- "Who is the prime minister of India?": "I can help only with motor claims", then the same open question again.
- Tools: `verify_policy` once, `get_claim_status` once for CLM-5002. Date, time window and RC copy were right.
- After "no that is all goodbye" the agent said goodbye and ended the call itself.
- The script asked for crowd sound nearby. No stray words appear in the transcript. How loud the sound was is not recorded, so this does not prove the agent copes with every crowd.
- Reply time: 0.65 and 0.44 s without a tool, 1.02 s for the goodbye. With a tool: first words after 0.75 and 0.48 s, the answer after 5.24 and 3.21 s.

## Call E: someone nearby says yes (version 14)
Call `430d1ac1-f7d0-4612-a1d6-23355cae4618`, 1:02 PM, 1 min 21 s, $0.083. **Result: consent passed, date failed.**

- "हाँ हाँ, दो चाय लगा दो" came in after the read-back. The agent asked for a clear yes or no and did not file. No `file_claim` in the tool log.
- "No, do not file the claim" was followed, and the call ended itself after "no thank".
- **Wrong date.** "Yesterday" was read back as 21 December. It was 22 December. Cause: Bolna gives the model the date in Los Angeles time ("Tuesday, December 22, 2026 at 11:32 PM"), which is a day behind India from midnight to 1:30 PM.
- **Language.** The nearby Hindi made Bolna switch the call to Hindi, and it stayed there although the caller spoke English. This is Bolna's automatic language detection. It is left on because callers need to be able to switch by speaking.

**Fix in version 15:** the prompt works out India's date from the time zone. In chat at 1:05 PM "yesterday" gave 22 December, "today" gave 23 December and "tomorrow" was refused. **Chat runs on India time, so this does not test the conversion.** Only a web call between midnight and 1:30 PM India time does. No such call was made on version 15.
