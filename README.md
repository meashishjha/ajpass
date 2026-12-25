# AJ Password Generator

AJ Password Generator is a small Python library that creates cryptographically secure passwords. It uses Python's `secrets` module and ensures that every generated password contains at least one uppercase letter, lowercase letter, digit, and punctuation symbol.

## Features

- Generates passwords of a configurable length
- Uses `secrets.choice()` for cryptographically secure random selection
- Requires a minimum password length of 6 characters
- Guarantees at least one uppercase letter
- Guarantees at least one lowercase letter
- Guarantees at least one digit
- Guarantees at least one punctuation symbol
- Has no third-party runtime dependencies

## Requirements

- Python 3.6 or later
- `pytest` for running the test suite

## Installation

The project is currently used as a local Python package. Clone or download the repository, then open a terminal in the project root:

```powershell
cd d:\PRACTISE\Python\work\tpack
```

Create and activate a virtual environment (optional, but recommended):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install pytest:

```powershell
python -m pip install pytest
```

No additional runtime packages are required.

## Project Structure

```text
ajpass/
├── src/
│   ├── __init__.py
│   └── generate.py       # Password generator implementation
├── tests/
│   ├── __init__.py
│   └── test_generate.py  # pytest coverage
└── __init__.py
```

## Usage

Run Python from the repository root so that the `ajpass` package is on the Python import path.

### Generate a default password

The default length is 6 characters:

```python
from ajpass.src.generate import generate_password

password = generate_password()
print(password)
```

### Generate a password with a specific length

```python
from ajpass.src.generate import generate_password

password = generate_password(16)
print(password)
```

Example output:

```text
a7K!mR2$pL9
```

Generated passwords may contain ASCII letters (`A-Z`, `a-z`), digits (`0-9`), and punctuation from Python's `string.punctuation` character set.

## API Reference

### `generate_password(length: int = 6) -> str`

Creates and returns a secure random password.

**Parameters**

| Name | Type | Default | Description |
|---|---:|---:|---|
| `length` | `int` | `6` | Total number of characters in the generated password. It must be at least 6. |

**Returns**

- `str`: A password containing uppercase, lowercase, numeric, and punctuation characters.

**Validation**

- Passing a length less than 6 raises an `AssertionError`.
- The default value is 6.
- No password is returned until all character requirements are present.

Example:

```python
generate_password(6)   # Valid
generate_password(20)  # Valid
generate_password(5)   # Raises AssertionError
```

## Testing

Run the test suite from the repository root:

```powershell
python -m pytest
```

To run the password test directly:

```powershell
python -m pytest ajpass/tests/test_generate.py -v
```

The test verifies that:

- A password with the requested length is returned
- The password contains an uppercase letter
- The password contains a lowercase letter
- The password contains a digit
- The password contains a supported punctuation symbol

## Security Notes

- Password generation uses `secrets`, which is designed for security-sensitive applications.
- `secrets.choice()` is used instead of the non-cryptographic `random` module.
- This library does not store, log, or transmit generated passwords.
- Applications should still follow their own secure password handling practices, including secure storage, transport, and rotation policies.

## Contributing

1. Create a feature branch.
2. Make a focused change.
3. Add or update relevant pytest coverage.
4. Run `python -m pytest` before submitting.

## License and Copyright

Copyright © 2026 Ashish Jha and Outshine Labs. All Rights Reserved.

The source code includes a disclaimer; review the copyright and disclaimer notices before reuse or redistribution.
