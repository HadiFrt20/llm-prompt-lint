#!/usr/bin/env python3
"""Standalone demo CLI — simulates `llm prompt-lint/score/diff` without llm installed."""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Mock llm module
import types
llm_mock = types.ModuleType("llm")
def hookimpl(fn): return fn
llm_mock.hookimpl = hookimpl
sys.modules["llm"] = llm_mock

import click
from llm_prompt_lint import (
    parse_prompt, lint_prompt, score_prompt, diff_prompts,
    render_lint, render_score, render_diff,
)

@click.group()
def cli():
    pass

@cli.command(name="prompt-lint")
@click.argument("path", type=click.Path(exists=True))
@click.option("--json", "as_json", is_flag=True)
@click.option("--severity", type=click.Choice(["error", "warn", "info"]), default="info")
def prompt_lint(path, as_json, severity):
    prompt = parse_prompt(path)
    results = lint_prompt(prompt)
    sev_order = {"error": 3, "warn": 2, "info": 1}
    results = [r for r in results if sev_order.get(r["severity"], 1) >= sev_order.get(severity, 1)]
    if as_json:
        import json
        click.echo(json.dumps({"file": path, "results": results}, indent=2))
        return
    render_lint(results, path)

@cli.command(name="prompt-score")
@click.argument("path", type=click.Path(exists=True))
@click.option("--json", "as_json", is_flag=True)
def prompt_score(path, as_json):
    prompt = parse_prompt(path)
    lint_results = lint_prompt(prompt)
    result = score_prompt(prompt, lint_results)
    if as_json:
        import json
        click.echo(json.dumps(result, indent=2))
        return
    render_score(result, path)

@cli.command(name="prompt-diff")
@click.argument("path_a", type=click.Path(exists=True))
@click.argument("path_b", type=click.Path(exists=True))
@click.option("--json", "as_json", is_flag=True)
def prompt_diff(path_a, path_b, as_json):
    left = parse_prompt(path_a)
    right = parse_prompt(path_b)
    changes = diff_prompts(left, right)
    if as_json:
        import json
        click.echo(json.dumps({"left": path_a, "right": path_b, "changes": changes}, indent=2))
        return
    render_diff(changes, path_a, path_b)

if __name__ == "__main__":
    cli()
