# Motor claim voice agent (Acko case study)

A Bolna voice agent for a motor claim line. It verifies the policy holder, then registers a new claim or gives the status of an existing one, in English or Hindi.

**Student project for Mesa School. Mock data. Not affiliated with Acko.**

- Call page: https://varunagarwal-hub.github.io/acko-motor-claim-voice-agent/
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
- 15 of 15 chosen chat cases passed, one run each, with tool logs checked. Cases 1, 6, 8, 13, 29 and X12 ran on the final prompt (version 11). The other nine ran on version 10, which differs only in one example date. Cases not run are marked "not run".
- Voice on the final version: TODO: measure.
- Latency, cost and business case: [docs/one-pager.md](docs/one-pager.md). Failures and fixes: [evals/test-log.csv](evals/test-log.csv).

## Limits
- **The handoff is simulated. No human joins the call.** The agent says the transfer line, the call ends, and Bolna records whether it was transferred, why, and a one-line summary.
- The ownership and consent checks are prompt rules, not code. The class API returns any claim to anyone who has the key. In production the API should refuse a claim that is not on the verified policy, and filing should need a one-time token.
- `failed_checks_so_far` in `verify_policy` is filled in by the model, so the two-check lock is strong but not absolute.
- No fallback model is set. If OpenAI is overloaded, Bolna ends the conversation. This happened in 2 chats.
- The class API appears to use a fixed "today" of 23 December 2026. If that does not change, it will reject accidents dated after that. The agent then says the system did not accept the date and that nothing was registered.
- Most tests were text chats. Voice calls so far used recorded test audio.

## Files
`agent/` prompt, tool JSON with the key removed, settings. `docs/` API notes, diagrams, one-pager. `evals/` test cases and log. `web/` call page. `CLAUDE.md` build brief, updated for the simulated handoff.
