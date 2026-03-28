#!/usr/bin/env python3
"""z_algorithm - Z-algorithm for string matching."""
import argparse

def z_array(s: str) -> list:
    n = len(s)
    z = [0] * n
    z[0] = n
    l, r = 0, 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z

def z_search(text: str, pattern: str) -> list:
    concat = pattern + "$" + text
    z = z_array(concat)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(concat)) if z[i] == m]

def main():
    p = argparse.ArgumentParser(description="Z-algorithm search")
    p.add_argument("pattern"); p.add_argument("text", nargs="?")
    p.add_argument("-f", "--file")
    p.add_argument("-z", "--show-array", action="store_true")
    args = p.parse_args()
    if args.show_array:
        z = z_array(args.pattern)
        print(f"Z-array: {z}")
        return
    if args.file: text = open(args.file).read()
    elif args.text: text = args.text
    else: import sys; text = sys.stdin.read()
    matches = z_search(text, args.pattern)
    print(f"Matches: {len(matches)} at {matches[:20]}")

if __name__ == "__main__":
    main()
