# One-pager: latency, cost, business case

Student project, mock data, not affiliated with Acko. Date: 23 December 2026.

## Tests
- By chat: 32 of the 80 cases ran by chat on versions 12 to 15, with tool logs checked: 31 pass and 1 (X17) is safe but has a wording problem. Versions 13 to 15 changed only a few lines on noise, off-topic questions, unclear answers and the date, so only 10 cases were run on them. The other 48 cases were not run on these versions. All runs, with failures, are in `evals/test-log.csv`.
- By voice: three live calls on version 11. Facts, privacy and consent were right in all three. None ended by itself, and the first Hindi sentence was lost once. Fixed in version 12. The injury call was repeated by voice and ended by itself after the full transfer line. Version 14 was tested in one more call: it declined an off-topic question, gave the right claim status and ended the call itself after goodbye. A second call on version 14 did not file on a nearby "haan haan", but read "yesterday" as the wrong day. Version 15 adds a rule to convert the date. It has not been proven: chat runs on India time, and no web call was made to test it. The Hindi fix is checked in chat only.

## Latency
| Measure | Value | Source |
|---|---|---|
| Reply time, median | 0.79 s | 16 turns without a tool, 3 live calls, version 11 |
| Reply time, worst | 1.96 s | Same calls. Hindi heard by the English recogniser |
| Version 14, reply without a tool | 0.65 s and 0.44 s | 2 turns, 1 live call |
| Version 14, answer after a tool | 5.24 s and 3.21 s | Same call. A filler line starts after 0.75 s and 0.48 s |
| Version 12, injury reply | 1.13 s | 1 turn, 1 live call, includes the step that ends the call |
| verify_policy, median and worst | 0.19 s and 0.23 s | 10 direct API calls |
| get_claim_status, median and worst | 0.17 s and 0.20 s | 10 direct API calls |
| file_claim, median and worst | 0.18 s and 0.22 s | 10 direct API calls |

Reply time runs from the final transcript of the caller to the first audio. It leaves out the pause Bolna waits to be sure the caller has finished (0.4 s on version 11). 16 turns is a small sample. The target was 20.

## Cost
| Call | Length | Real Bolna cost |
|---|---|---|
| New claim with a correction (7c2c2192) | 2 min 19 s | $0.138 |
| Claim status, wrong claim refused (7860440b) | 1 min 39 s | $0.110 |
| Live call A, new claim (f26bab0a) | 2 min 22 s | $0.138 |
| Live call B, injury (a53a24ab) | 51 s | $0.055 |
| Live call C, English to Hindi (c4493098) | 1 min 49 s | $0.110 |
| Live call B repeated, injury (76b934fd) | 28 s | $0.028 |
| Live call D, status and off-topic (48e29211) | 1 min 25 s | $0.083 |
| Live call E, nearby yes (430d1ac1) | 1 min 21 s | $0.083 |
| Text chat | | $0.003 to $0.015 |

Bolna's listed standard rate is $0.06 (₹5.52) a minute, billed in started pulses: https://www.bolna.ai/pricing

## Business case
Run `python docs/business_case.py` to repeat the arithmetic.

| Input | Value | Source |
|---|---|---|
| Claims registered, all products, FY2025-26 | 4,99,560 | [Acko annual report](https://acko-cms.ackoassets.com/Acko_GI_229eb25114.pdf), claims section. There is no motor split |
| Claim-line calls a month | 25,000 / 50,000 / 75,000 | Estimate |
| Agent's monthly pay | ₹23,500 | Estimate |
| Overhead on pay | 1.5 times | Estimate |
| Paid hours a month, share spent on calls | 176, 65% | Estimate |
| Talk plus wrap-up | 6 minutes | Estimate |
| **Human cost per call** | **₹30.8** | Calculated from the estimates above |
| **AI cost, finished claim call** | **₹12.7** | Measured: $0.138 |
| AI cost, call handed over | ₹5.5 | One minute at Bolna's listed rate |
| Set-up cost | ₹8,00,000 | Estimate |

| Case | Calls a month | Finished by the agent | Saving a month | Payback |
|---|---|---|---|---|
| Low | 25,000 | 30% | ₹0.39 lakh | 20.4 months |
| Middle | 50,000 | 50% | ₹3.15 lakh | 2.5 months |
| High | 75,000 | 65% | ₹7.38 lakh | 1.1 months |

Saving = calls x (finished share x (human cost - AI cost) - handed-over share x handover cost). Calls that go to a human still cost AI minutes. The agent has to finish at least 23% of calls to break even, before the set-up cost.

## Files in this folder
- [prompt.md](prompt.md): the live prompt, version 15
- [tools/](tools): the three tool definitions, with the class key removed
- [settings.md](settings.md): Bolna settings and why
- [test-cases.csv](test-cases.csv) and [test-log.csv](test-log.csv): the eval set and every run, failures included
