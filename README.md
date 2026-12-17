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

HARJOITUS 3

Koneoppimisen periaatteet ja kirjastot

Tavoite: Ymmärrä koneoppimisen perusputki: datan tutkiminen, opetus- ja testidataan jako, mallin koulutus ja arviointi.

Tehtävä: Asuntojen hintojen tai kukkalajien ennustaminen.

Käytä Jupyter Notebookia (.ipynb) suoraan VS Codessa (asenna Jupyter-laajennus) ja 
scikit-learn-, pandas- sekä matplotlib-kirjastoja.

Lataa valmis harjoitusdata suoraan scikit-learn-kirjastosta (esim. fetch_california_housing regressioon tai load_iris luokitteluun).

Datan tutkiminen: Tulosta perustilastot (df.describe()) ja piirrä muutama kuvaaja (matplotlib/seaborn) muuttujien suhteista.

Jako: Jaa data opetus- ja testidataan (train_test_split, esim. 80 % / 20 %).

Koulutus ja vertailu: Kouluta vähintään kaksi eri mallia (esim. LinearRegression vs. RandomForestRegressor) ja vertaile niiden tarkkuutta (esim. MAE, RMSE tai $R^2$-arvo).

Kirjoita notebookin loppuun Markdown-soluun lyhyt pohdinta: kumpi malli suoriutui paremmin ja miksi?

---
Copilot nappaa ratin niin sulavasti, että huomaa olevansa jo perillä ennen kuin ehti edes katsoa karttaa. Onneksi koneoppimisen perusidea harjoituksessa 3 on oikeasti yllättävän yksinkertainen, ja sen oppii minuutissa ilman että tarvitsee koodata kaikkea uusiksi.
---
Koko homma pyörii oikeastaan vain neljän peruspalikan ympärillä:

1. Ominaisuudet (X) ja vastaus (y): X on se data, jonka perusteella arvataan (kukan mitat), ja y on oikea vastaus (kukan laji).

2. Jako (train_test_split): Data jaetaan kahtia, jotta mallille ei anneta "kokeen vastauksia" etukäteen. 80 % (train) on oppikirja, josta malli         opiskelee, ja 20 % (test) on varsinainen koe.

3. Koulutus (.fit): Kun koodissa lukee knn.fit(X_train, y_train), malli yksinkertaisesti opettelee kaavat opetusdatasta.

4. Ennustus ja arviointi (.predict ja accuracy_score): Mallille annetaan koekysymykset (X_test), se arvaa vastaukset, ja lopuksi tarkistetaan kuinka    monta prosenttia meni oikein vertaamalla oikeisiin vastauksiin (y_test).

Melkein kaikki peruskoneoppiminen scikit-learn-kirjastolla noudattaa täsmälleen tätä samaa lataa -> jaa -> fit -> predict -> arvioi -kaavaa, oli aiheena sitten kukat, asuntojen hinnat tai asiakkaiden ostokäyttäytyminen.
