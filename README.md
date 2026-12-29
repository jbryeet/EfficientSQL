# EfficientSQL

Fine-tuning a small LLM for text-to-SQL with a from-scratch LoRA, then quantizing
it to run on a laptop CPU.

**Status:** setting up. No results yet.

## Setup

    python -m venv .venv
    .venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
    pip install torch --index-url https://download.pytorch.org/whl/cpu
    pip install -e ".[dev]"
    pytest
