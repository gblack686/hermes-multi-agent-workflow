# gba-client-followup Hello World Report

## Sample Item

- Slug: `fish-portal-freshness-followup`
- Title: Fish Group follow-up on portal data freshness
- Claim: Michael asked whether the Piermont portal can show clearer freshness status for imported data.
- Config: `examples/gbautomation-hello-world/client-followup.triage.yaml`
- Sources: `second-brain/clients/fish-group/profile.md`, `second-brain/intelligence/transcripts/fish-group-session.md`

## Score Output

- Total: `83/100`
- Threshold: `60`
- Advances: `true`

| Dimension | Score | Max |
|---|---:|---:|
| client_impact | 27 | 30 |
| urgency | 14 | 20 |
| evidence_confidence | 18 | 20 |
| revenue_or_retention_value | 11 | 15 |
| effort_fit | 13 | 15 |

## Route Output

- Classifier: `identify_next_action.action_type`
- Classification: `reply_needed`
- Routed path: `email`
- Human gate required: `true`

## Research Fan-Out

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| verify_client_context: fish-portal-freshness-followup | researcher | gba_researcher | t_demo_triage | scratch |
| inspect_recent_history: fish-portal-freshness-followup | researcher | gba_researcher | t_demo_triage | scratch |
| identify_next_action: fish-portal-freshness-followup | researcher | gba_researcher | t_demo_triage | scratch |

## Prep Chain

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| gather_context: fish-portal-freshness-followup | analyst | gba_analyst | ready | scratch |

## Fulfillment Chain

| Title | Role | Assignee | Parents | Workspace |
|---|---|---|---|---|
| draft_client_email: fish-portal-freshness-followup | writer | gba_writer | ready | work/gba-client-followup/client-emails/fish-portal-freshness-followup |
| final_review: fish-portal-freshness-followup | orchestrator | gba_orchestrator | draft_client_email: fish-portal-freshness-followup | work/gba-client-followup/client-emails/fish-portal-freshness-followup |

## Expected Output

A client-safe email draft with subject, context, and next action.

## Sample Body

Michael needs a concise follow-up on data freshness in the Piermont portal.
The useful first artifact is a client-safe email draft that acknowledges the
request, states what will be checked, and avoids promising a ship date.
