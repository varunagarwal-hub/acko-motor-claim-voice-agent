# One-pager: latency, cost, business case

Student project, mock data, not affiliated with Acko. Date: 23 December 2026.

## Tests
- By chat: 15 of 15 chosen cases passed once each. Six ran on the final prompt (version 11), nine on version 10, which differs only in one example date. Everything else was not run on the final version. All runs, with failures, are in `evals/test-log.csv`.
- Voice on the final version: TODO: measure (3 calls).

## Latency
| Measure | Value | Source |
|---|---|---|
| Caller stops to agent starts, median | 0.81 s | 9 turns, 5 web calls, versions 5 and 6, recorded test audio |
| Same, worst | 1.48 s | Same calls |
| Final version, real speech | TODO: measure | |
| verify_policy, median and worst | 0.19 s and 0.23 s | 10 direct API calls |
| get_claim_status, median and worst | 0.17 s and 0.20 s | 10 direct API calls |
| file_claim, median and worst | 0.18 s and 0.22 s | 10 direct API calls |

Nine turns is a small sample. The target was 20.

## Cost
| Call | Length | Real Bolna cost |
|---|---|---|
| New claim with a correction (7c2c2192) | 2 min 19 s | $0.138 |
| Claim status, wrong claim refused (7860440b) | 1 min 39 s | $0.110 |
| Text chat | | $0.003 to $0.011 |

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
