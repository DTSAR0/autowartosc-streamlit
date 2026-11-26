# AutoWartość

Prosty polski interfejs do wyceny używanego samochodu. Formularz jest gotowy, ale obecnie nie pokazuje wyniku po kliknięciu przycisku. W repozytorium nie ma zapisanego wytrenowanego modelu do prognozowania.

## Uruchomienie

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Na Windows aktywuj środowisko poleceniem `.venv\Scripts\activate`.

## Publikacja

Umieść `app.py`, `car_ad.csv` i `requirements.txt` w repozytorium GitHub. W Streamlit Community Cloud wybierz to repozytorium i plik startowy `app.py`. Po wdrożeniu udostępnij adres `*.streamlit.app` zespołowi.

Plik `valuation.py` zawiera funkcję `przygotuj_auto`, która przelicza przebieg z km na tysiące km i układa pola zgodnie z treningiem. Zapisany pipeline z nauczonym modelem można później podłączyć do formularza. Sam `wyniki/preprocessor.joblib` nie wystarcza do prognozowania.
