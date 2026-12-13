# PelaajaAPI

# Toteutus / Vaatimus

- Python 3.13

# Asennus ja käynnistys

**Kloonaa repositorio tai pura projektikansio sekä siirry juureen:**

    cd pelaaja_api

- Luo ja käynnistä virtuaaliympäristö

py -3.13 -m venv .venv<br>
&<br>
.venv\Scripts\Activate.ps1

- Asenna riippuvuudet

pip install -r requirements.txt

- Käynnistä palvelin

uvicorn app.main:app --reload

- Palvelin käynnistyy osoitteeseen:

http://127.0.0.1.8000
&
http://127.0.0.1.8000/docs

Sovellus käyttää paikallista SQLite -tietokantaa. Sovellukseen voi lisätä pelaajia, tapahtumia, sekä hakea dataa näiden osalta.
