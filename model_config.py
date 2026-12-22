# model_config.py
"""The model that every script uses. Change it here, or set AGENT_MODEL in your .env file.

OpenRouter retires models. Run `python check_models.py` to see whether this one is still offered.
"""

import os
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("AGENT_MODEL") or "mistralai/mistral-small-2603"
