import pytest

from src.ennustaja import KukkaEnnustaja


def test_kouluta_palauttaa_tarkkuuden_yli_90_prosenttia_ja_merkitsee_koulutetuksi():
    ennustaja = KukkaEnnustaja()

    tarkkuus = ennustaja.kouluta()

    assert tarkkuus > 0.9
    assert ennustaja.on_koulutettu is True


def test_ennusta_nostaa_runtimeerror_jos_malli_ei_ole_koulutettu():
    ennustaja = KukkaEnnustaja()

    with pytest.raises(RuntimeError, match="Malli täytyy kouluttaa ensin"):
        ennustaja.ennusta(5.1, 3.5, 1.4, 0.2)


@pytest.mark.parametrize(
    ("sepal_length", "sepal_width", "petal_length", "petal_width"),
    [
        (0, 3.5, 1.4, 0.2),
        (5.1, 0, 1.4, 0.2),
        (5.1, 3.5, -1.4, 0.2),
        (5.1, 3.5, 1.4, 0),
    ],
)
def test_ennusta_nostaa_valueerror_jos_mitta_on_nolla_tai_negatiivinen(
    sepal_length,
    sepal_width,
    petal_length,
    petal_width,
):
    ennustaja = KukkaEnnustaja()
    ennustaja.kouluta()

    with pytest.raises(ValueError, match="Mittojen täytyy olla positiivisia"):
        ennustaja.ennusta(sepal_length, sepal_width, petal_length, petal_width)


def test_ennusta_setosa_annetuilla_mitoilla():
    ennustaja = KukkaEnnustaja()
    ennustaja.kouluta()

    tulos = ennustaja.ennusta(5.1, 3.5, 1.4, 0.2)

    assert tulos == "setosa"