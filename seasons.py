import sys
from datetime import date

import datetime

import inflect

p = inflect.engine()

def main():
    user_input = input("Enter a date: ")
    try:
      date  = datetime.date.fromisoformat(user_input)
    except ValueError:
        sys.exit("Invalid Date")

        today = datetime.date.today()
        diff = today - birth_date

        total_minutes = diff.days * 24 * 60

        print(minutes_to_words(total_minutes))

def minutes_to_words(minutes):
    # Convert the integer to English words, actively removing the word "and"
    words = p.number_to_words(minutes, andword="")

    # Capitalize the very first letter of the string and append "minutes"
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()