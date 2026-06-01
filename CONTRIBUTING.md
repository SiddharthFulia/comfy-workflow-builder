# Contributing

Thanks for considering a contribution! This project is small and friendly.

## Setup

```bash
git clone https://github.com/SiddharthFulia/comfy-workflow-builder
cd comfy-workflow-builder
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
```

## Adding a new builder

1. Create `src/comfy_wb/builders/your_builder.py`. Expose a single function:
   ```python
   def your_builder(wf, *, prompt: str, ...):
       # use wf._add(node) to add nodes
       return wf
   ```
2. Register it in `src/comfy_wb/builders/registry.py`.
3. Expose a chainable method on `WF` in `src/comfy_wb/graph/builder.py`.
4. Add a topology test in `tests/test_your_builder.py` asserting the exact node tree.
5. Document the expected model filenames in `docs/MODELS.md`.

## Style

- `ruff check src tests` must be clean.
- Every public function gets a one-line docstring.
- Prefer pydantic models for any structured input over `dict[str, Any]`.

## Pull requests

- Branch from `main`.
- Keep PRs focused; one builder per PR is ideal.
- CI must be green.
