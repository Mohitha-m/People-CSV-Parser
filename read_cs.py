import csv

# Open and read the CSV
with open("people.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)  # Use DictReader to read rows as dictionaries
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old and lives in {row['City']}")
