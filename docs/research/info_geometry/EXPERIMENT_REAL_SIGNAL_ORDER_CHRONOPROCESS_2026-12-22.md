# Eksperyment: porządek próbek a dynamika sygnału w Chronoprocesie

**Data:** 2026-12-22  
**Status:** obliczenia kontrolne na rzeczywistych danych; rozszerzenie kodu Chronoprocesu zapisane; wykonanie testów Pythona pozostaje do uruchomienia w środowisku repozytoriów siostrzanych.

## 1. Pytanie

Czy kolejność próbek rzeczywistego sygnału zawiera mierzalną strukturę dynamiczną, której nie ma w samym zbiorze amplitud? Badanie jest ogólną kontrolą temporalnej organizacji sygnału. Nie dotyczy pamięci informacji, odtwarzania historii ani rekonstrukcji geometrii wnętrza.

## 2. Dane

Wykorzystano istniejące rekordy sejsmiczne Ridgecrest 2019 HHZ:
- stacja CLC: `CLC_HHZ.csv`;
- stacja RIO: `RIO_HHZ.csv`;
- repozytorium danych: `jbackk-lang/TIMDR-Earthquake-Core`;
- 36 001 próbek na stację, próbkowanie 100 Hz;
- indeks głównego zdarzenia `EVENT_IDX=6004`, zgodny z istniejącą pre-rejestracją mostu sejsmicznego.

Przeanalizowano trzy okna:
- przed zdarzeniem: próbki 0–6003 (6004 próbek);
- wczesna koda: 6004–12003 (6000 próbek);
- późna koda: 24000–29999 (6000 próbek).

To jedno zdarzenie sejsmiczne zarejestrowane przez dwie stacje, a nie dwie niezależne replikacje zdarzenia.

## 3. Metoda i kontrola

Dla każdego okna obliczono:
1. autokorelację sygnału przy opóźnieniu 1 próbki;
2. RMS pierwszej różnicy sygnału;
3. rozkład kontrolny z 200 deterministycznych permutacji kolejności próbek.

Permutacja zachowuje dokładnie multizbiór amplitud w oknie, ale niszczy ich kolejność czasową. To pozwala sprawdzić, czy obserwowany wynik wynika wyłącznie z rozkładu amplitud, czy również z następstwa próbek.

RMS różnicy:
\[
D_1=\sqrt{\frac{1}{N-1}\sum_{i=1}^{N-1}(x_{i+1}-x_i)^2}.
\]

