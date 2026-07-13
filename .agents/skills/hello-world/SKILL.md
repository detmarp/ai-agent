---
name: hello-world
description: "A simple skill that prints 'Hello, World!' directly via subagent execution."
user-invocable: true
---

# Hello World Skill

This skill demonstrates a basic execution by simply printing "Hello, World!" to the console, executed directly by the agent.

## How it works

1.  The agent directly executes the embedded Python code.
2.  The Python code prints "Hello, World!".

## Implementation

```python
print("Hello, World!")
```