"""Testy bazy wiedzy: System wspomagający wybór książki. Uruchom: python se/test_moja_dziedzina.py"""
import sys
from pathlib import Path

from silnik import wczytaj_baze, wnioskuj_w_przod, wnioskuj_wstecz

baza = wczytaj_baze(Path(__file__).parent.parent / "wiedza" / "moja_dziedzina.json")

# (opis, dane, oczekiwana książka, oczekiwany ślad reguł albo None)
PRZYPADKI = [
    ("kryminał, 120 stron",
     {"fabularna": "tak", "swiat_realny": "tak", "zagadki": "tak", "liczba_stron": 120},
     "Morderstwo w Orient Expressie", ["P1", "W1", "R1"]),
    ("granica: dokładnie 300 stron to książka długa (>= 300)",
     {"fabularna": "tak", "swiat_realny": "tak", "zagadki": "tak", "liczba_stron": 300},
     "Mężczyźni, którzy nienawidzą kobiet", ["P2", "W1", "R2"]),
    ("granica: 299 stron to książka krótka (< 300)",
     {"fabularna": "tak", "swiat_realny": "tak", "zagadki": "tak", "liczba_stron": 299},
     "Morderstwo w Orient Expressie", ["P1", "W1", "R1"]),
    ("konflikt R6 i R7: technologia i magia, wygrywa R6 (stoi wyżej)",
     {"fabularna": "tak", "swiat_realny": "nie", "technologia": "tak", "magia": "tak"},
     "Diuna", ["W1", "R6"]),
    ("brak konfliktu: sama magia daje R7",
     {"fabularna": "tak", "swiat_realny": "nie", "technologia": "nie", "magia": "tak"},
     "Gra o tron", ["W1", "R7"]),
    ("literatura faktu: nauki ścisłe",
     {"fabularna": "nie", "wiedza_nauk": "tak", "psychologia": "nie", "nauki_scisle": "tak"},
     "Krótka historia czasu", ["W2", "R10"]),
    ("literatura faktu: biografia dawnych czasów",
     {"fabularna": "nie", "wiedza_nauk": "nie", "historie_ludzi": "tak", "wspolczesne": "nie"},
     "Maria Skłodowska-Curie", ["W2", "R13"]),
    ("brak wyniku: za mało danych (znamy tylko fabularną)",
     {"fabularna": "tak"},
     None, None),
]

ok = 0
for opis, dane, oczekiwana, oczekiwany_slad in PRZYPADKI:
    fakty, slad = wnioskuj_w_przod(baza, dane)
    w_przod = fakty.get("ksiazka")
    w_przod_ok = w_przod == oczekiwana and (oczekiwany_slad is None or slad == oczekiwany_slad)

    zadane = []
    def zapytaj(atrybut, powod):
        zadane.append(atrybut)
        return dane.get(atrybut)          # brakująca odpowiedź = None
    slad_wstecz = []
    wstecz = wnioskuj_wstecz(baza, "ksiazka", {}, zapytaj, slad_wstecz)
    wstecz_ok = wstecz == oczekiwana and len(zadane) == len(set(zadane))
    if oczekiwany_slad is not None:
        wstecz_ok = wstecz_ok and sorted(slad_wstecz) == sorted(oczekiwany_slad)

    status = "OK " if w_przod_ok and wstecz_ok else "BŁĄD"
    ok += w_przod_ok and wstecz_ok
    print(f"[{status}] {opis}: w przód: {w_przod}, wstecz: {wstecz}, pytań: {len(zadane)}")

print(f"\nZaliczone przypadki: {ok}/{len(PRZYPADKI)}")
sys.exit(0 if ok == len(PRZYPADKI) else 1)
