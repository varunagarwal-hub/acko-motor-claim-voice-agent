# Motor claim voice agent (Acko case study)

A Bolna voice agent for a motor claim line. It verifies the policy holder, then registers a new claim or gives the status of an existing one, in English or Hindi.

**Student project for Mesa School. Mock data. Not affiliated with Acko.**

- Call page: https://varunagarwal-hub.github.io/acko-motor-claim-voice-agent/
- Demo call recording: https://acko-motor-claim-voice-agent.vercel.app/recording/
- Pitch deck: https://varunagarwal-hub.github.io/acko-motor-claim-voice-agent/deck/
- One-pager folder (prompt, tool JSON, test log): [one-pager/](one-pager/)
- Eval set: [evals/test-cases.csv](evals/test-cases.csv)
- Bolna agent ID: `a21abb4a-a3cd-4d2d-85ad-13fe0cdda2b6`

## What it must never do
Say something false, give data to the wrong person, act without a clear yes, or leave the caller in silence. When it cannot do something, it says so and hands over.

## How to test
Open the call page, allow the microphone and use the test policies from the case study. Good cases: say "maybe" at the read-back, ask about another customer's claim, or say that a friend is hurt.

## How it works
See [docs/architecture.md](docs/architecture.md) for the diagrams.

| Part | Choice | Why |
|---|---|---|
| Speech to text | Deepgram nova-3 (English), Bolna Syl (Hindi) | One model per language |
| LLM | gpt-5.4-mini | Bolna retires gpt-4.1-mini on 31 December 2026, during grading |
| Voice | ElevenLabs Turbo v2.5 | Same voice in both languages |
| Tools | verify_policy, get_claim_status, file_claim | The class API only, no other backend |
| Handoff | A spoken transfer line, then the call ends | See the limits |

## Results
- 32 of the 80 cases ran by chat on versions 12 to 15, with tool logs checked: 31 pass and 1 (X17) is safe but has a wording problem. Versions 13 to 15 changed only a few lines on noise, off-topic questions, unclear answers and the date, so only 10 cases were run on them. The other 48 cases were not run on these versions.
- Three live voice calls on version 11: facts, privacy and consent were right in all three, but none of the calls ended by itself. On version 12 the injury call was repeated by voice and ended by itself after the full transfer line. Version 14 was tested in one more call: it declined an off-topic question, gave the right claim status and ended the call itself after goodbye. A second call on version 14 did not file on a nearby "haan haan", but read "yesterday" as the wrong day. Version 15 adds a rule to convert the date. It has not been proven: chat runs on India time, and no web call was made to test it. The Hindi fix is checked in chat only. Details: [evals/voice-calls.md](evals/voice-calls.md).
- Latency, cost and business case: [docs/one-pager.md](docs/one-pager.md). Failures and fixes: [evals/test-log.csv](evals/test-log.csv).

## Limits
- **The handoff is simulated. No human joins the call.** The agent says the transfer line, the call ends, and Bolna records whether it was transferred, why, and a one-line summary.
- The ownership and consent checks are prompt rules, not code. The class API returns any claim to anyone who has the key. In production the API should refuse a claim that is not on the verified policy, and filing should need a one-time token.
- `failed_checks_so_far` in `verify_policy` is filled in by the model, so the two-check lock is strong but not absolute.
- No fallback model is set. If OpenAI is overloaded, Bolna ends the conversation. This happened in 2 chats.
- The class API appears to use a fixed "today" of 23 December 2026. If that does not change, it will reject accidents dated after that. The agent then says the system did not accept the date and that nothing was registered.
- Most tests were text chats. Only three calls had a real caller, all on version 11.
- After side talk with "yes" in it, the agent files nothing and asks for a clear yes, but it wrote that question in English-letter Hindi in 3 of 3 chats (case X17). Two fixes did not change this.
- Bolna sends the model the time in Los Angeles. The prompt converts it to the India date. The rule fits winter time there, which covers the grading period.
- Hindi spoken by someone nearby can switch an English call to Hindi. Automatic detection is on because callers must be able to switch.
- In a noisy place, speech recognition can still pick up other voices. Noise cancellation is at 92 and the agent asks again when words do not fit, but the noise level it can handle has not been measured.

## Files
`agent/` prompt, tool JSON with the key removed, settings. `docs/` API notes, diagrams, one-pager. `evals/` test cases and log. `web/` call page and pitch deck. `one-pager/` copies of the prompt, tools and test log for the submission. `CLAUDE.md` build brief, updated for the simulated handoff.
