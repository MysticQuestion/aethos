# Aethos Intelligence Engine v1 — integration release contract

Status: planning and integration branch; no production promotion authorized by this document.
Base: aethos/prototype-canonical-baseline-20261119 (33a894be09d15404a9dffb7f3eb28eabc5a77e0a).
Preserve the original HTML reference, its SHA-256 and license notices; the baseline branch contains documentation and fixtures, not the complete HTML source.

## Scope
One canonical product and chart contract shared by the Mystic Sage interface, report generator and eventual conversational Astro Bot. Supported systems are Western tropical astrology, Vedic sidereal astrology, Human Design, BaZi, numerology, and Maya calendrical interpretation; live transits are a separately dated module. Tarot/Sabian and modern Dreamspell are separately labeled optional interpretive traditions, not substitutes for Maya calendrical practices.

## Phase 1 — verified calculation adapters (no AI credentials required)
- Recover the original HTML, verify its recorded hash and preserve it outside public source control until redistribution rights are established.
- Extract adapters with stable schema and deterministic inputs; no invented birth time/location, no silent demo fallback. Fix DST gaps/repeats and Vimshottari antardasha sequencing.
- Maya module: traditional Tzolk'in (13 coefficients, 20 named days), Haab', Calendar Round, Long Count, explicit GMT correlation and day-boundary convention; distinguish living Chol Q'ij traditions and modern Dreamspell. Independently test reference dates, leap days, timezone boundaries, pre-epoch dates and 260/365-day cycles. Prototype Kin 160/Yellow Sun at 2012-12-21 is a legacy fixture to investigate, not an authoritative traditional result. Smithsonian reference: https://maya.nmai.si.edu/calendar/calendar-system
- Run independent reference comparisons per system; withhold unverified fields. Review calculation licenses and source attribution.
- Versioned ChartBundle: canonical civil birth input and UTC, location provenance and time confidence; system outputs, engine/version/method, units, source references, warnings and eligibility; stable fact IDs, input hash, separate as-of instant for time-dependent results. Exclude unnecessary personal identifiers from AI requests.

## Phase 2 — reconciliation and model contracts (no live AI credentials required)
- Build normalized symbolic evidence objects and versioned, attributed Mystic Sage interpretive corpus; retrieve per theme and tradition. Do not treat symbolic correlations as empirically established traits or invent agreement.
- Reconcile evidence into convergence, complementarity, tension, distinct scope and insufficient evidence. Preserve tradition-specific meanings and source fact IDs.
- Define SynthesisProvider interface for structured analyses with model provenance, output schema, budget, deadline and refusal/retry semantics. Inject deterministic mock provider in CI only; never sell mock reports.
- Use separate reasoning passes for system analyses, thematic reconciliation and editorial synthesis; validate all chart claims against immutable facts. Distinguish calculated values from interpretation and uncertainty. Reject unsupported factual claims and clinical diagnoses.
- Provide primary and secondary provider adapters with identical schema; use mock fixtures until approved server-side credentials exist. Pin model IDs at release and evaluate fallback quality, latency and cost.

## Phase 3 — report and conversation delivery
- Shared chart bundle powers both $4.99 Essential and $29 Master Report (pricing proposals; configurable), and a conversational Astro Bot with read-only tools over the authorized user's chart, dated transits and retrieved interpretation sources.
- Implement durable, resumable report jobs, bounded retries, idempotent job and payment processing, private storage, ownership enforcement, signed download URLs, and order access recovery.
- Generate and validate complete reports before payment when feasible, with pre-payment abuse controls; otherwise disclose fulfillment timing and provide recovery/refunds. Never silently downgrade AI synthesis to mock output.
- Test PDF page integrity, section coverage and fact consistency; test payment events and worker failure before live billing.

## Phase 4 — connect live services and release
- Configure secrets in deployment/worker environment, never in Git or browser bundles: OPENAI_API_KEY and/or other approved model provider credentials; payment processor secret and webhook signing secret; scoped storage/database secrets as needed. Separate preview and production credentials and data. Do not require a ChatGPT subscription for customers.
- Set approved models, usage limits, alerts and provider-specific budgets; check actual billing, quotas, latency and representative report quality. Consent, retention and privacy controls apply to external AI processing.
- Require chart regression tests, source-based Maya validation, structured-output and hallucination tests, cross-user isolation, failure recovery, concurrent jobs, mobile UX and test-mode checkout-to-download before release.
- Open reviewed PR into main only after release gates pass, then promote the verified deployment. Never merge API keys. Never expose paid documents before verified entitlement.

## Work order
1. Recover prototype and establish ChartBundle contracts and Maya validation fixtures.
2. Connect verified adapters and prevent demo fallback.
3. Implement reconciliation evidence model and synthesis provider contract with tests.
4. Build report pipeline and read-only chart-aware Astro Bot tools.
5. Configure live credentials in isolated preview and run full commercial release tests.
6. Review and promote, with rollback and monitoring.

No test outcomes, completed runtime features or live payment readiness are implied by this document.
