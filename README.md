# calcul-agent

**calcul-agent** is a simple AI agent that interprets natural language mathematical queries and computes the answer using Python's `math` module. It leverages Google ADK (AI Development Kit) for agent orchestration and LLM (Large Language Model) integration.

## Features

- Converts user input in natural language to mathematical expressions.
- Evaluates expressions securely using Python's `math` module.
- Utilizes Google ADK for agent management and LLM interaction.

## How It Works

1. **User Input:** The agent receives a natural language query (e.g., "What is the square root of 16?").
2. **LLM Parsing:** The agent uses an LLM (via Google ADK) to convert the query into a Pythonic math expression.
3. **Computation:** The expression is evaluated using safe methods from the `math` module.
4. **Result:** The computed result is returned to the user.

## Packages Used

- [`google-adk`](https://pypi.org/project/google-adk/): Provides tools for building AI agents, including LLM integration and tool orchestration.
- Python Standard Library:
  - `math`: Used for mathematical operations.
  - `typing`: For type annotations.

## Installation

```bash
uv init
uv sync
```

## Test

```python
adk web
adk run app
```

