"""Download and load the Our World in Data energy and CO2 datasets."""

from pathlib import Path

import pandas as pd

ENERGY_URL = "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv"
CO2_URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ENERGY_PATH = DATA_DIR / "owid-energy-data.csv"
CO2_PATH = DATA_DIR / "owid-co2-data.csv"


def download_data(url: str, path: Path) -> Path:
    """Download a CSV file from the web and save it locally.

    Args:
        url: Address of the CSV file.
        path: Where to save the file on disk.

    Returns:
        The path of the saved file.

    Raises:
        RuntimeError: If the download fails.
    """
    path.parent.mkdir(exist_ok=True)
    try:
        df = pd.read_csv(url)
    except Exception as error:
        raise RuntimeError(f"Could not download data from {url}") from error
    df.to_csv(path, index=False)
    return path


def load_data(url: str, path: Path) -> pd.DataFrame:
    """Load a CSV into a DataFrame, downloading it first if it is missing.

    Args:
        url: Address used to download the file if it is not on disk.
        path: Location of the local CSV file.

    Returns:
        A DataFrame with one row per country and year.

    Raises:
        ValueError: If the file exists but cannot be read as a CSV.
    """
    if not path.exists():
        download_data(url, path)
    try:
        return pd.read_csv(path)
    except (pd.errors.ParserError, pd.errors.EmptyDataError) as error:
        raise ValueError(f"File {path} is not a valid CSV") from error


def load_energy_data() -> pd.DataFrame:
    """Load the OWID energy dataset (energy mix, GDP, population)."""
    return load_data(ENERGY_URL, ENERGY_PATH)


def load_co2_data() -> pd.DataFrame:
    """Load the OWID CO2 dataset (total and per-capita CO2 emissions)."""
    return load_data(CO2_URL, CO2_PATH)


if __name__ == "__main__":
    print(load_energy_data().shape)
    print(load_co2_data().shape)
