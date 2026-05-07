#!/usr/bin/env python

import sys
import unicodedata

START, END = ord(' '), sys.maxunicode + 1


def find(*query_words, start=START, end=END):
    query = {w.upper() for w in query_words}
    for code in range(start, end):
        char = chr(code)
        name = unicodedata.name(char, None)
        if name and query.issubset(name.split()):
            print(f'U+{code:06X} {char} {name}')


def main(words):
    if words:
        find(*words)
    else:
        print("""
Character Finder

Syntax:
    cf NAME1 NAME2

Example:
    cf snow
""")


if __name__ == '__main__':
    main(sys.argv[1:])
