"""Example 'bring your own model' adapter for scbench (provider: python).

Use it in a config as:
    llm: {provider: python, model: my-model, callable: "examples.my_model:generate", max_tokens: 300}

scbench calls generate(context, question, max_new_tokens, **extra_config_fields) for every move:
  context  = rules + strategy book + game history (+ own notes): the part a memory method may compress
  question = the current decision (situation, legal moves, task): never compress this
It must return the model's text answer; scbench parses the JSON {"move": <id>, "reason": "..."} from it.
This example just picks the first legal move id so it runs anywhere; replace it with your model.
"""
import json
import re


def generate(context: str, question: str, max_new_tokens: int, **kwargs) -> str:
    ids = re.findall(r"^\[(\d+)\]", question, flags=re.M)
    return json.dumps({"move": int(ids[0]) if ids else 0, "reason": "example adapter: first legal move"})
