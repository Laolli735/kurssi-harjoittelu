class Tuote:
    """Tuotteen nimi, hinta ja saatavilla oleva varastosaldo."""

    def __init__(self, nimi: str, hinta: float, varastosaldo: int):
        """Luo tuotteen ja validoi hinta- ja saldoarvot."""
        if hinta < 0:
            raise ValueError("Hinta ei voi olla negatiivinen.")
        if varastosaldo < 0:
            raise ValueError("Varastosaldo ei voi olla negatiivinen.")
        self.nimi = nimi
        self.hinta = hinta
        self.varastosaldo = varastosaldo

    def alennus(self, prosentti: float) -> None:
        """Pienentää tuotteen hintaa annetulla alennusprosentilla."""
        if prosentti < 0 or prosentti > 100:
            raise ValueError("Alennusprosentti ei voi olla negatiivinen tai yli 100.")
        self.hinta *= 1 - prosentti / 100

    def myy(self, maara: int) -> float:
        """Vähentää myydyn määrän varastosaldosta ja palauttaa kokonaishinnan."""
        if maara <= 0:
            raise ValueError("Myyntimäärän on oltava suurempi kuin nolla.")
        if maara > self.varastosaldo:
            raise ValueError("Varastosaldo ei riitä myyntiin.")
        self.varastosaldo -= maara
        return self.hinta * maara


class DigitaalinenTuote(Tuote):
    """Digitaalinen tuote, jota ei ole taloudellisesti sidottu varastosaldoon."""

    def __init__(self, nimi: str, hinta: float):
        """Luo digitaalisen tuotteen."""
        super().__init__(nimi, hinta, varastosaldo=999999)

    def myy(self, maara: int) -> float:
        """Palauttaa myynnin kokonaishinnan muuttamatta varastosaldoa."""
        if maara <= 0:
            raise ValueError("Myyntimäärän on oltava suurempi kuin nolla.")
        return self.hinta * maara


class FyysinenTuote(Tuote):
    """Fyysinen tuote, jolla on painoon perustuva toimitus."""

    def __init__(self, nimi: str, hinta: float, varastosaldo: int, paino_kg: float):
        """Luo fyysisen tuotteen ja validoi painon."""
        super().__init__(nimi, hinta, varastosaldo)
        if paino_kg < 0:
            raise ValueError("Paino ei voi olla negatiivinen.")
        self.paino_kg = paino_kg

    def toimituskulu(self) -> float:
        """Palauttaa toimituskulun tuotteen painon perusteella."""
        if self.paino_kg <= 2:
            return 4.90
        return 9.90


class Ostoskori:
    """Sisältää ostoskoriin lisätyt tuotteet ja niiden määrät."""

    def __init__(self):
        """Luo tyhjän ostoskorin."""
        self.tuotteet = []

    def lisaa_tuote(self, tuote: Tuote, maara: int = 1) -> None:
        """Lisää tuotteen ja positiivisen kappalemäärän ostoskoriin."""
        if maara <= 0:
            raise ValueError("Tuotemäärän on oltava suurempi kuin nolla.")
        self.tuotteet.append((tuote, maara))

    def kokonaissumma(self) -> float:
        """Laskee ostoskorin tuotteiden yhteenlasketun hinnan."""
        kokonaissumma = 0.0
        for tuote, maara in self.tuotteet:
            kokonaissumma += tuote.hinta * maara
        return kokonaissumma



if __name__ == "__main__":
    # Kokeile luokkia täällä!
    muki = FyysinenTuote("Kahvimuki", 10.0, 5, paino_kg=0.3)
    ekirja = DigitaalinenTuote("Python-opas", 19.90)

    muki.alennus(10)
    print(f"{muki.nimi}: {muki.hinta} €, toimitus {muki.toimituskulu()} €")
    ekirja.alennus(30)
    print(f"{ekirja.nimi}: {ekirja.hinta} €")