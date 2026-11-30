"""Numerical analysis of the cleaned energy and emissions data."""

import numpy as np
import pandas as pd
from scipy import stats

MIX_COLUMNS = [
    "coal_share_energy", "oil_share_energy", "gas_share_energy",
    "nuclear_share_energy", "hydro_share_energy", "solar_share_energy",
    "wind_share_energy",
]


def energy_mix(df: pd.DataFrame, country: str) -> pd.DataFrame:
    """Return the share of each energy source over time for one country.

    Args:
        df: Cleaned DataFrame from clean_data.
        country: Country name, e.g. "Italy".

    Returns:
        A DataFrame indexed by year, one column per energy source
        (percent of primary energy). Years with no data at all are dropped;
        other missing values are set to 0.

    Raises:
        ValueError: If the country is not in the data.
    """
    subset = df[df["country"] == country].set_index("year")
    if subset.empty:
        raise ValueError(f"Country not found: {country}")
    return subset[MIX_COLUMNS].dropna(how="all").fillna(0)


def emissions_gdp_correlation(df: pd.DataFrame, year: int = 2019):
    """Measure how strongly GDP per capita and CO2 per capita are related.

    Both variables are transformed with log10, because they span several
    orders of magnitude across countries.

    Args:
        df: Cleaned DataFrame from clean_data.
        year: Year to analyse.

    Returns:
        A tuple (r, p_value, n_countries): the Pearson correlation
        coefficient, its p-value and the number of countries used.
    """
    data = df[df["year"] == year].dropna(
        subset=["gdp_per_capita", "emissions_per_capita"]
    )
    data = data[data["emissions_per_capita"] > 0]
    r, p_value = stats.pearsonr(
        np.log10(data["gdp_per_capita"]),
        np.log10(data["emissions_per_capita"]),
    )
    return r, p_value, len(data)


def decoupling_countries(df: pd.DataFrame, start_year: int = 2000,
                         end_year: int = 2019,
                         min_population: float = 5e6) -> pd.DataFrame:
    """Find countries whose GDP grew while their total CO2 emissions fell.

    Args:
        df: Cleaned DataFrame from clean_data.
        start_year: First year of the comparison.
        end_year: Last year of the comparison.
        min_population: Ignore countries smaller than this in end_year.

    Returns:
        A DataFrame indexed by country with the percentage change of GDP
        and of CO2, sorted from the largest emissions drop.
    """
    gdp = df.pivot(index="country", columns="year", values="gdp")
    co2 = df.pivot(index="country", columns="year", values="co2")
    population = df[df["year"] == end_year].set_index("country")["population"]

    result = pd.DataFrame({
        "gdp_change_pct": (gdp[end_year] / gdp[start_year] - 1) * 100,
        "co2_change_pct": (co2[end_year] / co2[start_year] - 1) * 100,
    }).dropna()
    result = result[(result["gdp_change_pct"] > 0)
                    & (result["co2_change_pct"] < 0)]
    result = result[population.reindex(result.index) >= min_population]
    return result.sort_values("co2_change_pct")
