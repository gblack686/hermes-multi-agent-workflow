# Live Smoke Report - 2026-06-03

## Environment

- Runtime: Mac Mini Hermes install
- Remote repo path: `/tmp/hermes-gba-smoke`
- Board: `gba-hello-world-smoke`
- Command under test:

```bash
/Users/greg/.openclaw/workspace/hermes-agent/venv/bin/python examples/gbautomation-hello-world/scripts/run_hello_world.py
```

## Result

Passed.

Task `t_a3f1d1c0` completed on the `default` profile in about 58 seconds.

Latest task summary:

> Smoke test succeeded (exit 0). Hello-world script produced 3 reports in examples/gbautomation-hello-world/outputs/: client-followup.md (fish-portal-freshness-followup, score 83/100, routed to email path), tac-build-intake.md (mall-scanner-retry-visibility, score 91/100, routed to tac_ticket path), and ops-monitor.md (langfuse-missing-attribution-runbook, score 79/100, routed to runbook_fix path). All three include score breakdowns, route classifications, research fan-out, prep + fulfillment chains, and sample bodies.

## Reports Generated

- `examples/gbautomation-hello-world/outputs/client-followup.md`
- `examples/gbautomation-hello-world/outputs/tac-build-intake.md`
- `examples/gbautomation-hello-world/outputs/ops-monitor.md`

## Runtime Note

The first smoke task, `t_62f87abe`, was assigned to the existing `hello-world`
profile and blocked because that profile has no shell/terminal execution tool.
The successful rerun used the `default` profile.

