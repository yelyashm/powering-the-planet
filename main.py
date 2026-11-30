"""Run the full analysis and save the figures."""

from pathlib import Path

from src.analysis import (decoupling_countries, emissions_gdp_correlation,
                          energy_mix)
from src.cleaning import clean_data
from src.data_loader import load_co2_data, load_energy_data
from src.plots import plot_decoupling, plot_emissions_vs_gdp, plot_energy_mix

FIGURES_DIR = Path("figures")


def main() -> None:
    """Load, clean and analyse the data, then save the plots."""
    FIGURES_DIR.mkdir(exist_ok=True)
    data = clean_data(load_energy_data(), load_co2_data())

    plot_energy_mix(energy_mix(data, "Italy"), "Italy",
                    FIGURES_DIR / "energy_mix_italy.png")

    r, p_value, n = emissions_gdp_correlation(data, year=2019)
    print(f"Correlation (log GDP vs log CO2 per capita, 2019): "
          f"r={r:.2f}, p={p_value:.3g}, n={n} countries")
    plot_emissions_vs_gdp(data, 2019, FIGURES_DIR / "emissions_vs_gdp.png")

    decoupled = decoupling_countries(data, 2000, 2019)
    print(decoupled.head(10).round(1))
    plot_decoupling(decoupled, FIGURES_DIR / "decoupling.png")


if __name__ == "__main__":
    main()
