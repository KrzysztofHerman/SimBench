# SimBench

SimBench provides a lightweight framework for organizing circuit simulation
benchmarks. The repository is structured as a Python package with clear entry
points for configuration, circuit representation, simulators, I/O helpers, and
comparison utilities.

## Project layout

```
simbench/
├── cli.py         # Command-line interface entry point
├── circuit.py     # Circuit and component primitives
├── compare/       # Comparison helpers between simulator outputs
├── config.py      # Environment-driven configuration loader
├── io/            # Import/export helpers for circuit data
└── simulators/    # Simulator adapters and wrappers
```

## Getting started

1. Install dependencies using [Poetry](https://python-poetry.org/):

   ```bash
   poetry install
   ```

2. Export environment variables that describe your PDK installation:

   ```bash
   export PDK_ROOT=/path/to/pdks
   export PDK=sky130
   export PDK_CORNER=tt
   ```

   Defaults are provided (``$HOME/pdk`` for `PDK_ROOT`, ``sky130`` for `PDK`,
   and ``tt`` for `PDK_CORNER`), but the configuration loader will raise helpful
   errors if the directory does not exist or a corner is unsupported.

3. Run the CLI to verify configuration resolution:

   ```bash
   poetry run simbench show-config
   ```

## Development workflow

* Add new simulator integrations under `simbench/simulators/`.
* Implement import/export utilities under `simbench/io/`.
* Use `Config` from `simbench.config` to ensure consistent environment handling
  across modules.
* Contribute comparison helpers under `simbench/compare/` to validate simulator
  outputs.

Tests can be added with `pytest` and executed via `poetry run pytest`.
