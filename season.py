# 1. Read data/field_crops.csv
import csv

# 1. Ask the user for a crop and a region

choice = input("Search with:\n1. Region\n2. Crop\n3. Both\nType 1, 2 or 3: ")

if choice == "1":
    region = input("Enter area name: ")
    crop = ""
elif choice == "2":
    crop = input("Enter crop name: ")
    region = ""
else:
    crop = input("Enter crop name: ")
    region = input("Enter area name: ")

# 2  Open the data file

with open('data/field_crops.csv', 'r') as csv_file:
    csv_reader = csv.reader(csv_file)
    found = False

# 3. Find the row matching both crop and region
    for row in csv_reader:
        if (row =="" or crop in  row[0]) and (region =="" or region in row[2]):
            print("Region:", row[2])
            print("Season:", row[3])
            print("---")
            found = True
    if not found:
        print("No documented data")

# 4. Show the season, or a "no documented data" reply, missing documentation does not mean the crop cannot grow there
