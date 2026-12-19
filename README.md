# How Often Is Christmas White in Warsaw?

**Fun project 5.** A coin flip, roughly. In 46 Christmases from 1980 to 2025, snow fell on at least one day between 24 and 26 December in 22 of them, or 48% of the time.

## Question

Warsaw sits close enough to freezing at Christmas that a small temperature shift can decide between rain, wet streets and snow. How often has snow actually fallen over the three Christmas days, and how cold is a typical Warsaw Christmas?

## Headline results

| Metric | Result |
| --- | --- |
| Christmases studied | 46 (1980 to 2025) |
| Christmas window | 24 to 26 December (138 days) |
| Snow on at least one day | 22 of 46 Christmases (48%) |
| Christmases with no snow in the window | 24 of 46 (52%) |
| Mean temperature | -0.04 °C |
| Nights below freezing | 64% |
| Warmest Christmas | 2015, at 7.0 °C |
| Coldest Christmas | 2002, at -13.7 °C |

## What it means

- A white Christmas in Warsaw is close to a coin flip: snow fell during the three-day window in just under half of the 46 Christmases studied.
- The average Christmas temperature of -0.04 °C sits almost exactly at freezing point, which helps explain why outcomes vary so much from year to year.
- Frosty nights are more common than snowfall: 64% of nights in the window dropped below freezing.
- The range is wide. The warmest Christmas in the period, 2015 at 7.0 °C, and the coldest, 2002 at -13.7 °C, are more than 20 degrees apart.

## Method and data

- **Source:** Open-Meteo Historical Weather API, ERA5 reanalysis data for Warsaw.
- **Period:** 24 to 26 December for each year from 1980 to 2025, giving 46 Christmases and 138 days.
- **Daily variables:** mean temperature (`temperature_2m_mean`), minimum temperature (`temperature_2m_min`) and snowfall (`snowfall_sum`).
- **Snowy Christmas:** a Christmas where snowfall was recorded on at least one of 24, 25 or 26 December.
- **Night below freezing:** a day in the window with a minimum temperature below 0 °C.
- **Warmest and coldest Christmas:** ranked by mean temperature across the three days.
- **Reproducibility:** run `python analysis.py`. The script uses only the Python standard library, queries the Open-Meteo archive API, filters to 24 to 26 December and prints every headline result above.

## Caveats

- ERA5 is a gridded reanalysis, not a single weather station record, so values describe conditions for the Warsaw grid area rather than one street or rooftop.
- Snowfall recorded on a day is not the same as snow lying on the ground all day. Snow can fall and melt, and snow that fell before 24 December is outside this window.
- This is a descriptive summary of 46 Christmases. It is not a forecast for the next Christmas and it does not, on its own, attribute any change over time to a cause.

## Tools

Python (standard library only), Open-Meteo ERA5 archive API.
