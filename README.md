# sample-parse

For the type-coercion policy and ambiguity boundaries, see [docs/design/](docs/design/README.md).

A simple, elegant utility for parsing strings to their intended Python types. It intelligently detects and converts strings to JSON objects, Python literals, regex patterns, floats, integers, or falls back to plain strings.

## Features

- **Smart Type Detection**: Automatically converts strings to the most appropriate Python type
- **JSON Support**: Parses JSON objects, arrays, and primitives
- **Pythonic Literals**: Handles Python-specific types like tuples, sets, and `None`
- **Regex Patterns**: Recognizes and compiles regular expressions
- **Number Parsing**: Supports decimals, floats, hex, octal, and binary integers
- **CLI Tool**: Includes a command-line interface for easy testing
- **Dependencies**: The parser uses the standard library. The CLI uses Click.

## Run from source

Use Python 3.11 or later for the full test suite. From the checkout root,
create a virtual environment and install the CLI and development dependencies.

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Run the examples and module commands below from the checkout root.
The package list in `pyproject.toml` names `sample`, but the source directory
is `sample_parse`. An editable install fails. The [Dockerfile](Dockerfile)
corrects the name only in its temporary install copy.

## Quick Start

### See it in action

```bash
python examples.py
```

This prints the input, result and Python type for each example.

### Use as a library

```python
from sample_parse import parse_string_to_typed

# Parse JSON
result = parse_string_to_typed('{"key": "value"}')
# → {'key': 'value'}

# Parse numbers
result = parse_string_to_typed('42')
# → 42

result = parse_string_to_typed('3.14')
# → 3.14

# Parse booleans
result = parse_string_to_typed('true')
# → True

# Parse regex patterns
result = parse_string_to_typed('/[a-z]+/')
# → re.compile('[a-z]+')

# Fallback to string
result = parse_string_to_typed('hello')
# → 'hello'
```

### Command-Line Interface

The CLI provides convenient access to the parsing functionality:

#### Parse a single value
```bash
python -m sample_parse.cli parse "123"
# Output: int: 123

python -m sample_parse.cli parse '{"key": "value"}'
# Output: dict: {'key': 'value'}

python -m sample_parse.cli parse "3.14"
# Output: float: 3.14

python -m sample_parse.cli parse "/[a-z]+/"
# Output: Pattern: /[a-z]+/
```

#### Parse multiple values
```bash
python -m sample_parse.cli parse-batch "123" "3.14" '{"key": "value"}'
```

#### Output as JSON
```bash
python -m sample_parse.cli parse "123" --json
# Output: 123

python -m sample_parse.cli parse '{"key": "value"}' --json
# Output: {
#   "key": "value"
# }
```

## Parsing Strategy

Coercion follows a deliberate order to resolve ambiguous strings predictably.
See [docs/design/](docs/design/README.md) for that policy, its safety boundary, and the regex
heuristic.

## Testing

### Docker

From the repository root, run the same build and test command as CI:

```bash
bash scripts/test_docker.sh
```

Use Bash, Git, GNU tar, and Docker with a Linux engine. The build can access
package registries. The tests run as a normal user with the network disabled.
They use a temporary directory in the container and need no devices or
credentials. The script copies tracked files from the current worktree,
including local edits. Stage new source files so the script includes them.

To build an image from the current commit and keep it for later use, run:

```bash
image="sample-parse:manual-$(date +%s)-$$"
git archive HEAD | docker build --tag "$image" -
docker run --rm --name "sample-parse-${image#*:}" --network none --read-only \
    --tmpfs /tmp:rw,nosuid,nodev "$image"
```

The [migration plan](plans/archive/ralphify/plan.md) is archived.
See the [plan index](plans/AGENTS.md) for active work.

### Host tests

The project uses **pytest** for modern, idiomatic Python testing with parametrized test cases.

### Quick start

```bash
# Run all tests
python -m pytest tests/ -v

# Run tests with coverage report
python -m pytest tests/ --cov=sample_parse --cov-report=html

# Run a specific test class
python -m pytest tests/test_common.py::TestJsonParsing -v

# Run with coverage report
python -m pytest tests/ --cov=sample_parse --cov-report=term-missing
```

### Test suite organization

**52 parser tests** in `tests/test_common.py`. Run `python -m pytest --collect-only -q`
to count all tests, including the repository controls. The parser tests include
- **36 parametrized test cases** covering all parsing pathways:
  - JSON (objects, arrays, primitives, numbers)
  - Python literals (tuples, sets, True/False, None)
  - Regex patterns (with and without delimiters)
  - Numbers (floats, integers, hex, octal, binary)
  - Edge cases and fallbacks

- **16 organized integration tests** by category:
  - `TestJsonParsing` - JSON object/array/primitive parsing
  - `TestRegexParsing` - Regex pattern recognition and compilation
  - `TestNumberParsing` - Float and integer parsing (hex/octal/binary)
  - `TestEdgeCases` - Empty strings, whitespace, invalid input fallbacks
  - `TestPythonLiterals` - Tuples, sets, Python keywords

## Project Structure

```
sample_parse/
├── sample_parse/                   # Main package
│   ├── __init__.py                 # Package initialization
│   ├── common.py                   # Core parsing logic
│   └── cli.py                      # Click-based CLI
├── tests/                          # Test suite (pytest)
│   ├── __init__.py
│   ├── conftest.py                 # pytest configuration and fixtures
│   └── test_common.py              # 52 parametrized and integration tests
├── .vscode/                        # VS Code workspace settings
│   └── settings.json               # Pylint configuration for VS Code
├── examples.py                     # Quick-start examples (run this first!)
├── .pylintrc                       # Pylint configuration
├── pyproject.toml                  # Modern Python project config (PEP 517/518)
├── requirements.txt                # Dependencies
├── README.md                       # This file
├── LICENSE                         # MIT License
└── .gitignore                      # Git ignore patterns
```

## Development

See [Run from source](#run-from-source) for setup.

### Run examples

See the module in action with practical examples:

```bash
python examples.py
```

### Run tests

```bash
# Run all tests with verbose output
python -m pytest tests/ -v

# Run specific test class
python -m pytest tests/test_common.py::TestJsonParsing -v

# Run with coverage report
python -m pytest tests/ --cov=sample_parse --cov-report=html
```

### Code quality tools

```bash
# Optional linting with Pylint installed separately
pylint sample_parse/ tests/ examples.py

# Code formatting
black sample_parse/ tests/ examples.py
isort sample_parse/ tests/ examples.py

# Type checking
mypy sample_parse/
```

### Code style

The project uses:
- **Pylint** for linting - configured in `.pylintrc`
- **Black** for code formatting (88 char line length)
- **isort** for import organization
- **mypy** for static type checking
- **Pytest** for testing with parametrized test cases

Configuration suppresses trivial style warnings (C0303, C0304) for developer experience.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue.

## Acknowledgement

Some ideas here were taken from [Ponytail](https://github.com/DietrichGebert/ponytail) with great gratitude.
