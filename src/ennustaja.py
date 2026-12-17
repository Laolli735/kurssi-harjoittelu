import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


class KukkaEnnustaja:
    def __init__(self, random_state: int = 42) -> None:
        self.iris = load_iris(as_frame=True)
        self.malli = RandomForestClassifier(random_state=random_state)
        self.on_koulutettu = False

    def kouluta(self) -> float:
        """Jakaa datan, kouluttaa mallin ja palauttaa testitarkkuuden (0.0 - 1.0)."""
        X = self.iris.data
        y = self.iris.target

        # TODO: Jaa data opetus- ja testidataan (test_size=0.2, random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # TODO: Kouluta self.malli opetusdatalla (.fit)
        self.malli.fit(X_train, y_train)

        # TODO: Aseta self.on_koulutettu = True
        self.on_koulutettu = True

        # TODO: Laske ja palauta tarkkuus testidatalla (accuracy_score)
        y_pred = self.malli.predict(X_test)
        return accuracy_score(y_test, y_pred)
    pass

    def ennusta(
        self,
        sepal_length: float,
        sepal_width: float,
        petal_length: float,
        petal_width: float,
    ) -> str:
        """Ennustaa kukan lajin nimen annettujen mittojen perusteella."""
        # TODO: Jos mallia ei ole vielä koulutettu (not self.on_koulutettu),
        #       nosta RuntimeError("Malli täytyy kouluttaa ensin.")
        if not self.on_koulutettu:
            raise RuntimeError("Malli täytyy kouluttaa ensin.")

        # TODO: Tarkista, että kaikki 4 mittaa ovat positiivisia (> 0),
        #       muuten nosta ValueError("Mittojen täytyy olla positiivisia.")
        if any(mitta <= 0 for mitta in [sepal_length, sepal_width, petal_length, petal_width]):
            raise ValueError("Mittojen täytyy olla positiivisia.")

        syote = pd.DataFrame(
            [[sepal_length, sepal_width, petal_length, petal_width]],
            columns=self.iris.feature_names,
        )

        # TODO: Tee ennuste self.malli.predict(syote)[0]
        #       ja palauta lajin nimi merkkijonona: str(self.iris.target_names[...])
        ennuste = self.malli.predict(syote)[0]
        return str(self.iris.target_names[ennuste])
    pass


def main() -> None:
    ennustaja = KukkaEnnustaja()
    tarkkuus = ennustaja.kouluta()
    print(f"Malli koulutettu! Testitarkkuus: {tarkkuus:.2%}\n")

    print("Anna kukan mitat senttimetreinä (esim. 5.1, 3.5, 1.4, 0.2):")
    try:
        sl = float(input("Verholehden pituus (sepal length): "))
        sw = float(input("Verholehden leveys (sepal width): "))
        pl = float(input("Terälehden pituus (petal length): "))
        pw = float(input("Terälehden leveys (petal width): "))

        laji = ennustaja.ennusta(sl, sw, pl, pw)
        print(f"\nEnnustettu laji: {laji}")
    except ValueError as virhe:
        print(f"Virheellinen syöte: {virhe}")


if __name__ == "__main__":
    main()