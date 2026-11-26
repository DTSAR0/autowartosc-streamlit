from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title='AutoWartość', page_icon='🚘', layout='wide')

st.markdown('''
<style>
    [data-testid="stAppViewContainer"] {background: #f5f8f5;}
    .block-container {max-width: 1050px; padding-top: 2rem;}
    h1, h2, h3 {color: #173d35;}
    [data-testid="stVerticalBlockBorderWrapper"] {background: white; border-radius: 18px;}
    div.stButton > button[kind="primary"] {background: #205c4b; border: 0; border-radius: 10px;}
    div.stButton > button[kind="primary"]:hover {background: #174738;}
</style>
''', unsafe_allow_html=True)


@st.cache_data
def wczytaj_dane():
    sciezka = Path(__file__).resolve().parent / 'car_ad.csv'
    df = pd.read_csv(sciezka, encoding='cp1251')
    df = df.dropna(subset=['car', 'model', 'price', 'year', 'mileage'])
    return df[df['price'] > 0].drop_duplicates()


nadwozia = {
    'crossover': 'SUV / crossover', 'hatch': 'Hatchback', 'other': 'Inne',
    'sedan': 'Sedan', 'vagon': 'Kombi', 'van': 'Van'
}
paliwa = {'Petrol': 'Benzyna', 'Diesel': 'Diesel', 'Gas': 'Gaz', 'Other': 'Inne'}
napedy = {'front': 'Na przód', 'rear': 'Na tył', 'full': '4×4'}
rejestracje = {'yes': 'Zarejestrowany', 'no': 'Niezarejestrowany'}

st.title('🚘 AutoWartość')
st.write('### Sprawdź orientacyjną wartość swojego samochodu')
st.write('Podaj podstawowe informacje o aucie. Funkcja wyceny będzie dostępna wkrótce.')

try:
    df = wczytaj_dane()
except (OSError, pd.errors.ParserError):
    st.error('Nie udało się wczytać danych samochodów.')
    st.stop()

with st.container(border=True):
    st.subheader('Dane samochodu')
    st.caption('Wybierz markę i model, a przebieg wpisz w kilometrach.')

    marka_col, model_col = st.columns(2)
    with marka_col:
        marki = sorted(df['car'].unique())
        marka = st.selectbox('Marka', marki, index=marki.index('Volkswagen') if 'Volkswagen' in marki else 0)
    with model_col:
        modele = sorted(df.loc[df['car'] == marka, 'model'].unique())
        model = st.selectbox('Model', modele, index=modele.index('Passat B6') if 'Passat B6' in modele else 0)

    with st.form('formularz'):
        lewa, prawa = st.columns(2)
        with lewa:
            rok = st.number_input('Rok produkcji', min_value=1950, max_value=date.today().year, value=2012)
            przebieg = st.number_input('Przebieg (km)', min_value=0, max_value=2_000_000, value=150_000, step=1_000)
            pojemnosc = st.number_input('Pojemność silnika (l)', min_value=0.1, max_value=10.0, value=2.0, step=0.1)
            nadwozie = st.selectbox('Typ nadwozia', list(nadwozia), index=list(nadwozia).index('sedan'), format_func=nadwozia.get)
        with prawa:
            paliwo = st.selectbox('Rodzaj paliwa', list(paliwa), index=list(paliwa).index('Diesel'), format_func=paliwa.get)
            naped = st.selectbox('Napęd', list(napedy), format_func=napedy.get)
            rejestracja = st.selectbox('Status rejestracji', list(rejestracje), format_func=rejestracje.get)
            st.caption('Dane historyczne pochodzą z 2016 roku.')

        st.form_submit_button('Oblicz wartość', type='primary', use_container_width=True)

st.subheader('Jak działa wycena?')
st.write('Wycena będzie opierać się na informacjach o samochodzie i danych historycznych. Dane pochodzą z 2016 roku, dlatego warto też sprawdzić aktualne oferty.')
