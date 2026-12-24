
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Wczytanie danych

df = pd.read_csv(
    "DaneCzasowe.csv",
    skipinitialspace=True,
    quotechar="'",
    na_values=["NULL"]
)

print("\n========== PODSTAWOWE INFORMACJE ==========")

print("Liczba rekordów:", df.shape[0])
print("Liczba kolumn:", df.shape[1])

print("\nPierwsze rekordy:")
print(df.head())

print("\nInformacje o kolumnach:")
df.info()


# 2. Konwersja dat

kolumny_dat = [
    "data_nadania",
    "data_dodatkowa",
    "data_zakonczenia"
]

for kolumna in kolumny_dat:
    df[kolumna] = pd.to_datetime(df[kolumna], errors="coerce")


# 3. Brakujące wartości

print("\n========== BRAKUJĄCE DANE ==========")

braki = pd.DataFrame({
    "Liczba braków": df.isnull().sum(),
    "Procent braków": (df.isnull().mean() * 100).round(2)
})

print(braki)


# 4. Duplikaty

print("\n========== DUPLIKATY ==========")

print("Duplikaty całych rekordów:", df.duplicated().sum())

print("Duplikaty ID przesyłek:", df["id_przesylki"].duplicated().sum())


# 5. Statystyki opisowe

print("\n========== STATYSTYKI ==========")

print(df.describe())

print("\nStatystyki kolumn tekstowych:")
print(df.describe(include="object"))


# 6. Unikalne wartości

print("\n========== UNIKALNE WARTOŚCI ==========")

kolumny = [
    "id_placowki_nadawczej",
    "id_placowki_odbiorczej",
    "id_typu_przesylki",
    "uwagi"
]

for kolumna in kolumny:
    print("\n", kolumna)
    print("Liczba unikalnych wartości:", df[kolumna].nunique())
    print(df[kolumna].value_counts().head(10))


# 7. Kontrola dat

print("\n========== POPRAWNOŚĆ DAT ==========")

print("Brak daty nadania:", df["data_nadania"].isnull().sum())
print("Brak daty zakończenia:", df["data_zakonczenia"].isnull().sum())

bledne_daty = df[
    df["data_zakonczenia"] < df["data_nadania"]
]

print("Zakończenie przed nadaniem:", len(bledne_daty))


# 8. Czas dostawy

df["czas_dostawy_godziny"] = (
    df["data_zakonczenia"] - df["data_nadania"]
).dt.total_seconds() / 3600

print("\n========== CZAS DOSTAWY ==========")

print(df["czas_dostawy_godziny"].describe())

print("\n10 najszybszych dostaw:")
print(df.nsmallest(10, "czas_dostawy_godziny"))

print("\n10 najwolniejszych dostaw:")
print(df.nlargest(10, "czas_dostawy_godziny"))


# 9. Liczba przesyłek według typu

print("\n========== TYPY PRZESYŁEK ==========")

print(df["id_typu_przesylki"].value_counts())


# 10. Wykres czasu dostawy

plt.figure(figsize=(10, 5))

sns.histplot(
    df["czas_dostawy_godziny"].dropna(),
    bins=30,
    kde=True
)

plt.title("Rozkład czasu dostawy")
plt.xlabel("Czas dostawy (godziny)")
plt.ylabel("Liczba przesyłek")

plt.tight_layout()
plt.show()


# 11. Wykres liczby przesyłek według typu

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="id_typu_przesylki",
    order=df["id_typu_przesylki"].value_counts().index
)

plt.title("Liczba przesyłek według typu")
plt.xlabel("Typ przesyłki")
plt.ylabel("Liczba przesyłek")

plt.tight_layout()
plt.show()


# 12. Macierz korelacji

plt.figure(figsize=(9, 6))

sns.heatmap(
    df.select_dtypes(include="number").corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Macierz korelacji")
plt.tight_layout()
plt.show()


# 13. Podsumowanie

print("\n========== PODSUMOWANIE ==========")

print("Liczba przesyłek:", len(df))
print("Liczba duplikatów:", df.duplicated().sum())
print("Liczba brakujących wartości:", df.isnull().sum().sum())

print("Średni czas dostawy:",
      round(df["czas_dostawy_godziny"].mean(), 2), "godzin")

print("Mediana czasu dostawy:",
      round(df["czas_dostawy_godziny"].median(), 2), "godzin")

print("=================================")
