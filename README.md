# passkit

Password strength checker and secure random password generator.

Zero dependencies, Python 3.9+.

## Install

```
pip install .
```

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
