# System wspomagający wybór książki (IWiMU, Z2)

Autor: Karolina Bartel, 104543, gr. 3

Baza wiedzy `wiedza/moja_dziedzina.json` zawiera 20 reguł (P1–P2, W1–W2, R1–R16) z drzewa z Z1.
Łańcuch ma trzy poziomy atrybutów: `fabularna` → `rodzaj_literatury` → `ksiazka` oraz `liczba_stron` → `dlugosc_ksiazki` → `ksiazka`.

## Uruchamianie

```
python se/sprawdz_format.py wiedza/moja_dziedzina.json
python se/test_silnik.py
python se/test_moja_dziedzina.py
python se/silnik.py
```

## Konsultacja wstecz (terminal)

```
Czy książka ma być fabularna (powieść, a nie literatura faktu)? (tak/nie) nie
Czy interesuje Cię wiedza naukowa lub poradnikowa? (tak/nie) nie
Czy lubisz czytać o prawdziwych historiach ludzi? (tak/nie) tak
Czy historia ma dotyczyć czasów współczesnych? (tak/nie) nie
Polecam: Maria Skłodowska-Curie
Reguły: W2 -> R13
```

System zapytał najpierw o fabularność, bo żeby sprawdzić pierwszą regułę celu (R1), musi znać `rodzaj_literatury`, a ten ustala reguła W1/W2 na podstawie `fabularna`. Odpowiedź „nie" odrzuciła wszystkie reguły literatury pięknej, więc przy regułach R9–R11 zapytał o wiedzę naukową, a po odpowiedzi „nie" przeszedł do R12–R13 i zapytał o historie ludzi i czasy współczesne. Nie zapytał o 11 atrybutów (m.in. zagadki, romanse, magia, podróże), bo nie były potrzebne do żadnej sprawdzanej reguły.

## Strategia konfliktów

Reguły R6 (technologia) i R7 (magia) mogą pasować jednocześnie, gdy czytelnik lubi i technologię, i magię. R6 stoi w pliku wyżej, więc wygrywa i system poleca „Diunę". W R7 celowo nie ma warunku `technologia == nie`, dzięki czemu kolejność reguł jest tu częścią wiedzy.
