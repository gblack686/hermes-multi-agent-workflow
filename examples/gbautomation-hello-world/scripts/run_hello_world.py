#!/usr/bin/env python3
"""Generate deterministic reports for the GBAutomation hello-world examples.

This does not require a live Hermes board. It loads each example config, applies
the supplied sample score/classification, asks the generic engine for task specs,
and writes a Markdown report under examples/gbautomation-hello-world/outputs/.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from engine.config import TriageConfig
from engine.engine import TriageEngine, TaskSpec


EXAMPLE_DIR = ROOT / "examples" / "gbautomation-hello-world"
CASES_PATH = EXAMPLE_DIR / "sample-cases.yaml"
OUTPUT_DIR = EXAMPLE_DIR / "outputs"


def rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def load_cases(path: Path) -> dict[str, dict[str, Any]]:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def spec_table(specs: list[TaskSpec], config: TriageConfig, *, sequential: bool = False) -> str:
    if not specs:
        return "_No task specs._"
    lines = [
        "| Title | Role | Assignee | Parents | Workspace |",
        "|---|---|---|---|---|",
    ]
    previous = None
    for spec in specs:
        if sequential and previous:
            parents = previous
        else:
            parents = ", ".join(spec.parents) if spec.parents else "ready"
        workspace = rel(Path(spec.workspace_path)) if spec.workspace_path else spec.workspace_kind
        lines.append(
            f"| {spec.title} | {spec.role} | {spec.assignee(config)} | {parents} | {workspace} |"
        )
        previous = spec.title
    return "\n".join(lines)


def render_report(name: str, case: dict[str, Any]) -> str:
    config_path = ROOT / case["config"]
    config = TriageConfig.load(config_path)
    engine = TriageEngine(config)

    score = engine.score(case["score_breakdown"])
    routed_path = engine.route(case["classification"])
    path_def = config.get_path(routed_path)
    research = engine.research_specs(case["slug"], "t_demo_triage")
    prep = [] if path_def.auto else engine.prep_specs(case["slug"], routed_path)
    fulfill = [] if path_def.auto else engine.fulfillment_specs(case["slug"], routed_path)

    report = [
        f"# {config.name} Hello World Report",
        "",
        "## Sample Item",
        "",
        f"- Slug: `{case['slug']}`",
        f"- Title: {case['title']}",
        f"- Claim: {case['claim']}",
        f"- Config: `{rel(config_path)}`",
        f"- Sources: {', '.join(f'`{s}`' for s in case.get('sources', []))}",
        "",
        "## Score Output",
        "",
        f"- Total: `{score.total}/{config.rubric.max_total}`",
        f"- Threshold: `{config.rubric.threshold}`",
        f"- Advances: `{str(score.advance).lower()}`",
        "",
        "| Dimension | Score | Max |",
        "|---|---:|---:|",
    ]
    maxes = {d.key: d.max for d in config.rubric.dimensions}
    for key, value in score.breakdown.items():
        report.append(f"| {key} | {value} | {maxes[key]} |")
    if score.notes:
        report += ["", "Notes:", ""]
        report.extend(f"- {note}" for note in score.notes)

    report += [
        "",
        "## Route Output",
        "",
        f"- Classifier: `{config.route.classifier}`",
        f"- Classification: `{case['classification']}`",
        f"- Routed path: `{routed_path}`",
        f"- Human gate required: `{str(not path_def.auto).lower()}`",
        "",
        "## Research Fan-Out",
        "",
        spec_table(research, config),
        "",
        "## Prep Chain",
        "",
        spec_table(prep, config, sequential=True),
        "",
        "## Fulfillment Chain",
        "",
        spec_table(fulfill, config, sequential=True),
        "",
        "## Expected Output",
        "",
        expected_output(routed_path),
        "",
        "## Sample Body",
        "",
        case["body"].strip(),
        "",
    ]
    return "\n".join(report)


def expected_output(path_name: str) -> str:
    outputs = {
        "email": "A client-safe email draft with subject, context, and next action.",
        "agenda": "A session agenda block suitable for the client's next meeting note.",
        "proposal": "A one-page scope proposal outline for human review.",
        "tac_ticket": "A Linear-ready TAC build spec with acceptance criteria and validation plan.",
        "scoping_note": "A requirements note listing missing facts and clarifying questions.",
        "client_followup": "A client clarification email draft.",
        "ops_fix": "An internal ops fix plan with validation and rollback notes.",
        "runbook_fix": "A runbook patch outline with verification checklist.",
        "client_update": "A client-safe status update.",
        "shelve": "No work item; record the shelve reason and stop.",
    }
    return outputs.get(path_name, "A path-specific deliverable defined by the config templates.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate GBA hello-world reports.")
    parser.add_argument("--cases", default=str(CASES_PATH))
    parser.add_argument("--out", default=str(OUTPUT_DIR))
    args = parser.parse_args()

    cases = load_cases(Path(args.cases))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    written = []
    for name, case in cases.items():
        report = render_report(name, case)
        path = out / f"{name}.md"
        path.write_text(report, encoding="utf-8")
        written.append(path)

    for path in written:
        print(rel(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
