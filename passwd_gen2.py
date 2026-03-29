import argparse, random, string, math

WORDLIST = "correct horse battery staple abandon ability able about above absent absorb abstract absurd abuse access accident account accuse achieve acid acoustic acquire across act action actor actress actual adapt add addict address adjust admit adult advance advice aerobic affair afford afraid again age agent agree ahead aim air airport aisle alarm album alcohol alert alien all alley allow almost alone alpha already also alter always amateur amazing among amount amused analyst anchor ancient anger angle angry animal ankle announce annual".split()

def calc_entropy(length, charset_size):
    return length * math.log2(charset_size)

def gen_password(length=16, upper=True, lower=True, digits=True, symbols=True, exclude=""):
    charset = ""
    if lower: charset += string.ascii_lowercase
    if upper: charset += string.ascii_uppercase
    if digits: charset += string.digits
    if symbols: charset += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    charset = "".join(c for c in charset if c not in exclude)
    pw = "".join(random.choice(charset) for _ in range(length))
    entropy = calc_entropy(length, len(charset))
    return pw, entropy, len(charset)

def gen_passphrase(words=5, separator="-", capitalize=False):
    chosen = [random.choice(WORDLIST) for _ in range(words)]
    if capitalize: chosen = [w.capitalize() for w in chosen]
    phrase = separator.join(chosen)
    entropy = words * math.log2(len(WORDLIST))
    return phrase, entropy

def main():
    p = argparse.ArgumentParser(description="Password generator")
    p.add_argument("-n", "--count", type=int, default=1)
    p.add_argument("-l", "--length", type=int, default=16)
    p.add_argument("--passphrase", action="store_true")
    p.add_argument("-w", "--words", type=int, default=5)
    p.add_argument("--no-upper", action="store_true")
    p.add_argument("--no-symbols", action="store_true")
    p.add_argument("--exclude", default="")
    p.add_argument("--sep", default="-")
    args = p.parse_args()
    for _ in range(args.count):
        if args.passphrase:
            pw, entropy = gen_passphrase(args.words, args.sep)
            print(f"{pw}  [{entropy:.1f} bits]")
        else:
            pw, entropy, cs = gen_password(args.length, not args.no_upper, True, True, not args.no_symbols, args.exclude)
            strength = "weak" if entropy < 40 else "fair" if entropy < 60 else "strong" if entropy < 80 else "very strong"
            print(f"{pw}  [{entropy:.1f} bits, {strength}]")

if __name__ == "__main__":
    main()
