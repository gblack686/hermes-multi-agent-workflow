# gba-ops-monitor Hello World Report

## Sample Item

- Slug: `langfuse-missing-attribution-runbook`
- Title: Add runbook coverage for missing Langfuse attribution
- Claim: Recent telemetry reviews show missing project and harness attribution should have an operator runbook.
- Config: `examples/gbautomation-hello-world/ops-monitor.triage.yaml`
- Sources: `second-brain/resources/skills/check-langfuse-logs/SKILL.md`, `second-brain/intelligence/decisions/2026-05-31-trace-attribution.md`

## Score Output

- Total: `79/100`
- Threshold: `65`
- Advances: `true`

| Dimension | Score | Max |
|---|---:|---:|
| recurrence | 22 | 25 |
| blast_radius | 18 | 25 |
| client_visibility | 10 | 20 |
| fix_feasibility | 14 | 15 |
| observability_value | 15 | 15 |

## Route Output

- Classifier: `classify_operational_response.response_type`
- Classification: `runbook_gap`
- Routed path: `runbook_fix`
- Human gate required: `true`

## Research Fan-Out

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| verify_signal: langfuse-missing-attribution-runbook | researcher | gba_researcher | t_demo_triage | scratch |
| inspect_recent_history: langfuse-missing-attribution-runbook | researcher | gba_researcher | t_demo_triage | scratch |
| classify_operational_response: langfuse-missing-attribution-runbook | researcher | gba_researcher | t_demo_triage | scratch |

## Prep Chain

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| find_runbook_owner: langfuse-missing-attribution-runbook | analyst | gba_analyst | ready | scratch |

## Fulfillment Chain

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| draft_runbook_patch: langfuse-missing-attribution-runbook | writer | gba_writer | ready | work/gba-ops-monitor/runbook-fixes/langfuse-missing-attribution-runbook |
| final_review: langfuse-missing-attribution-runbook | orchestrator | gba_orchestrator | draft_runbook_patch: langfuse-missing-attribution-runbook | work/gba-ops-monitor/runbook-fixes/langfuse-missing-attribution-runbook |

## Expected Output

A runbook patch outline with verification checklist.

## Sample Body

Missing attribution is not always client-visible, but it weakens debugging
and cost reports. The hello-world output should route to a runbook patch
rather than an immediate code change.
