Output assets/demo-overview.gif

Set Shell zsh
Set FontSize 14
Set Width 1100
Set Height 700
Set Theme "Catppuccin Mocha"
Set Padding 16
Set TypingSpeed 30ms
Set CursorBlink false

Hide
Type "cd /Users/hadi.farhat/Documents/Explore/llm-prompt-lint && clear"
Enter
Sleep 0.5s
Show

Type "# llm-prompt-lint: lint, score, and diff LLM prompts"
Enter
Sleep 1.5s

Type "python3 demo-cli.py prompt-lint examples/support-agent.prompt"
Enter
Sleep 3s

Type "python3 demo-cli.py prompt-score examples/support-agent.prompt"
Enter
Sleep 3s

Type "python3 demo-cli.py prompt-diff examples/support-agent-v1.prompt examples/support-agent.prompt"
Enter
Sleep 4s
