import ipaddress
import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    matches = re.search(r"^([0-9]+)\.([0-9]+)\.([0-9]+)\.([0-9]+)$", ip)

   # if 7 <= len(ip) <= 15:
    #    return True
    #else:
     #   return False
import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # Check if the string strictly follows the pattern of 4 groups of digits separated by dots
    if re.search(r"^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$", ip):
        parts = ip.split(".")
        for part in parts:
            if int(part) > 255:
                return False
        return True

    return False


if __name__ == "__main__":
    main()

...


if __name__ == "__main__":
    main()