"""Download and load the Our World in Data energy dataset."""

from pathlib import Path

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv"
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "owid-energy-data.csv"


def download_data(url: str = DATA_URL, path: Path = DATA_PATH) -> Path:
    """Download the dataset from the web and save it locally.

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


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the dataset into a DataFrame, downloading it if it is missing.

    Args:
        path: Location of the CSV file.

    Returns:
        A DataFrame with one row per country and year.

    Raises:
        ValueError: If the file exists but cannot be read as a CSV.
    """
    if not path.exists():
        download_data(path=path)
    try:
        return pd.read_csv(path)
    except (pd.errors.ParserError, pd.errors.EmptyDataError) as error:
        raise ValueError(f"File {path} is not a valid CSV") from error


if __name__ == "__main__":
    data = load_data()
    print(data.shape)
    print(list(data.columns))
