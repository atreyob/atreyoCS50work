import sys
import csv

# 1. Check command-line arguments
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1]
output_file = sys.argv[2]

# List to hold our cleaned data
students = []

# 2. Try to read the input file
try:
    with open(input_file, "r") as file:
        reader = csv.DictReader(file)

        # Loop through each row in the CSV
        for row in reader:
            # Split the name by the comma and space
            last, first = row["name"].split(", ")

            # Append a new dictionary with the corrected format
            students.append({
                "first": first,
                "last": last,
                "house": row["house"]
            })

except FileNotFoundError:
    sys.exit(f"Could not read {input_file}")

# 3. Write to the new output file
with open(output_file, "w") as file:
    # Set up the new column headers
    writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])

    # Write the top header row
    writer.writeheader()

    # Write all the cleaned student dictionaries into the file
    for student in students:
        writer.writerow(student)   