Autokorelacja opóźnienia 1 jest liczona po odjęciu średniej okna. Empiryczne p permutacyjne:
\[
p=\frac{1+\#\{T_b\geq T_{obs}\}}{201}
\]
dla autokorelacji (ogon górny) oraz analogicznie ogon dolny dla RMS różnicy. Przy 200 permutacjach najmniejsza możliwa raportowana wartość to 1/201 ≈ 0,00498; nie jest to p równe zero.

## 4. Wyniki

### Autokorelacja sygnału

| Stacja | Okno | Rzeczywista kolejność | Mediana permutacji | 95% zakres permutacji | Empiryczne p |
|---|---|---:|---:|---:|---:|
| CLC | przed zdarzeniem | 0,9527 | -0,0011 | [-0,0226; 0,0233] | 0,00498 |
| CLC | wczesna koda | 0,9606 | 0,0014 | [-0,0210; 0,0267] | 0,00498 |
| CLC | późna koda | 0,9176 | -0,0012 | [-0,0255; 0,0267] | 0,00498 |
| RIO | przed zdarzeniem | 0,9933 | -0,0011 | [-0,0257; 0,0208] | 0,00498 |
| RIO | wczesna koda | 0,9959 | 0,0012 | [-0,0314; 0,0259] | 0,00498 |
| RIO | późna koda | 0,9998 | -0,0006 | [-0,0227; 0,0236] | 0,00498 |

W każdym z sześciu okien autokorelacja rzeczywistego uporządkowania była znacznie większa niż rozkład permutacyjny.

### RMS pierwszej różnicy

Poniżej stosunek mediany RMS w permutacjach do RMS w oryginalnym uporządkowaniu. Wartość większa od 1 oznacza, że losowe przestawienie próbek zwiększa typową zmianę między sąsiadami.

| Stacja | Przed zdarzeniem | Wczesna koda | Późna koda |
|---|---:|---:|---:|
| CLC | 4,61× | 5,03× | 3,49× |
| RIO | 12,35× | 16,76× | 79,13× |

W każdym oknie rzeczywisty porządek próbek miał mniejszy RMS różnicy niż wszystkie 200 permutacji (empiryczne p=0,00498 przy tej rozdzielczości testu).

## 5. Interpretacja

**Wynik pozytywny, ale wąski:** rzeczywiste przebiegi CLC i RIO zawierają silną lokalną zależność czasową. Sama lista amplitud nie odtwarza tej zależności po losowym przestawieniu próbek. Sąsiedztwo próbek ma znaczenie dla dynamiki sygnału.

Nie wynika z tego, że:
- wykryliśmy krzywiznę czasoprzestrzeni;
- odtworzyliśmy geometrię z danych brzegowych;
- wykryliśmy uniwersalną cechę wszystkich sygnałów;
- wykazaliśmy pamięć informacji w sensie ontologicznym;
- dwie stacje stanowią niezależne replikacje zdarzenia.

Autokorelacja może wynikać m.in. z pasma instrumentu, filtracji, propagacji fal, lokalnego ośrodka i fizycznej ciągłości przebiegu. Permutacyjny test wykazuje zależność od kolejności, ale nie identyfikuje jej jednoznacznego mechanizmu.

Wynik jest zgodny z wcześniejszym wnioskiem z Ridgecrest: regiony i stacje różnią się lokalną charakterystyką, a niejednorodność przebiegu ma znaczenie. Nie należy redukować całego zjawiska do jednej uniwersalnej metryki.

## 6. Zmiana Chronoprocesu

Dotychczasowy `Chronoprocess(T)` używał T jako nośnika znaczników, ale nie przyjmował samego przebiegu x(T). Rozszerzono go w sposób zgodny wstecznie:

- dodano opcjonalny argument `signal`, wyrównany próbka do próbki z T;
- dodano walidację: T musi być skończone i ściśle rosnące; sygnał musi być skończony, jednowymiarowy i mieć długość równą T;
- dodano `x_rate()`: pierwsza różnica sygnału podzielona przez rzeczywisty odstęp T;
- dodano `x_acceleration()`: zmianę tej szybkości na odstępach między środkami kolejnych przedziałów;
- zachowano dotychczasowe delegacje M/S, G i K oraz dotychczasowy sposób tworzenia `Chronoprocess(T)`.

Dla równomiernego próbkowania nowe operatory redukują się do standardowych różnic skończonych z odpowiednią skalą czasu. Dla nierównomiernego próbkowania uwzględniają faktyczne odstępy T.

**Granica implementacji:** to rozszerzenie daje Chronoprocesowi dostęp do dynamiki mierzonego sygnału. Nie wprowadza jeszcze operatora rekonstrukcji geometrii, relacji brzegowych ani sprzężenia trzech gałęzi.

## 7. Testy i stan wykonania

Dodano testy dla:
- szybkości sygnału przy nierównomiernych odstępach T;
- przyspieszenia sygnału;
- błędnej długości sygnału;
- wartości niefinitywnych;
- braku sygnału przy wywołaniu operatora;
- niefinitywnego i niemalejącego nośnika T.

W tej sesji obliczenia permutacyjne wykonano na odczytanych danych CSV. Nie udało się uruchomić środowiska Pythona z repozytoriami siostrzanymi, ponieważ środowisko wykonawcze nie miało dostępu sieciowego do sklonowania repozytoriów. Dlatego nie deklaruje się, że testy pytest nowego kodu przeszły. Skrypt powtarzający eksperyment zapisano w `experiments/chronoprocess/real_signal_order_probe.py`; wymaga lokalnego układu repozytoriów siostrzanych opisanego w projekcie.

## 8. Następne kontrole

1. Uruchomić skrypt i `pytest` w środowisku z czterema repozytoriami formalizmów.
2. Powtórzyć analizę dla wielu okien i innych zdarzeń/stacji, z kontrolą trendu, pasma i odpowiedzi instrumentu.
3. Porównać permutację globalną z kontrolami zachowującymi lokalną strukturę (np. blokowe przestawienia), aby rozdzielić krótkookresową ciągłość od dłuższych zależności.
4. Dopiero po tych kontrolach rozważyć, czy potrzebny jest operator relacji geometrycznych; nie wprowadzać go do Chronoprocesu na podstawie samej autokorelacji.

## Pliki i źródła danych

- Dane: `jbackk-lang/TIMDR-Earthquake-Core/data/ridgecrest_2019/real_waveform_CLC_RIO/CLC_HHZ.csv`
- Dane: `jbackk-lang/TIMDR-Earthquake-Core/data/ridgecrest_2019/real_waveform_CLC_RIO/RIO_HHZ.csv`
- Implementacja: `TIMDR-Time-Formalism/timdr_time/chronoprocess.py`
- Testy: `TIMDR-Time-Formalism/tests/test_chronoprocess.py`
- Skrypt: `experiments/chronoprocess/real_signal_order_probe.py`


## 9. Powiązanie ze sprawdzającymi 15–20 i ograniczeniem brzegowym

Sprawdzające 15–16 pokazały, że relacje propagacyjne mogą ograniczać geometrię, ale nieznane prawo propagacji może mieszać się z geometrią. Sprawdzający 17 dotyczył bogatszego porządku przyczynowego, a 18–20 wykazały, że dane brzegowe mogą nie identyfikować całego wnętrza.

Obecny eksperyment nie rozwiązuje problemu niejednoznaczności brzegowej. Pokazuje natomiast, że poza statycznym zestawem amplitud można mierzyć dodatkową własność: uporządkowaną dynamikę sygnału. W przyszłym badaniu taka informacja mogłaby być niezależnym kanałem ograniczającym zbiór dopuszczalnych modeli wnętrza, ale dopiero po wykazaniu związku między konkretną cechą przebiegu a modelem propagacji/geometrii.

Nie badano tutaj zachowania ani odtwarzania śladów informacji. Szczegółowy problem pamięci informacji pozostaje poza zakresem tej próby, zgodnie z decyzją o odłożeniu go na osobną analizę.
