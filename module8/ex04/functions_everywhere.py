#!/usr/bin/env python3
import sys

def shrink(word):
    print(word[0:8])

def enlarge(word):
    while len(word) < 8:
        word = word + "Z"
    print(word)

if len(sys.argv) < 2:
    print("none")
else:
    for param in sys.argv[1:]:
        if len(param) > 8:
            shrink(param)
        elif len(param) < 8:
            enlarge(param)
        else:
            print(param)   