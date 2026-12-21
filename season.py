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
# 2. Normalize known spellings before searching.
from difflib import get_close_matches

ALIASES = {"ذره": "ذرة"}
crop = crop.strip()
crop = ALIASES.get(crop, crop)
region = region.strip()

with open("data/field_crops.csv", encoding="utf-8-sig", newline="") as csv_file:
    csv_reader = csv.reader(csv_file)
    next(csv_reader, None)  # Skip the header.
    rows = [row for row in csv_reader if len(row) >= 4]

# 3. Keep the selected crop and region filters.
found = False
for row in rows:
    if (not crop or crop in row[0]) and (not region or region in row[2]):
        print("المحصول:", row[0])
        print("المنطقة:", row[2])
        print("الموسم:", row[3])
        print("---")
        found = True

# 4. Suggest names only if the crop itself was not found.
if not found:
    print("ما في بيانات موثقة للبحث ده.")
    crop_names = sorted({row[0] for row in rows if row[0]})
    if crop and not any(crop in name for name in crop_names):
        suggestions = get_close_matches(crop, crop_names, n=3, cutoff=0.6)
        if suggestions:
            print("هل تقصد: " + "، ".join(suggestions) + "؟")
