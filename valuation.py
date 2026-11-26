import pandas as pd


def przygotuj_auto(marka, model, rok, przebieg_km, pojemnosc, paliwo, nadwozie, naped, rejestracja):
    return pd.DataFrame([{
        'car': marka,
        'brand_model': f'{marka} | {model}',
        'year': rok,
        'mileage': przebieg_km / 1000,
        'engV': pojemnosc,
        'engType': paliwo,
        'body': nadwozie,
        'drive': naped,
        'registration': rejestracja,
        'engV_missing': 0,
        'drive_missing': 0,
    }])


def wycena_demo(auto, df):
    dane = auto.iloc[0]
    model = dane['brand_model'].split(' | ', 1)[1]
    podobne = df[(df['car'] == dane['car']) & (df['model'] == model)]

    if podobne.empty:
        podobne = df[df['car'] == dane['car']]

    roznica = (
        (podobne['year'] - dane['year']).abs() / 4
        + (podobne['mileage'] - dane['mileage']).abs() / 80
        + (podobne['engV'] - dane['engV']).abs().fillna(1) / 1.5
        + (podobne['body'] != dane['body']).astype(float)
        + (podobne['engType'] != dane['engType']).astype(float)
        + (podobne['drive'] != dane['drive']).astype(float)
        + (podobne['registration'] != dane['registration']).astype(float)
    )
    najblizsze = podobne.loc[roznica.nsmallest(7).index]
    return float(najblizsze['price'].median())
