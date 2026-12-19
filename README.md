Passengers made 1.83 billion journeys on Britain's railways in the year to March 2026, the most of any year from 1928 on and above the pre-pandemic peak of 1.75 billion in 2018-19. Journeys had halved between the end of the Second World War and 1982, when they fell to 630 million, then nearly trebled from that low. This dataset gives the number of passenger journeys on Great Britain's national rail network every year since 1872, from the Office of Rail and Road (ORR).

## What stands out

- **The pandemic cut rail travel to the lowest level in the series**: 388 million journeys in 2020-21, against 1.74 billion the year before.
- **Journeys rose from 735 million in 1994-95 to 1.75 billion in 2018-19**, more than doubling in 24 years.
- **The series shows higher figures in the early 1920s, peaking at 2.19 billion in 1920**, but it falls by a quarter between 1927 and 1928 with no break flagged, which suggests the earlier years counted journeys more broadly.

## Data

- `data/gb-rail-passenger-journeys.csv`: one row per year: passenger journeys in millions, for calendar years from 1872 to 1983 and for financial years (April to March) from 1984-85, with ORR's flags for provisional figures and breaks in the series.

Journeys cover the national rail network, including open access operators, but not the London Underground, light rail or Eurostar. ORR built the series from several sources (railway returns to 1937, the Department for Transport to 1986, then ticketing systems), and marks breaks where the source or method changed, in 1938, 1986-87, 1999-2000, 2020-21 and 2021-22; figures either side of a break are not strictly comparable. The fall from 1,651 million journeys in 1927 to 1,250 million in 1928 is not flagged as a break, but another railway series of the time (NBER's monthly series, excluding the Underground) shows no such fall, so figures before 1928 are best not compared with later ones. There are no figures for the war years 1914 to 1918 and 1939 to 1945, nor for January to March 1984. Figures from 2020-21 are provisional.

## Source and licence

Office of Rail and Road, [Passenger rail usage statistics](https://dataportal.orr.gov.uk/statistics/usage/passenger-rail-usage/), Table 1220: Passenger journeys, Great Britain, January 1872 to March 2026 (published 18 June 2026). Early figures are from B.R. Mitchell, British Historical Statistics (2011), via the National Infrastructure Commission. ORR's [terms and conditions](https://www.orr.gov.uk/terms-and-conditions) allow reuse under the Open Government Licence. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated annually. ORR publishes the table each June (next on 17 June 2027); a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are for the year to March 2026.
