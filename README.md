# Calendar Management Agent

A hands-on tutorial that builds a calendar management agent in five steps. Each ring is a complete, runnable Python program that adds exactly one concept to the ring before it — so you can read them in order and watch the agentic loop take shape from scratch, then see it replaced by the SDK abstraction.

Based on the official tutorial: [Build a tool-using agent](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent)

## The five rings

| Ring | File | Concept introduced |
|------|------|--------------------|
| 1 | `ring_01/single_tool_single_turn.py` | Single tool call + tool result round-trip (two hardcoded turns) |
| 2 | `ring_02/the_agentic_loop.py` | `while stop_reason == "tool_use"` loop + `run_tool()` dispatcher |
| 3 | `ring_03/multiple_tools_parallel_calls.py` | Multiple tools + parallel tool calls in a single turn |
| 4 | `ring_04/error_handling.py` | `try/except` in the loop — exceptions become `is_error` tool results |
| 5 | `ring_05/the_tool_runner_sdk_abstraction.py` | Replace the hand-rolled loop with `client.beta.messages.tool_runner(...).until_done()` |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install anthropic
export ANTHROPIC_API_KEY=your_key_here
```

## Running a ring

```bash
python ring_01/single_tool_single_turn.py
python ring_02/the_agentic_loop.py
# etc.
```

Each ring is independent — run any one on its own.
