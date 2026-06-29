import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    pattern = r"um\b"
    match = re.findall(pattern, s, flags=re.IGNORECASE)
    no = len(match)
    return no;
    # someway to split the match group - by delimitier


    ...

#expects line of text as string  - return number of times (int) um has appeared , case insestively - onto a word itself
# input - store user input as variable  regex of the input  - then count how many times it appears



...


if __name__ == "__main__":
    main()