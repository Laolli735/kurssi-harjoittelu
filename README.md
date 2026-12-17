# kurssi-harjoittelu
 Data- ja ohjelmistoprojektien perusteet • Olio-ohjelmointi ja tekoälyavusteinen ohjelmointi • Koneoppimisen periaatteet ja kirjastot.

 HARJOITUS 1
 
Ensimmäisessä harjoituksessa harjoittelin siivoamaan myyntidataa korruptoituneessa tietokannassa yhtenäistämällä sarakkeet ja summat sekä laskemalla keskiarvon tuotteiden hinnoille.
 Ensin loin tietokannan .csv tiedoston nimeltä myynnit.csv, johon tein muuttujat paivamaara, tuote, hinta sekä maara ja lisäsin sattumanvaraisesti tuotteita tarkoituksella useita kopioita ja eri muodoissa kirjoitettuna. Sitten tein kansioon src data_cleaner.py python ohjelman, joka käy läpi jokaisen rivin ja yhtenäistää ne samaan muotoon ja lisää ison alkukirjaimen jokaiselle tuotteelle. Tässä käytettiin pandas kirjastoa, jonka ominaisuudella df (dataframe) käydään läpi tuotteiden eri ominaisuuksia, kuten  df = df.drop_duplicates(), joka poistaa tietokannassa vahingossa useaan kertaan olevat samat rivit.
 Lopulta kun ohjelma oli valmis, ajoin sen komennolla python data_cleaner.py ja se loi uuden, siivotun csv-tietokannan, jossa kaikki tuotteet olivat yhtenäistetyssä muodossa omilla riveillään.

HARJOITUS 2

Tekoälyavusteinen ohjelmointi ja testaus:

Kun koodi toimii ensimmäisessä harjoituksesa, ota tekoäly (VS Coden Copilot Chat, Ctrl + Alt + I) avuksi kahdessa ammattimaisessa työvaiheessa:

Koodikatselmointi ja dokumentointi:

Pyydä tekoälyä: "Lisää docstring-dokumentaatio luokkiin ja tarkista, onko reunatapauksia (esim. negatiivinen alennusprosentti tai nolla kappaletta myynnissä), jotka pitäisi estää."

Lue muutokset läpi ennen hyväksymistä.

Yksikkötestien luominen (tests/test_tuotteet.py):

Pyydä tekoälyä kirjoittamaan pytest-testit tiedostoon tests/test_tuotteet.py, jotka testaavat:

alennuksen laskennan,

varastosaldon vähenemisen ja virheen (ValueError), jos saldo ei riitä,

digitaalisen tuotteen myynnin ilman saldon vähenemistä,

ostoskorin kokonaissumman.

Aja testit terminaalissa komennolla:  python -m pytest
