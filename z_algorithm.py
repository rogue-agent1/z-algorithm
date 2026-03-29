#!/usr/bin/env python3
"""z_algorithm - Z-function for string matching and repetition detection."""
import sys

def z_function(s):
    n = len(s)
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z

def z_search(text, pattern):
    combined = pattern + "$" + text
    z = z_function(combined)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] == m]

def shortest_period(s):
    z = z_function(s)
    n = len(s)
    for p in range(1, n):
        if n % p == 0 and z[p] == n - p:
            return p
    return n

def test():
    z = z_function("aabxaab")
    assert z == [7, 1, 0, 0, 3, 1, 0]
    assert z_search("ABABDABACDABABCABAB", "ABABCABAB") == [10]
    assert z_search("aaaaaa", "aa") == [0, 1, 2, 3, 4]
    assert z_search("hello", "xyz") == []
    assert shortest_period("abcabc") == 3
    assert shortest_period("aaaa") == 1
    assert shortest_period("abcd") == 4
    print("OK: z_algorithm")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    else:
        print("Usage: z_algorithm.py test")
