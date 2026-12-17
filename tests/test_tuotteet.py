import pytest

from src.tuotteet import DigitaalinenTuote, Ostoskori, Tuote


def test_alennus_vähentää_hinnan_oikealla_prosentilla():
    tuote = Tuote("Kahvi", 10.0, 5)

    tuote.alennus(20)

    assert tuote.hinta == pytest.approx(8.0)


@pytest.mark.parametrize("prosentti", [-1, 101])
def test_alennus_hylkää_epäkelvon_prosentin(prosentti):
    tuote = Tuote("Kahvi", 10.0, 5)

    with pytest.raises(ValueError):
        tuote.alennus(prosentti)


def test_myy_vähentää_varastosaldoa_ja_palauttaa_kokonaishinnan():
    tuote = Tuote("Kirja", 12.0, 5)

    kokonaishinta = tuote.myy(2)

    assert tuote.varastosaldo == 3
    assert kokonaishinta == pytest.approx(24.0)


def test_myy_nostaa_valueerror_jos_varastosaldo_ei_riitä():
    tuote = Tuote("Muki", 8.0, 2)

    with pytest.raises(ValueError):
        tuote.myy(3)

    assert tuote.varastosaldo == 2


@pytest.mark.parametrize("maara", [0, -1])
def test_myy_hylkää_nollan_tai_negatiivisen_määrän(maara):
    tuote = Tuote("Muki", 8.0, 2)

    with pytest.raises(ValueError):
        tuote.myy(maara)

    assert tuote.varastosaldo == 2


def test_digitaalinen_tuote_ei_vähennä_varastosaldoa():
    tuote = DigitaalinenTuote("Sähköinen kirja", 15.0)
    alkuperainen_saldo = tuote.varastosaldo

    kokonaishinta = tuote.myy(4)

    assert kokonaishinta == pytest.approx(60.0)
    assert tuote.varastosaldo == alkuperainen_saldo


@pytest.mark.parametrize("maara", [0, -1])
def test_digitaalinen_tuote_hylkää_nollan_tai_negatiivisen_määrän(maara):
    tuote = DigitaalinenTuote("Sähköinen kirja", 15.0)

    with pytest.raises(ValueError):
        tuote.myy(maara)


def test_ostoskorin_kokonaissumma():
    kori = Ostoskori()
    kori.lisaa_tuote(Tuote("T-paita", 20.0, 10), 2)
    kori.lisaa_tuote(Tuote("Hattu", 12.5, 5), 1)

    assert kori.kokonaissumma() == pytest.approx(52.5)