# passkit

Password strength checker and secure random password generator.

Zero dependencies, Python 3.10+.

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
pass show site | passkit check --stdin   # read the first line of piped input
```

Example:

```
$ passkit check
Password to check (hidden):
rating: weak  (~78.7 bits)
- is a common password with a few characters added or swapped
```

`check` exits 1 for a weak password, so it can be used in scripts. When input is piped, the password is read from standard input instead of the prompt.

Generation uses Python's `secrets` module. Entropy is a rough estimate, not a guarantee.

## Development

```
python -m unittest discover -s tests
```

Pull requests are welcome.

## License

Apache-2.0

Previously released under MIT; since 2026-12-17 licensed under Apache-2.0.
