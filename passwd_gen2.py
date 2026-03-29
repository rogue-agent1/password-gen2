#!/usr/bin/env python3
"""passwd_gen2 - Password and passphrase generator."""
import sys, argparse, json, secrets, string, math

WORDLIST = ["apple","brave","cloud","dance","eagle","flame","grape","hover","ivory","jewel","knife","lunar","maple","noble","ocean","pearl","quest","river","storm","tiger","ultra","vivid","whale","xenon","yacht","zebra","amber","blaze","coral","drift","ember","frost","gleam","haste","inlet","jolly","karma","latch","marsh","nexus","oasis","plume","quilt","ridge","shade","thorn","unity","vault","wrist"]

def gen_password(length=16, upper=True, lower=True, digits=True, symbols=True, exclude=""):
    chars = ""
    if upper: chars += string.ascii_uppercase
    if lower: chars += string.ascii_lowercase
    if digits: chars += string.digits
    if symbols: chars += "!@#$%^&*()-_=+"
    chars = "".join(c for c in chars if c not in exclude)
    pwd = "".join(secrets.choice(chars) for _ in range(length))
    entropy = math.log2(len(chars)**length)
    return pwd, entropy

def gen_passphrase(words=5, separator="-", capitalize=False):
    chosen = [secrets.choice(WORDLIST) for _ in range(words)]
    if capitalize: chosen = [w.capitalize() for w in chosen]
    phrase = separator.join(chosen)
    entropy = math.log2(len(WORDLIST)**words)
    return phrase, entropy

def main():
    p = argparse.ArgumentParser(description="Password generator")
    sub = p.add_subparsers(dest="cmd")
    pw = sub.add_parser("password"); pw.add_argument("-l", "--length", type=int, default=16)
    pw.add_argument("--no-upper", action="store_true"); pw.add_argument("--no-symbols", action="store_true")
    pw.add_argument("-n", type=int, default=1)
    pp = sub.add_parser("passphrase"); pp.add_argument("-w", "--words", type=int, default=5)
    pp.add_argument("--sep", default="-"); pp.add_argument("--caps", action="store_true")
    pp.add_argument("-n", type=int, default=1)
    args = p.parse_args()
    if args.cmd == "password":
        results = []
        for _ in range(args.n):
            pwd, ent = gen_password(args.length, upper=not args.no_upper, symbols=not args.no_symbols)
            results.append({"password": pwd, "entropy_bits": round(ent, 1)})
        print(json.dumps({"passwords": results}))
    elif args.cmd == "passphrase":
        results = []
        for _ in range(args.n):
            phrase, ent = gen_passphrase(args.words, args.sep, args.caps)
            results.append({"passphrase": phrase, "entropy_bits": round(ent, 1)})
        print(json.dumps({"passphrases": results}))
    else: p.print_help()

if __name__ == "__main__": main()
