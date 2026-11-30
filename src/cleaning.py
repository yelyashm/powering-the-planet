"""Clean and merge the Our World in Data energy and CO2 datasets."""

import pandas as pd

ENERGY_COLUMNS = [
    "country", "year", "iso_code", "population", "gdp",
    "renewables_share_energy", "fossil_share_energy", "coal_share_energy",
    "oil_share_energy", "gas_share_energy", "nuclear_share_energy",
    "hydro_share_energy", "solar_share_energy", "wind_share_energy",
]
CO2_COLUMNS = ["country", "year", "co2", "co2_per_capita"]


def clean_data(energy: pd.DataFrame, co2: pd.DataFrame,
               start_year: int = 1990) -> pd.DataFrame:
    """Merge energy and CO2 data, keeping only real countries.

    Args:
        energy: Raw energy DataFrame (from load_energy_data).
        co2: Raw CO2 DataFrame (from load_co2_data).
        start_year: First year to keep.

    Returns:
        One row per country and year, with extra columns gdp_per_capita
        (GDP per person) and emissions_per_capita (tonnes of CO2 per person).

    Raises:
        KeyError: If a required column is missing from an input table.
    """
    for name, df, cols in [("energy", energy, ENERGY_COLUMNS),
                           ("co2", co2, CO2_COLUMNS)]:
        missing = [col for col in cols if col not in df.columns]
        if missing:
            raise KeyError(f"Missing columns in {name} dataset: {missing}")

    merged = energy[ENERGY_COLUMNS].merge(
        co2[CO2_COLUMNS], on=["country", "year"], how="left"
    )
    # Aggregates (World, Europe...) have no iso_code or one starting with OWID
    merged = merged.dropna(subset=["iso_code"])
    merged = merged[~merged["iso_code"].str.startswith("OWID")]
    merged = merged[merged["year"] >= start_year]
    merged = merged.dropna(subset=["population"])

    merged["gdp_per_capita"] = merged["gdp"] / merged["population"]
    merged = merged.rename(columns={"co2_per_capita": "emissions_per_capita"})
    return merged.reset_index(drop=True)
