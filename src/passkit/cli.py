import argparse
import getpass
import sys

from .core import check, generate


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="passkit", description="Password checker and generator.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="check a password (read securely from the prompt, not from arguments)")
    g = sub.add_parser("gen", help="generate a random password")
    g.add_argument("-n", "--length", type=int, default=20)
    g.add_argument("--no-symbols", action="store_true")
    args = p.parse_args(argv)

    if args.cmd == "gen":
        try:
            print(generate(args.length, symbols=not args.no_symbols))
        except ValueError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        return 0

    pw = getpass.getpass("Password to check (hidden): ")
    r = check(pw)
    print(f"rating: {r['rating']}  (~{r['entropy_bits']} bits)")
    for i in r["issues"]:
        print(f"- {i}")
    return 0 if r["rating"] != "weak" else 1


if __name__ == "__main__":
    sys.exit(main())
