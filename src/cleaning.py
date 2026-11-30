"""Clean the raw Our World in Data energy dataset."""

import pandas as pd

REQUIRED_COLUMNS = [
    "country", "year", "iso_code", "population", "gdp",
    "greenhouse_gas_emissions", "renewables_share_energy",
    "fossil_share_energy", "coal_share_energy", "oil_share_energy",
    "gas_share_energy", "nuclear_share_energy", "hydro_share_energy",
    "solar_share_energy", "wind_share_energy",
]


def clean_data(df: pd.DataFrame, start_year: int = 1990) -> pd.DataFrame:
    """Keep only real countries and the columns needed for the analysis.

    Args:
        df: Raw DataFrame returned by load_data.
        start_year: First year to keep.

    Returns:
        A cleaned DataFrame with two extra columns: gdp_per_capita
        and emissions_per_capita (tonnes of CO2e per person).

    Raises:
        KeyError: If a required column is missing from the input.
    """
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise KeyError(f"Missing columns in the dataset: {missing}")

    cleaned = df[REQUIRED_COLUMNS].copy()
    # Aggregates (World, Europe...) have no iso_code or one starting with OWID
    cleaned = cleaned.dropna(subset=["iso_code"])
    cleaned = cleaned[~cleaned["iso_code"].str.startswith("OWID")]
    cleaned = cleaned[cleaned["year"] >= start_year]
    cleaned = cleaned.dropna(subset=["population"])

    cleaned["gdp_per_capita"] = cleaned["gdp"] / cleaned["population"]
    # Emissions are in million tonnes, so multiply by 1e6 to get tonnes
    cleaned["emissions_per_capita"] = (
        cleaned["greenhouse_gas_emissions"] * 1e6 / cleaned["population"]
    )
    return cleaned.reset_index(drop=True)
