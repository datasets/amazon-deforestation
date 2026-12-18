How fast is the Amazon being cleared, and is it slowing? This dataset gives the area of rainforest cut down each year in Brazil's Legal Amazon since 1988, in total and for each of its nine states, from PRODES, the satellite monitoring programme of Brazil's National Institute for Space Research (INPE).

## What stands out

- **Clearing fell to a record low.** INPE estimates that 3,335 km² was cleared in the year to July 2026, the lowest since records began in 1988 and about a ninth of the peak of 29,059 km² in 1995. The previous low was 4,571 km² in 2012.
- **Five years of falls after a rise.** Clearing rose from 7,536 km² in 2018 to 13,038 km² in 2021, and has fallen every year since: 11,594 km² in 2022, then 9,064, 6,518, 5,731 and now 3,335 km².
- **Half a million square kilometres since 1988.** About 507,000 km² has been cleared over the period, roughly the area of Spain.
- **Pará clears the most.** It accounted for about a third of clearing in 2026 (1,130 km²), ahead of Mato Grosso (849 km²) and Amazonas (525 km²).

## Data

- `data/annual.csv`: forest cleared in the Legal Amazon each PRODES year, in square kilometres. The latest year is a preliminary estimate.
- `data/by-state.csv`: the same for each of the nine states: Acre, Amapá, Amazonas, Maranhão, Mato Grosso, Pará, Rondônia, Roraima and Tocantins.

A PRODES year runs from August to July and is named after the year it ends.

## Method and caveats

PRODES maps clear-cutting of primary forest from Landsat-class satellite images taken mostly in the dry season, and INPE turns the mapped areas into an annual rate. It counts clear-cut only, not forest degraded by fire or logging, and only in areas that were forest; the Legal Amazon also includes savanna (Cerrado) that PRODES Amazon does not cover. The 1993 and 1994 figures are a single two-year average. The latest year is INPE's estimate from a sample of images and is usually revised by a few percent when the final figure comes out the following year.

## Source and licence

INPE, [PRODES Legal Amazon deforestation rates](https://terrabrasilis.dpi.inpe.br/app/dashboard/deforestation/biomes/legal_amazon/rates) on the TerraBrasilis platform, retrieved 19 December 2026 and archived in `archive/`. INPE's [licence](https://terrabrasilis.dpi.inpe.br/en/citations-and-use-licence/): "The work, Brazilian biomes monitoring program of NATIONAL INSTITUTE FOR SPACE RESEARCH. COORDINATION-GENERAL OFFICE OF EARTH SCIENCES, is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License." This dataset is shared under the same licence. Credit: INPE, PRODES (BiomasBR programme).

## Upkeep

Living, updated monthly. INPE publishes a preliminary estimate for each year in the autumn and the final figure the next year; a GitHub Action (`.github/workflows/update.yml`) checks on the 15th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
