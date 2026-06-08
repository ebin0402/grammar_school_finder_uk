from flask import Flask, render_template, request
import pandas as pd
import folium
from geopy.distance import geodesic
from geopy.geocoders import Nominatim

app = Flask(__name__)

CACHE_FILE = "school_cache.csv"
SEARCH_RADIUS = 10  # miles

print("Loading school cache...")

schools = pd.read_csv(CACHE_FILE)

schools.columns = schools.columns.str.strip()

required_columns = [
    "Region",
    "Area/Authority",
    "School",
    "Gender",
    "Post Code",
    "Website",
    "Latitude",
    "Longitude"
]

missing = [c for c in required_columns if c not in schools.columns]

if missing:
    raise Exception(
        f"Missing columns in cache: {missing}"
    )

schools = schools.dropna(
    subset=["Latitude", "Longitude"]
)

schools["Latitude"] = pd.to_numeric(
    schools["Latitude"],
    errors="coerce"
)

schools["Longitude"] = pd.to_numeric(
    schools["Longitude"],
    errors="coerce"
)

schools = schools.dropna(
    subset=["Latitude", "Longitude"]
)

print(f"Loaded {len(schools)} schools.")

geolocator = Nominatim(
    user_agent="grammar_school_search"
)


@app.route("/", methods=["GET", "POST"])
def index():

    results = []
    map_html = None
    message = None

    if request.method == "POST":

        postcode = request.form[
            "postcode"
        ].strip().upper()

        try:

            location = geolocator.geocode(
                f"{postcode}, United Kingdom"
            )

            if not location:

                message = (
                    f"Postcode '{postcode}' "
                    f"not found."
                )

                return render_template(
                    "index.html",
                    results=[],
                    map_html=None,
                    message=message
                )

            search_coords = (
                location.latitude,
                location.longitude
            )

            school_map = folium.Map(
                location=search_coords,
                zoom_start=10
            )

            folium.Marker(
                search_coords,
                popup=f"Search: {postcode}",
                tooltip="Search Postcode",
                icon=folium.Icon(
                    color="red"
                )
            ).add_to(school_map)

            folium.Circle(
                location=search_coords,
                radius=16093,  # 10 miles
                color="red",
                fill=True,
                fill_opacity=0.1
            ).add_to(school_map)

            for _, row in schools.iterrows():

                school_coords = (
                    row["Latitude"],
                    row["Longitude"]
                )

                distance = geodesic(
                    search_coords,
                    school_coords
                ).miles

                if distance <= SEARCH_RADIUS:

                    results.append({
                        "School": row["School"],
                        "Region": row["Region"],
                        "Authority":
                            row["Area/Authority"],
                        "Gender":
                            row["Gender"],
                        "Post Code":
                            row["Post Code"],
                        "Website":
                            row["Website"],
                        "Distance":
                            round(distance, 2)
                    })

                    popup_html = f"""
                    <b>{row['School']}</b><br>
                    Gender: {row['Gender']}<br>
                    Authority: {row['Area/Authority']}<br>
                    Postcode: {row['Post Code']}<br>
                    Distance: {distance:.2f} miles<br>
                    <a href="{row['Website']}"
                       target="_blank">
                       School Website
                    </a>
                    """

                    folium.Marker(
                        school_coords,
                        popup=popup_html,
                        tooltip=row["School"],
                        icon=folium.Icon(
                            color="blue"
                        )
                    ).add_to(school_map)

            results.sort(
                key=lambda x:
                x["Distance"]
            )

            if results:

                message = (
                    f"{len(results)} "
                    f"grammar school(s) "
                    f"found within "
                    f"{SEARCH_RADIUS} miles."
                )

            else:

                message = (
                    f"No grammar schools "
                    f"found within "
                    f"{SEARCH_RADIUS} miles "
                    f"of {postcode}."
                )

            map_html = (
                school_map._repr_html_()
            )

        except Exception as e:

            message = f"Error: {str(e)}"

    return render_template(
        "index.html",
        results=results,
        map_html=map_html,
        message=message
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )