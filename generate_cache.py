import pandas as pd
from geopy.geocoders import Nominatim
import time

INPUT_FILE = "grammarschools.csv"
OUTPUT_FILE = "school_cache.csv"

print("Loading grammar schools data...")

df = pd.read_csv(INPUT_FILE)
df.columns = df.columns.str.strip()

required_columns = [
    "Region",
    "Area/Authority",
    "School",
    "Gender",
    "Post Code",
    "Website"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise Exception(f"Missing columns: {missing}")

geolocator = Nominatim(user_agent="grammar_school_locator")

cache_data = []

print(f"Processing {len(df)} schools...")

for idx, row in df.iterrows():

    school = str(row["School"]).strip()
    postcode = str(row["Post Code"]).strip()

    print(f"[{idx+1}/{len(df)}] {school} ({postcode})")

    latitude = None
    longitude = None

    try:
        location = geolocator.geocode(
            f"{postcode}, United Kingdom"
        )

        if location:
            latitude = location.latitude
            longitude = location.longitude

            print(f"   ✓ {latitude}, {longitude}")

        else:
            print("   ✗ Postcode not found")

    except Exception as e:
        print(f"   ✗ Error: {e}")

    cache_data.append({
        "Region": row["Region"],
        "Area/Authority": row["Area/Authority"],
        "School": school,
        "Gender": row["Gender"],
        "Post Code": postcode,
        "Website": row["Website"],
        "Latitude": latitude,
        "Longitude": longitude
    })

    time.sleep(1)

cache_df = pd.DataFrame(cache_data)

cache_df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nCache generation complete.")
print(f"Saved to {OUTPUT_FILE}")

print(
    f"Successful geocodes: "
    f"{cache_df['Latitude'].notna().sum()}"
)

print(
    f"Failed geocodes: "
    f"{cache_df['Latitude'].isna().sum()}"
)