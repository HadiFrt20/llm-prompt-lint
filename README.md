# llm-prompt-lint

An [LLM](https://llm.datasette.io/) plugin that adds prompt linting, quality scoring, and semantic diffing.

## Installation

```bash
llm install llm-prompt-lint
```

## Commands

### `llm prompt-lint` — Static analysis

```bash
llm prompt-lint my-agent.prompt
```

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
llm prompt-lint agent.prompt --json              # JSON output
```

### `llm prompt-score` — Quality score

```bash
llm prompt-score my-agent.prompt
```

```
    Structure      ████████████████░░░░  16/20
    Specificity    █████████████████░░░  17/20
    Examples       ████████░░░░░░░░░░░░   8/20
    Safety         ████████████████████  20/20
    Completeness   ████████████████░░░░  16/20

    Total: 77/100  Grade: B
```

### `llm prompt-diff` — Semantic diff

```bash
llm prompt-diff v1.prompt v2.prompt
```

Matches sections by type, classifies changes, rates impact:

```
    − Keep responses under 150 words.
    + Keep responses under 100 words.
        ╰─ 150 → 100 words   high
```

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

Also works on plain text files — just paste your system prompt.

## Related

Built on the same analysis engine as [promptdiff](https://github.com/HadiFrt20/promptdiff), a standalone CLI for prompt quality management.

## License

MIT
