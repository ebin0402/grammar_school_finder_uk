# Grammar School Finder

A lightweight Flask web application for locating UK grammar schools within a 10-mile radius of a given postcode. The project uses a cached school dataset, geocoding, distance calculation, and interactive map display.

## Features

- Search UK grammar schools by postcode
- Find schools within a fixed 10-mile radius
- Display results in a sortable table with distance and website links
- Render an interactive Leaflet map using Folium
- Cache school coordinates for faster search performance

## Repository Structure

- `app.py` — Flask application and search logic
- `generate_cache.py` — Builds `school_cache.csv` by geocoding postcodes from `grammarschools.csv`
- `grammarschools.csv` — Raw grammar school dataset
- `school_cache.csv` — Cached dataset with latitude/longitude values
- `templates/index.html` — Web UI template for search form, results, and map

## Requirements

- Python 3.8+
- Flask
- pandas
- folium
- geopy

## Setup

1. Clone or copy the repository.
2. Create a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install flask pandas folium geopy
```

4. Generate the cached school dataset (optional if `school_cache.csv` already exists):

```bash
python generate_cache.py
```

> Note: `generate_cache.py` uses the Nominatim geocoding service and includes a delay between requests to comply with usage policy.

## Running the Application

Start the Flask web app:

```bash
python app.py
```

Then open the browser at:

```
http://127.0.0.1:5000
```

## Usage

1. Enter a UK postcode in the search field.
2. Submit the form to find grammar schools within 10 miles.
3. View the map and table results.

## Notes

- The search radius is currently fixed at 10 miles in `app.py`.
- Postcode lookups rely on the Nominatim geocoder and may fail if the postcode is invalid or rate-limited.
- The cached dataset includes schools only if latitude and longitude values are available.

## License

This repository does not include an explicit license. Add a `LICENSE` file if you want to define reuse terms.
