# Cell transformation App

Standalone scripts for manipulating supercell transformations

## 🧩 Prerequisites

- Python **≥3.11**
- [Poetry](https://python-poetry.org/docs/#installation) installed globally:

### For linux like platform
```bash
  curl -sSL https://install.python-poetry.org | python3 -
```
Or via platform package manager. For example:
```shell
sudo apt install python3-poetry
```

### For windows platform
```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

## Build

Clone and install dependencies
```shell
git clone https://github.com/.../atomistic_transformations.git
cd atomistic_transformations
poetry install
```

## Run the application

```shell
poetry run atomistic-transformations
```

or drop into the virtual environment shell and run there:

```shell
poetry shell
atomistic-transformations
```

##  Run Tests

Run all tests	
```shell
poetry run pytest
```

Run one test	
```shell
poetry run pytest -k <test name>
```

##  Build a standalone executable for distribution

```shell
poe clean
poe build
```

Observe a binary file at the `dist` folder

### Trigger pipeline for building distribution artifacts

- Validate that you bumped a release version in the `pyproject.toml` file.
- Then run poe `release` goal for creating git tag.
- Push a newly created git tag to the remote repository
- Validate that pipeline complete successfully and created new distribution artifact in the releases section.

## Configuring IDE

If your IDE doesn't automatically detect a path to an interpreter managed by a poetry tool, then set it manually.
Define a path to the interpreter via command:

```shell
poetry env info --path
```

Then set the proper value in your IDE settings. For example, for PyCharm:

In PyCharm → Settings → Python → Python Interpreter

 - Click Add Interpreter → Add Local Interpreter
   - At opened `Add Interpreter dialog`:
     - choose select exising
     - set `Type` to `poetry`
     - (optional) if IDE not automatically detect a path to `poetry env use` than browse to that path to interpreter and select:
       - On Linux/macOS → bin/python
       - On Windows → Scripts/python.exe

## Dependency management with Poetry
Add package
```shell
poetry add numpy
```

Remove package
```shell
poetry remove numpy
```

Add dev tool
```shell
poetry add --group dev ruff
```

Update package version
```shell
poetry update numpy
```