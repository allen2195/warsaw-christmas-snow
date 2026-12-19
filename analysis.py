"""How often is Christmas white in Warsaw?

Fun project 5. Uses Open-Meteo ERA5 archive data for Warsaw and
summarises 24 to 26 December for each year from 1980 to 2025.
Standard library only: run `python analysis.py`.
"""

import json
import urllib.parse
import urllib.request
from collections import defaultdict
from statistics import mean

PARAMS = {
    "latitude": 52.2297,
    "longitude": 21.0122,
    "start_date": "1980-12-24",
    "end_date": "2025-12-26",
    "daily": "temperature_2m_mean,temperature_2m_min,snowfall_sum",
    "timezone": "Europe/Warsaw",
}
URL = "https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode(PARAMS)


def main():
    with urllib.request.urlopen(URL) as response:
        daily = json.load(response)["daily"]

    rows = [
        {
            "date": date,
            "year": int(date[:4]),
            "t_mean": t_mean,
            "t_min": t_min,
            "snowfall": snowfall,
        }
        for date, t_mean, t_min, snowfall in zip(
            daily["time"],
            daily["temperature_2m_mean"],
            daily["temperature_2m_min"],
            daily["snowfall_sum"],
        )
        if date[5:] in {"12-24", "12-25", "12-26"}
    ]

    by_year = defaultdict(list)
    for row in rows:
        by_year[row["year"]].append(row)

    snowy = sum(
        1 for days in by_year.values() if any(day["snowfall"] > 0 for day in days)
    )
    freezing_nights = sum(1 for row in rows if row["t_min"] < 0)
    yearly_mean = {
        year: mean(day["t_mean"] for day in days)
        for year, days in by_year.items()
    }
    warmest = max(yearly_mean, key=yearly_mean.get)
    coldest = min(yearly_mean, key=yearly_mean.get)

    print(f"Christmases studied: {len(by_year)} (1980 to 2025)")
    print(f"Days in window: {len(rows)}")
    print(
        f"Snow on at least one day: {snowy} of {len(by_year)} "
        f"({snowy / len(by_year):.0%})"
    )
    print(f"Mean temperature: {mean(row['t_mean'] for row in rows):.2f} C")
    print(
        f"Nights below freezing: {freezing_nights} of {len(rows)} "
        f"({freezing_nights / len(rows):.0%})"
    )
    print(f"Warmest Christmas: {warmest} at {yearly_mean[warmest]:.1f} C")
    print(f"Coldest Christmas: {coldest} at {yearly_mean[coldest]:.1f} C")


if __name__ == "__main__":
    main()
