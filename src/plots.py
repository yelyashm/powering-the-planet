"""Plotting functions for the energy and emissions analysis."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def plot_energy_mix(mix: pd.DataFrame, country: str, path: Path) -> None:
    """Draw a stacked area chart of the energy mix and save it.

    Args:
        mix: Output of energy_mix (years as index, one column per source).
        country: Country name, used in the title.
        path: File where the figure is saved.
    """
    labels = [col.replace("_share_energy", "") for col in mix.columns]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.stackplot(mix.index, mix.T.values, labels=labels)
    ax.set_title(f"Energy mix of {country}")
    ax.set_xlabel("Year")
    ax.set_ylabel("Share of primary energy (%)")
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5))
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_emissions_vs_gdp(df: pd.DataFrame, year: int, path: Path) -> None:
    """Draw a scatter plot of CO2 per capita against GDP per capita.

    Args:
        df: Cleaned DataFrame from clean_data.
        year: Year to plot.
        path: File where the figure is saved.
    """
    data = df[df["year"] == year].dropna(
        subset=["gdp_per_capita", "emissions_per_capita"]
    )
    data = data[data["emissions_per_capita"] > 0]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(data["gdp_per_capita"], data["emissions_per_capita"],
               s=np.sqrt(data["population"]) / 200, alpha=0.6)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(f"CO2 emissions vs GDP per capita, {year}")
    ax.set_xlabel("GDP per capita (log scale)")
    ax.set_ylabel("CO2 per capita, tonnes (log scale)")
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_decoupling(result: pd.DataFrame, path: Path, top: int = 10) -> None:
    """Draw a bar chart of the countries with the largest CO2 drop.

    Args:
        result: Output of decoupling_countries.
        path: File where the figure is saved.
        top: Number of countries to show.
    """
    best = result.head(top).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(best.index, best["co2_change_pct"])
    ax.set_title("Countries with growing GDP and falling CO2 emissions")
    ax.set_xlabel("Change in total CO2 emissions (%)")
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
