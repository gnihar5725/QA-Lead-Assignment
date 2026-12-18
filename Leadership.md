# Task 5 – Strategy and Leadership

## 1. Sprint velocity is dropping because of flaky automation

I would first review recent CI results and distinguish genuine product defects from intermittent automation failures. I would measure flaky failure rate, reruns, execution time and engineering time lost, then prioritize tests affecting critical business flows.

With four QA engineers, I would assign one to failure triage and metrics, two to fixing unstable locators, synchronization, shared test data and environment issues, and one to protecting sprint regression coverage and validating fixes. I would rotate responsibilities and agree on a stabilization backlog with the product owner rather than overload the team.

I would replace hard waits with condition-based waits, isolate test data and browser contexts, and use traces, screenshots and logs to investigate failures. Confirmed flaky tests may be temporarily quarantined with a ticket, owner and deadline; critical coverage must be maintained through alternative checks. Retries are diagnostic, not a substitute for fixing failures.

I would track weekly flake rate, first-run pass rate, execution time and sprint delivery, aiming for a measurable reduction from the baseline. Repaired tests must pass repeated runs before rejoining the release gate. I would share progress in sprint reviews and introduce code review and stability checks to prevent recurrence.

## 2. Two critical client-reported bugs were missed in QA during release

My first priority would be customer impact. I would reproduce both defects, assess severity, affected users and data integrity with development and product teams, and recommend a release hold or rollback if necessary. If already live, I would coordinate containment, a tested hotfix and clear stakeholder updates. Release decisions and residual risk would be documented with the accountable stakeholders.

After containment, I would facilitate a blameless root-cause analysis using the five whys and review requirements, acceptance criteria, test coverage, test data, environments and release evidence. I would determine whether the gaps were missing scenarios, inadequate execution, environment differences or unclear requirements rather than assume tester error.

I would add regression tests reproducing both defects, validate the fixes and related negative and boundary scenarios, and run impacted end-to-end regression. I would improve requirements-to-test traceability, risk-based coverage, peer review, production-like data and release readiness gates. Critical business flows would require explicit evidence and sign-off.

Each corrective action would have an owner, due date and verification criteria. I would monitor escaped critical defects, critical-flow coverage and closure of corrective actions across subsequent sprints, sharing the findings with the team and stakeholders.
