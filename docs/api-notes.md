# API probe notes (23 December 2026, class key removed)

Raw output: `api-probe-raw.txt`. Base URL: `https://api-production-ace1b4c4.up.railway.app/v1`

| Probe | Result |
|---|---|
| /health | 200. Sandbox dates: exam = 2026-12-23, clinic = 2026-12-16 |
| Suresh, Kavita, Mohan verified | 200. Suresh and Mohan: `open_claims` empty. CLM-5003 (settled) is not listed for Suresh. |
| Wrong date of birth | 200, `verified: false` |
| POL-999999 | 404 POLICY_NOT_FOUND |
| 5-digit policy; date as 03-09-1987; missing dob | 422 BAD_REQUEST with `field` (not a failed check) |
| CLM-5002 / CLM-5003 / CLM-9999 | 200 / 200 settled / 404 |
| file_claim valid, today, 2019 | 200. The API accepts very old dates. |
| Same claim sent twice | Same claim number both times |
| Future date | 422: "in the future (sandbox today is 2026-12-23)" |
| dent / lapsed / empty description | 422 / 409 / 422 |
| Apostrophe, double quote, Hindi text | 200, all accepted |
| Wrong key | 401 |
| Header `X-Mesa-Soft-Errors: 1` on CLM-9999 | 200 with the same error body plus `status: 404`. It works here. |

Time per call from Varun's laptop, 10 calls each (seconds):

| Tool | Median | Worst |
|---|---|---|
| verify_policy | 0.187 | 0.226 |
| get_claim_status | 0.166 | 0.195 |
| file_claim | 0.175 | 0.223 |

## Risk: the sandbox date
The API checks future dates against its own "sandbox today". The clinic pack still says 16 December, so this
date looks fixed per exam. If it stays at 23 December, a grader who calls in January and reports an accident
on 5 January will get a 422 from the API, although the date is not in the future. The prompt handles this:
the agent says the system did not accept the date, the claim is not registered, and offers a colleague.
Not confirmed with the exam team.
