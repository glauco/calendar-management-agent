# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A calendar management agent built as five concentric rings. Each ring is a self-contained, runnable Python program that extends the previous ring by introducing exactly one new concept. The final ring replaces the hand-rolled agentic loop with the Tool Runner SDK abstraction.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run a ring
python ring_01/create_calendar_event.py
python ring_02/...  # etc.
```

Requires `ANTHROPIC_API_KEY` set in the environment. The repo uses a `.venv` at the project root.

## Five-Ring Architecture

Each ring is a teaching artifact — independently runnable, intentionally self-contained. Do not extract shared helpers across rings unless the ring explicitly introduces that concept. Never modify an earlier ring when implementing a later one; they are reference implementations.

| Ring | File | Concept |
|------|------|---------|
| 1 | `ring_01/single_tool_single_turn.py` | Single tool call + tool result round-trip (two hardcoded turns) |
| 2 | `ring_02/the_agentic_loop.py` | `while stop_reason == "tool_use"` loop + `run_tool()` dispatcher + growing `messages` list |
| 3 | `ring_03/multiple_tools_parallel_calls.py` | Multiple tools + parallel calls: removes `disable_parallel_tool_use`, loops over all `tool_use` blocks per turn, batches all `tool_result`s into one user message |
| 4 | `ring_04/error_handling.py` | `try/except` around `run_tool()` inside the loop; exceptions become `tool_result` blocks with `"is_error": True` instead of crashing |
| 5 | `ring_05/the_tool_runner_sdk_abstraction.py` | Replace entire hand-rolled loop with `client.beta.messages.tool_runner(...).until_done()`; tools defined as `@beta_tool`-decorated Python functions — SDK auto-generates `input_schema` from type hints + docstrings |

### Ring 1 — single_tool_single_turn.py

Ring 1 demonstrates the minimal Anthropic API tool-use flow:
1. Send user message with a tool definition
2. Model responds with `stop_reason: tool_use` and a `tool_use` block
3. Execute the tool (mocked), send result back as a `tool_result` content block
4. Model responds with `stop_reason: end_turn` and a natural-language confirmation

`tool_choice={"type": "auto", "disable_parallel_tool_use": True}` forces a single tool call per turn, keeping the loop simple.

The agentic loop in Rings 1–4 is intentionally written by hand. Ring 5 is where the SDK replaces it. Clarity and self-containment matter more than DRY across rings.
