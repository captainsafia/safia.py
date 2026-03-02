# safia

A tiny Python package that exposes two functions:

- `joke()` — returns a dad joke as a string.
- `wisdom()` — returns a proverb as a string.

## Installation

```bash
pip install safia
```

## Usage

```python
import safia

print(safia.joke())
print(safia.wisdom())
```

## Publishing to PyPI (Trusted Publishing)

This repository includes `.github/workflows/publish.yml`, which publishes to PyPI using trusted publishing (OIDC) and does not require a PyPI API token.

### One-time PyPI setup

In the PyPI project settings for `safia`, configure a trusted publisher with:

- Owner: your GitHub owner/org
- Repository: this repository name
- Workflow: `publish.yml`
- Environment (optional but recommended): `pypi`

### Release flow

1. Bump the version in `pyproject.toml`.
2. Create a GitHub Release.
3. The workflow builds and publishes the package to PyPI.
