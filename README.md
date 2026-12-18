How fast is the Amazon being cleared, and is it slowing? This dataset gives the area of rainforest cut down each year in Brazil's Legal Amazon since 1988, in total and for each of its nine states, from PRODES, the satellite monitoring programme of Brazil's National Institute for Space Research (INPE).

## What stands out

- **Clearing fell to a record low.** INPE estimates that 3,335 km² was cleared in the year to July 2026, the lowest since records began in 1988 and about a ninth of the peak of 29,059 km² in 1995. The previous low was 4,571 km² in 2012.
- **Five years of falls after a rise.** Clearing rose from 7,536 km² in 2018 to 13,038 km² in 2021, and has fallen every year since: 11,594 km² in 2022, then 9,064, 6,518, 5,731 and now 3,335 km².
- **Half a million square kilometres since 1988.** About 507,000 km² has been cleared over the period, roughly the area of Spain.
- **Pará clears the most.** It accounted for about a third of clearing in 2026 (1,130 km²), ahead of Mato Grosso (849 km²) and Amazonas (525 km²).

## Data

- `data/annual.csv`: forest cleared in the Legal Amazon each PRODES year, in square kilometres. The latest year is a preliminary estimate.
- `data/by-state.csv`: the same for each of the nine states, with the same `preliminary` flag: Acre, Amapá, Amazonas, Maranhão, Mato Grosso, Pará, Rondônia, Roraima and Tocantins.

A PRODES year runs from August to July and is named after the year it ends.

## Method and caveats

PRODES maps clear-cutting of primary forest from Landsat-class satellite images taken mostly in the dry season, and INPE models an annual rate from the mapped areas, adjusting for cloud cover and image dates. It counts clear-cut only, not forest degraded by fire or logging, and only in areas that were forest; the Legal Amazon's savanna and other non-forest land is covered by other PRODES products. The 1993 and 1994 figures are a single two-year average, and state figures before 1993 are rounded to tens. The latest year is INPE's estimate from the satellite tiles where most clearing happens (271 of 516 in 2026) and is usually revised by a few percent when the final figure comes out in the first half of the following year (2025's moved from 5,796 to 5,731 km²); the `preliminary` column marks years not yet final.

## Source and licence

INPE, [PRODES Legal Amazon deforestation rates](https://terrabrasilis.dpi.inpe.br/app/dashboard/deforestation/biomes/legal_amazon/rates) on the TerraBrasilis platform, retrieved 19 December 2026 and archived in `archive/`. INPE's [licence](https://terrabrasilis.dpi.inpe.br/en/citations-and-use-licence/): "The work, Brazilian biomes monitoring program of NATIONAL INSTITUTE FOR SPACE RESEARCH. COORDINATION-GENERAL OFFICE OF EARTH SCIENCES, is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License." This dataset is shared under the same licence. Credit: INPE, PRODES (BiomasBR programme). INPE asks that the method be cited as: Almeida, C. A. et al. (2022), Metodologia utilizada nos sistemas Prodes e Deter, 2nd edition, São José dos Campos: INPE (http://urlib.net/ibi/8JMKD3MGP3W34T/47GAF6S).

## Upkeep

Living, updated monthly. INPE publishes a preliminary estimate for each year in the autumn and the final figure the next year; a GitHub Action (`.github/workflows/update.yml`) checks on the 15th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
