import pandas as pd
from pathlib import Path


def lataa_data(polku: Path) -> pd.DataFrame:
    return pd.read_csv(polku)


def siivoa_data(df: pd.DataFrame) -> pd.DataFrame:
    # 1. TODO: Poista täysin identtiset duplikaattirivit (drop_duplicates)
    df = df.drop_duplicates()
    # 2. TODO: Siivoa 'tuote'-sarake: poista ylimääräiset välilyönnit (str.strip)
    #          ja yhtenäistä kirjainkoko (esim. str.capitalize)
    df["tuote"] = df["tuote"].str.strip().str.capitalize()

    # 3. TODO: Korjaa 'hinta'-sarake: korvaa pilkut pisteillä (str.replace)
    #          ja muunna numeeriseksi (pd.to_numeric(..., errors="coerce"))
    df["hinta"] = df["hinta"].str.replace(",", ".").astype(float)
    # 4. TODO: Täytä puuttuvat hinnat kunkin tuotteen keskihinnalla
    #          Vinkki: groupby("tuote")["hinta"].transform("mean")
    df["hinta"] = df.groupby("tuote")["hinta"].transform("mean")
    # 5. TODO: Poista rivit, joissa 'maara' puuttuu tai on pienempi tai yhtä suuri kuin 0
    df = df[df["maara"] > 0]
    # 6. TODO: Laske uusi sarake 'kokonaishinta' (hinta * maara)
    df["kokonaishinta"] = df["hinta"] * df["maara"]

    return df


def main() -> None:
    syote = Path("data/myynnit.csv")
    tuloste = Path("data/myynnit_siivottu.csv")

    df = lataa_data(syote)
    siivottu_df = siivoa_data(df)

    siivottu_df.to_csv(tuloste, index=False)
    print(f"Siivous valmis! Tallennettu {len(siivottu_df)} riviä tiedostoon {tuloste}.")
    print("\nMyynti tuotteittain:")
    print(siivottu_df.groupby("tuote")["kokonaishinta"].sum())


if __name__ == "__main__":
    main()