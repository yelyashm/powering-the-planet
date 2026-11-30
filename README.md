# Powering the Planet

How do countries produce and consume energy, and what does it cost the planet?
This project analyses decades of global energy and CO2 data to study the
energy transition. It was built for the Python module of *Coding for Data
Science and Data Management* (A.Y. 2026/27).

## Questions

1. How has the energy mix (coal, oil, gas, nuclear, hydro, solar, wind) of a country evolved over time?
2. How are CO2 emissions per person related to GDP per person?
3. Which countries grew their economy while reducing their total CO2 emissions?

## Data sources

Both datasets are published by [Our World in Data](https://ourworldindata.org)
and are downloaded automatically the first time the code runs (they are not
stored in the repository):

- [Energy data](https://github.com/owid/energy-data): energy mix, population, GDP.
- [CO2 data](https://github.com/owid/co2-data): total and per-capita CO2 emissions.

## Project structure

    src/data_loader.py   download and load the CSV files (with error handling)
    src/cleaning.py      merge the tables, remove aggregates, compute per-capita values
    src/analysis.py      numerical analysis with numpy and scipy
    src/plots.py         matplotlib figures
    main.py              runs the whole pipeline and saves the figures
    notebooks/analysis.ipynb   notebook that presents the analysis
    figures/             generated plots
    requirements.txt     Python dependencies

## Setup

    git clone https://github.com/yelyashm/powering-the-planet.git
    cd powering-the-planet
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

## Usage

Run the full pipeline (prints the results and saves the plots in `figures/`):

    python3 main.py

Open the notebook:

    jupyter notebook notebooks/analysis.ipynb

## Method

- Only real countries are kept: aggregates such as *World* or *Europe* are removed using the ISO code.
- The analysis covers the years from 1990 onwards.
- GDP per capita is GDP divided by population; CO2 per capita comes from the CO2 dataset.
- The relation between wealth and emissions is measured with the Pearson correlation of the log10 of both variables (2019).
- "Decoupling" countries are those with population above 5 million whose GDP grew and total CO2 fell between 2000 and 2019.

## Main results

- GDP per capita and CO2 per capita are strongly correlated (r = 0.92 in 2019, 164 countries).
- Several European countries grew their economy while cutting emissions, e.g. Denmark (GDP +35%, CO2 -43%), the United Kingdom and Italy.

## Limitations

- Correlation does not imply causation.
- The GDP series ends in 2022, so the latest years are not used in the GDP analysis.
- Emissions are territorial: CO2 emitted for imported goods is attributed to the producing country.

## Notes on the emissions data

- `co2` is annual total CO2 emissions, excluding land-use change (Global Carbon Project, processed by Our World in Data).
- Emissions are territorial: they cover emissions produced within a country's borders, not those embodied in imported goods.
- International aviation and shipping are not attributed to individual countries.

## Notes on the emissions data

- `co2` is annual total CO2 emissions, excluding land-use change (Global Carbon Project, processed by Our World in Data).
- Emissions are territorial: they cover emissions produced within a country's borders, not those embodied in imported goods.
- International aviation and shipping are not attributed to individual countries.
