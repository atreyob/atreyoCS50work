import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # Regex pattern to validate and capture time components
    pattern = r"^([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM) to ([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM)$"
    match = re.search(pattern, s)
    # Unpack the 6 capture groups
    h1, m1, p1, h2, m2, p2 = match.groups()

    # Format both halves using a helper function
    start_time = format_time(h1, m1, p1)
    end_time = format_time(h2, m2, p2)
    if not match:
        raise ValueError("Invalid time format")


    return f"{start_time} to {end_time}"
    #f in start time to end time


def format_time(hour, minute, period):

    # hour is hour of day , minutes are minutes , period is AM or PM

    if minute is None:
        minute = "00"

    hour_int = int(hour)

    # AM logic: 12 AM is 00 00h , other hours are mulptiles of 12 - we just leave the 12 hour time AS IS
    if period == "AM":
        if hour_int == 12:
            hour_int = 0
    # PM logic: 12 PM is 12 hours. All other PM hours add 12.
    else:
        if hour_int != 12:
            hour_int = hour_int + 12 # add 12 to hour int

    # Format the hour to always be 2 digits (e.g., 9 -> 09) using F string
    return f"{hour_int:02}:{minute}"


if __name__ == "__main__":
    main()