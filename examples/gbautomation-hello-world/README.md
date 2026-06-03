# GBAutomation Hello World Examples

These examples repoint the generic Hermes triage skeleton at small GBAutomation
workflows. They are intentionally narrow: each config is a valid "hello world"
pipeline you can use as a base before wiring real scouts, profiles, and crons.

The point is to keep the domain in YAML and Markdown templates while leaving
`engine/` generic.

## Examples

### 1. Client follow-up triage

Config: `client-followup.triage.yaml`

Watches client correspondence and session notes for follow-up opportunities,
then routes to:

- `email` for a client reply draft.
- `agenda` for a next-session agenda.
- `proposal` for paid scope expansion.
- `shelve` for no action.

### 2. TAC build intake

Config: `tac-build-intake.triage.yaml`

Watches Linear/build backlog signals and routes work toward the existing TAC
build lane:

- `tac_ticket` for a build-ready Linear/TAC spec.
- `scoping_note` when requirements are not ready.
- `client_followup` when external clarification is needed.
- `shelve` for duplicates or low-value items.

### 3. Ops monitor triage

Config: `ops-monitor.triage.yaml`

Watches Langfuse/OpenClaw/Hermes operational signals and routes to:

- `runbook_fix` for recurring internal fixes.
- `client_update` when a client-visible system needs a plain-language update.
- `ops_fix` for internal infrastructure work.
- `shelve` for transient noise.

## Validate

From the repository root:

```bash
python -m cli.triage --config examples/gbautomation-hello-world/client-followup.triage.yaml validate
python -m cli.triage --config examples/gbautomation-hello-world/tac-build-intake.triage.yaml validate
python -m cli.triage --config examples/gbautomation-hello-world/ops-monitor.triage.yaml validate
python -m unittest discover -s tests
```

## Generate Reports

The hello-world runner works without a live Hermes board. It loads
`sample-cases.yaml`, applies the sample score/classification for each pipeline,
and writes deterministic Markdown reports.

```bash
python examples/gbautomation-hello-world/scripts/run_hello_world.py
```

Outputs:

- `outputs/client-followup.md`
- `outputs/tac-build-intake.md`
- `outputs/ops-monitor.md`

## Next Build Targets

1. Turn one example into the repo-root `triage.yaml` for a real pilot board.
2. Create filled-in scout skills from `skills/templates/triage-scout/`.
3. Add domain tests for the chosen route values and threshold behavior.
4. Add GBA tracing around CLI/runtime entrypoints with `resources/lib/tracing.py`
   when vendoring this into the GBAutomation workspace.
