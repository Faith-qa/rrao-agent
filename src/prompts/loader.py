# src/prompts/loader.py
import yaml
from pathlib import Path
from typing import Dict

# Cache the prompts to avoid reloading the file on every call
_prompts_cache: Dict[str, str] = None

def _load_prompts() -> Dict[str, str]:
    global _prompts_cache
    if _prompts_cache is None:
        prompts_path = Path(__file__).parent / "templates.yaml"
        if not prompts_path.exists():
            raise FileNotFoundError(f"Prompt templates not found at {prompts_path}")
        with open(prompts_path, "r", encoding="utf-8") as f:
            _prompts_cache = yaml.safe_load(f)
    return _prompts_cache

def load_prompt(template_name: str) -> str:
    """
    Load a prompt template by name from templates.yaml.

    Args:
        template_name: Key in the YAML file (e.g., "analyzer_keywords")

    Returns:
        The raw prompt template string
    """
    prompts = _load_prompts()
    if template_name not in prompts:
        raise KeyError(f"Prompt template '{template_name}' not found. Available: {list(prompts.keys())}")
    return prompts[template_name]