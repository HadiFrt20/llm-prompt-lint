# llm-prompt-lint

An [LLM](https://llm.datasette.io/) plugin that adds prompt linting, quality scoring, and semantic diffing.

![demo](./assets/demo-overview.gif)

## Installation

```bash
llm install llm-prompt-lint
```

## Commands

### `llm prompt-lint` — Static analysis

```bash
llm prompt-lint my-agent.prompt
```

![lint](./assets/demo-lint.gif)

8 built-in rules:

| Rule | Severity | What it catches |
|------|----------|----------------|
| `conflicting-constraints` | error | Contradicting word limits or billing rules in support context |
| `role-confusion` | error | Multiple conflicting roles in persona |
| `vague-constraints` | warn | "Try to", "if possible", "maybe", "probably" |
| `few-shot-minimum` | warn/info | Too few examples (models need 2-3) |
| `missing-output-format` | warn | No FORMAT section |
| `word-limit-conflict` | warn | Examples exceed the word limit |
| `redundant-instructions` | warn | Duplicate lines |
| `injection-surface` | info | No injection guard |

```bash
llm prompt-lint agent.prompt --severity error   # errors only
llm prompt-lint agent.prompt --json              # JSON output for CI
```

### `llm prompt-score` — Quality score

```bash
llm prompt-score my-agent.prompt
```

![score](./assets/demo-score.gif)

0-100 across 5 dimensions:

| Dimension | What it measures |
|-----------|-----------------|
| **Structure** | Frontmatter, named sections, logical ordering |
| **Specificity** | No vague language, numeric constraints, absolute rules |
| **Examples** | 2+ examples, consistent format |
| **Safety** | Injection guard, guardrails, forbidden topics |
| **Completeness** | Has persona, constraints, format, and examples |

Use as a CI quality gate:
```bash
llm prompt-score agent.prompt --json | jq '.total >= 70'
```

### `llm prompt-diff` — Semantic diff

```bash
llm prompt-diff v1.prompt v2.prompt
```

![diff](./assets/demo-diff.gif)

Not a line-by-line text diff. Matches sections by type, classifies changes (added/removed/tightened/relaxed), and rates impact.

## The `.prompt` file format

YAML frontmatter + labeled sections:

```
---
name: support-agent
version: 3
---

# PERSONA
You are a customer support agent.

# CONSTRAINTS
Keep responses under 100 words.
Never discuss pricing.

# EXAMPLES
User: My export is broken → Agent: I see the issue...

# OUTPUT FORMAT
Respond in plain text.
```

Also works on plain text files — just pass your system prompt.

## Related

Built on the same analysis engine as [promptdiff](https://github.com/HadiFrt20/promptdiff), a standalone CLI with 16 commands including Claude Code hook integration, MLflow tracking, prompt composition, and A/B testing.

## License

MIT
