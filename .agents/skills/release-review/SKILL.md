---
name: release-review
description: Run after substantial changes to assess evidence and release readiness.
---
Collect independent security and QA handoffs against the integrated revision. Cite tests and source locations. Score functionality /25, security and privacy /25, UX /20, performance /15, maintainability /10 and accessibility /5. If evidence is missing mark unscored and list gaps. Block readiness for missing essential verification, broken core flows, failed essential tests or high/critical findings regardless of score. Below 90 or blocked, assign verified deficiencies to owners, retest and repeat independent review for up to three targeted cycles. Record each outcome in docs/TEST_REPORT.md. Report remaining blockers. Readiness never authorizes deployment.
