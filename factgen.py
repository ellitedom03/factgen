#!/usr/bin/env python3
"""FactGen — Random fact generator. HamdenTwins Digital. MIT."""
import sys, random, argparse
V="1.0.0"
FACTS = [
    "Honey never spoils. Archaeologists found 3000-year-old honey in Egyptian tombs.",
    "A day on Venus is longer than a year on Venus.",
    "Bananas are berries, but strawberries aren't.",
    "The first computer bug was an actual moth found in a relay in 1947.",
    "There are more possible chess games than atoms in the observable universe.",
    "Octopuses have three hearts and blue blood.",
    "The inventor of the Pringles can is buried in one.",
    "A cloud can weigh over a million pounds.",
    "The shortest war in history lasted 38 minutes.",
    "Scotland's national animal is the unicorn.",
]
def main():
    p = argparse.ArgumentParser(description=f"FactGen v{V}")
    p.add_argument("--count","-n",type=int,default=1)
    a = p.parse_args()
    for _ in range(a.count):
        print(f"  {random.choice(FACTS)}")
