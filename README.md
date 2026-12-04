# passkit

Password strength checker and secure random password generator.

Zero dependencies, Python 3.9+.

## Install

```sh
pip install git+https://github.com/atg06/passkit
```

Or from a clone: `git clone https://github.com/atg06/passkit && cd passkit && pip install .`

> **Install only from this GitHub repository.** We have no PyPI account, so `passkit` is not on PyPI. A package with the same name there is not ours; do not use `pip install passkit`.

## Usage

```
passkit gen              # 20-char random password
passkit gen -n 32 --no-symbols
passkit check            # prompts for the password (hidden, never in shell history)
```

Generation uses Python's `secrets` module. Entropy is a rough estimate, not a guarantee.

## Development

```
python -m unittest discover -s tests
```

Pull requests are welcome.

## License

MIT
