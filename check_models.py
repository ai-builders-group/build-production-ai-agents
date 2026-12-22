# check_models.py
"""Is the model in model_config.py still offered by OpenRouter? Needs no API key.

    python check_models.py                 ask OpenRouter
    python check_models.py models.json     read a saved copy of https://openrouter.ai/api/v1/models

Exit code: 0 = all fine, 1 = a model needs replacing, 2 = the list could not be read.
"""

import json
import sys
import urllib.request

import model_config

URL = "https://openrouter.ai/api/v1/models"


def get_offered(saved_file=None):
    """Return {model name: its entry in OpenRouter's list}."""
    if saved_file:
        with open(saved_file, encoding="utf-8") as f:
            entries = json.load(f)["data"]
    else:
        with urllib.request.urlopen(URL, timeout=30) as response:
            entries = json.load(response)["data"]
    if not entries:
        raise ValueError("the list is empty")
    return {entry["id"]: entry for entry in entries}


def check(name, offered):
    """Return (is it fine?, one plain sentence)."""
    if name not in offered:
        return False, f"{name} is not on OpenRouter's list. Expect every call to it to fail."
    if "expiration_date" not in offered[name]:
        return False, f"{name} is offered, but the list doesn't say whether it has an end date."
    end_date = offered[name]["expiration_date"]
    if end_date:
        return False, f"{name} is offered, but only until {end_date}. Choose another model before then."
    return True, f"{name} is offered, and no end date is announced."


def main():
    names = {k: v for k, v in vars(model_config).items() if k.endswith("MODEL")}
    try:
        offered = get_offered(*sys.argv[1:2])
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"Could not read OpenRouter's model list ({e}). Nothing was checked.")
        return 2
    all_fine = True
    for setting, name in names.items():
        fine, sentence = check(name, offered)
        all_fine = all_fine and fine
        print(f"{'OK     ' if fine else 'PROBLEM'} {setting}: {sentence}")
    if not all_fine:
        print("Choose a model with tool calling at https://openrouter.ai/models, then change model_config.py or .env.")
    return 0 if all_fine else 1


if __name__ == "__main__":
    sys.exit(main())
