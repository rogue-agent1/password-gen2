#!/usr/bin/env python3
"""passwd_gen2 - Password generator (random, passphrase, pronounceable)."""
import sys, random, string, math
def random_password(length=16, upper=True, digits=True, symbols=True):
    chars=string.ascii_lowercase
    if upper: chars+=string.ascii_uppercase
    if digits: chars+=string.digits
    if symbols: chars+="!@#$%^&*()-_=+"
    return "".join(random.SystemRandom().choice(chars) for _ in range(length))
def passphrase(words=4, sep="-", capitalize=True):
    WORDS=["apple","brave","cloud","dance","eagle","flame","grape","house","ivory","jewel","knife","lemon","maple","night","ocean","piano","queen","river","stone","tiger","unity","valve","world","xenon","youth","zebra","arrow","beach","crown","delta","ember","frost","ghost","haste","index","joker","karma","lunar","mango","nexus","orbit","prism","quest","radar","solar","tempo","ultra","venom","wrath","xerox","yield","zephyr"]
    selected=random.SystemRandom().sample(WORDS,min(words,len(WORDS)))
    if capitalize: selected=[w.capitalize() for w in selected]
    return sep.join(selected)
def pronounceable(length=10):
    consonants="bcdfghjklmnpqrstvwxyz"; vowels="aeiou"
    pw=""
    for i in range(length):
        pw+=random.choice(consonants if i%2==0 else vowels)
    return pw
def entropy(password):
    pool=0
    if any(c in string.ascii_lowercase for c in password): pool+=26
    if any(c in string.ascii_uppercase for c in password): pool+=26
    if any(c in string.digits for c in password): pool+=10
    if any(c in string.punctuation for c in password): pool+=32
    return len(password)*math.log2(pool) if pool else 0
if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else "random"
    n=int(sys.argv[2]) if len(sys.argv)>2 else 1
    for _ in range(n):
        if mode=="random": pw=random_password()
        elif mode=="phrase": pw=passphrase()
        elif mode=="pronounce": pw=pronounceable()
        elif mode=="pin": pw="".join(random.SystemRandom().choice(string.digits) for _ in range(6))
        else: pw=random_password()
        print(f"  {pw}  ({entropy(pw):.0f} bits)")
