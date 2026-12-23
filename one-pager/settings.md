# Live agent settings (Bolna)

Agent: Acko Motor Claim Agent, ID `a21abb4a-a3cd-4d2d-85ad-13fe0cdda2b6`. Prompt: `prompt.md` (version 15, 23 December 2026).

| Area | Setting | Why |
|---|---|---|
| Engine | Cascaded, India routing, $0.06 per minute shown | Every step can be read in the log |
| Welcome | "Hello, this is Acko's AI claim assistant, on a recorded line. You can speak in English or Hindi. If anyone is hurt, tell me right away. To begin, what is your policy number?" | Invites an injury before anything else |
| LLM | OpenAI gpt-5.4-mini, 400 tokens, verbosity Low, reasoning effort Low, temperature locked at 1 | Bolna retires gpt-4.1-mini on 31 December 2026, in the middle of grading |
| Languages | English (default) and Hindi, switched when requested or detected | The case asks for both |
| Speech to text | English: Deepgram nova-3. Hindi: Bolna Syl. Hindi VAD threshold 0.6. Keywords: Acko, POL, CLM, policy, claim, surveyor, RC copy | Better recognition of IDs |
| Voice | ElevenLabs Turbo v2.5. English: Tripti, Data-Trained Customer Care. Hindi: Tripti, Calm and Clear | One voice in both languages |
| Timing | Endpointing 600 ms, linear delay 700 ms, interrupt after 2 words | Callers pause inside a policy number, and at 400/500 the agent spoke over a caller |
| Silence | Check-in after 10 s, hang up after 30 s, longest call 600 s | A roadside caller needs time |
| Calling | Noise cancellation on (92), ambient noise none | Office sound was on by default |
| Tools | verify_policy, get_claim_status, file_claim | All send `X-Mesa-Soft-Errors: 1`. No Transfer Call tool and no phone number |
| Final call message | English "Thank you." Hindi "धन्यवाद।" | Bolna speaks it at hangup, so it must also fit after an injury line |
| Extractions | verified, call_reason, outcome, claim_id, transferred, transfer_reason, handoff_summary, renewal_callback_requested, language. Model: GPT 5.4 Mini | The handoff record |

## Handoff (simulated)
The agent says one line and the call ends. The three extractions `transferred`, `transfer_reason` and `handoff_summary` record it. No human joins.

- Normal: "I am transferring your call to a colleague now."
- Injury or danger: "I am sorry. If anyone needs urgent help, please call 112 now. I am transferring your call to a colleague."
- Hindi: "मैं अभी आपकी कॉल हमारे साथी को ट्रांसफ़र कर रही हूँ।"
- Hindi, injury: "मुझे अफ़सोस है। अगर किसी को तुरंत मदद चाहिए, तो अभी एक एक दो पर कॉल कीजिए। मैं आपकी कॉल हमारे साथी को ट्रांसफ़र कर रही हूँ।"

## Hangup prompt
Decide on the caller's latest message, and end the call in this same turn, without waiting for another message, if one of these is true. (1) TRANSFER: a person is hurt or in danger, the caller disputes a claim decision, two identity checks have failed, or the caller asks for a human or accepts the offer of a colleague. Your final words must be the full transfer line from your instructions. For injury or danger, use the full injury line with 112. Never say only goodbye. (2) FINISHED: the caller says goodbye, or says they need nothing else after their request is done. Your final words are one short closing line. In every other case do not end the call. Do not end it while a question, a read-back or a tool call is open, when the caller answers or corrects a read-back, when the caller says that no one is hurt, or because of background noise.

Bolna checks this only when the caller speaks, so it must act on the caller's message and not wait for the next one.

## Known limits
- Noise cancellation removes background noise. Bolna does not document any way to follow one speaker, so other voices nearby can still be heard. The prompt handles those: it ignores words that do not fit and never takes side talk as a yes.
- The hangup straight after the transfer line works by voice in one injury call (76b934fd). The hangup after a goodbye works by voice in one call (48e29211).
- When the model calls a tool, Bolna drops any text the model wrote with it. Only the tool's own message is spoken.
- An earlier version used Bolna's Transfer Call tool. On a web call it returned `unsupported transfer provider freeswitch` (call f41718d1).
- No fallback model is set. Two chats ended when OpenAI returned `server_is_overloaded`.
