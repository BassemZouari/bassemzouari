# Upstream contributions

Selected investigations, proposed repairs and issue evidence from software I use. The links point to the public contribution itself. Candidate repairs and open pull requests are not merged or released fixes.

[Back to profile](../README.md)

Status reviewed: 11 December 2026.

## Protocols and execution reliability

### Codex ACP / ACPX — structured terminal failures

**Disposition:** Candidate repair prepared; upstream issues open.

Provider failures can arrive as ordinary assistant text followed by a successful terminal response. This prevents a caller from distinguishing an actual failure from a valid answer. Reproduced the legacy ACP behavior on upstream main using a real adapter and Codex app-server with a synthetic local provider. Prepared a narrowly scoped JSON-RPC error repair that retains existing transcript and quota handling without inferring failures from assistant prose.

- Validation reported in the contribution: 205 targeted tests, type checking, build, 12 existing real-process subagent cases, and a new real-process failure/success regression. The full final integration suite was not completed.
- Evidence: [Codex ACP #647 — investigation and repair](https://github.com/agentclientprotocol/codex-acp/issues/647#issuecomment-7576382344) and [ACPX #850 — related observed behavior](https://github.com/openclaw/acpx/issues/850#issuecomment-7437842186).

### MCPorter — HTTP transport error propagation

**Disposition:** Upstream source review confirmed the defect; candidate repair prepared, not submitted as a PR.

With OAuth disabled, a primary HTTP 403 can be hidden by a subsequent legacy SSE 404/405. Prepared a diagnostic repair preserving the original denial, existing fallback eligibility and successful OAuth behavior.

- Validation: 78 focused transport tests passed against MCPorter 0.18.0; five tests failed on the unmodified baseline. Formatting, lint and type checking passed. The built CLI passed two loopback scenarios. Full-suite verification was interrupted by test-environment resource limits.
- Evidence: [MCPorter #547 — bug report](https://github.com/openclaw/mcporter/issues/547) and [automated upstream review](https://github.com/openclaw/mcporter/issues/547#issuecomment-7608834009). The review confirmed the current-main source path but did not execute tests.

### Desktop Commander — Windows process lifecycle and executable resolution

**Disposition:** Workarounds verified; experimental guard evaluated; underlying upstream issues remain open.

Investigated duplicate Remote MCP instances and loss of process-output session affinity. After consolidating instances, verified long-running and concurrent interactive operations. Evaluated a process-lifetime guard and documented limitations rather than claiming the hosted routing cause was proven.

Separately investigated WindowsApps PowerShell alias resolution and process creation failures. Native Windows PowerShell provided a verified workaround without changing command restrictions.

- Validation: 20/20 experimental guard tests; 120/120 minimal Remote launches after the PowerShell workaround. Cross-session integration and full upstream CI were not completed for the experimental guard.
- Evidence: [Desktop Commander #1100 — duplicate instances and affinity](https://github.com/wonderwhy-er/DesktopCommanderMCP/issues/1100#issuecomment-7576484562) and [#1095 — Windows process creation](https://github.com/wonderwhy-er/DesktopCommanderMCP/issues/1095#issuecomment-7576471926).

## Measurement and data correctness

### GitHub Traffic Tracker — CI clone-estimation logic

**Disposition:** Pull request open.

Corrected workflow and template logic to count successful matching checkout steps instead of matching jobs. The result remains an estimate based on available step metadata, not a direct measurement of clone events.

- Validation: 22 focused checks passed (10 failed on the original code); both workflow copies passed actionlint. Default pytest: 363 passed, two failed, seven deselected on the patch; the same two authentication-dependent failures existed on the baseline. Live dispatch and badge updates were not tested.
- Evidence: [GitHub Traffic Tracker PR #83](https://github.com/djdarcy/github-traffic-tracker/pull/83).

### GitHub Copilot CLI — quota reset timestamp semantics

**Disposition:** Additional reproduction and regression proposal posted; issue open.

Confirmed a quota reset timestamp tracking retrieval time instead of the expected monthly allowance boundary in a fresh headless runtime. Proposed a controlled-clock regression to distinguish observation time from authoritative provider reset time. Documented a limited, explicitly derived monthly-boundary workaround.

- Evidence: [Copilot CLI #4504 — reproduction and regression suggestion](https://github.com/github/copilot-cli/issues/4504#issuecomment-7575524118).

### OpenCode — structured output validation

**Disposition:** Additional reproduction posted; feature discussion open.

Demonstrated with a synthetic local provider that an invalid structured result could be accepted despite an integer and enum schema. Suggested explicit result validation rather than assuming provider compliance.

- Evidence: [OpenCode #65530 — schema-validation reproduction](https://github.com/anomalyco/opencode/issues/65530#issuecomment-7439994529).

## Maintenance

This is a curated record, not a count of all GitHub activity. Update status when public evidence changes; prefer linked, attributable outcomes over volume. Test counts describe the specific reported verification scope, not project-wide acceptance. Only describe a repair as merged or released after verifying the corresponding upstream change.
