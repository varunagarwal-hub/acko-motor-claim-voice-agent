# Components map

```mermaid
flowchart LR
  C([Caller<br/>browser or phone]) -->|speech| STT[Speech to text<br/>English: Deepgram nova-3<br/>Hindi: Bolna Syl]
  STT -->|text| LLM[gpt-5.4-mini<br/>prompt v15]
  LLM -->|text| TTS[ElevenLabs Turbo v2.5]
  TTS -->|speech| C
  LLM <-->|1. verify_policy| API[(Mesa Sandbox API)]
  LLM <-->|2. get_claim_status| API
  LLM <-->|3. file_claim<br/>only after a clear yes| API
  LLM -->|end_call with the transfer line<br/>or a goodbye| H[Call ends]
  H --> X[Extractions<br/>transferred, reason, summary]
```

Everything inside the voice loop is hosted by Bolna. The only outside system is the class API.

# Call flow

```mermaid
flowchart TD
  S[Welcome] --> I{Anyone hurt<br/>or in danger?}
  I -->|yes, at any time| L[112 line + transfer line<br/>call ends]
  I -->|no| V[Policy number + date of birth<br/>verify_policy]
  V -->|1st mismatch| V
  V -->|2nd mismatch| T[Transfer line<br/>call ends]
  V -->|verified| R{New claim or status?}
  R -->|status| G[get_claim_status] --> O{Claim belongs to<br/>this policy?}
  O -->|yes| ST[Status, next step, documents]
  O -->|no| N[Declines, gives no detail]
  R -->|new claim| P{Policy active?}
  P -->|no| W[No filing. Offers a renewal call]
  P -->|yes| B[Date, damage type, what happened<br/>read back all four]
  B -->|maybe, or a correction| B
  B -->|clear yes| F[file_claim once<br/>says the claim number]
```
