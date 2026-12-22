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


## 10. Kontrola rozszerzona: tempo, przyspieszenie i permutacje blokowe

**Dodatkowa analiza:** ponownie pobrano oba pliki CSV i wykorzystano ich rzeczywistą kolumnę czasu. Odstępy są praktycznie równe 0,01 s (różnice rzędu błędu reprezentacji zmiennoprzecinkowej). Obliczenia wykonano niezależnie w środowisku analitycznym na danych źródłowych; nie jest to potwierdzenie uruchomienia nowego skryptu Python.

### 10.1 Autokorelacja trzech poziomów

| Stacja / okno | Sygnał x | Tempo x_rate | Zmiana tempa x_acceleration |
|---|---:|---:|---:|
| CLC przed zdarzeniem | 0,953 | −0,235 | −0,430 |
| CLC wczesna koda | 0,961 | 0,422 | −0,063 |
| CLC późna koda | 0,918 | 0,075 | −0,285 |
| RIO przed zdarzeniem | 0,993 | 0,458 | 0,157 |
| RIO wczesna koda | 0,996 | 0,962 | 0,874 |
| RIO późna koda | 1,000 | 0,987 | 0,748 |

Autokorelacja jest liczona dla opóźnienia jednej próbki, po odjęciu średniej danej serii. To opis lokalnej zależności, nie miara geometrii ani samodzielny identyfikator mechanizmu fizycznego.

### 10.2 Wrażliwość na liniowy trend

Autokorelacja sygnału przed i po odjęciu dopasowanego trendu liniowego:

| Stacja / okno | Surowy sygnał | Po detrendowaniu liniowym |
|---|---:|---:|
| CLC przed zdarzeniem | 0,953 | 0,820 |
| CLC wczesna koda | 0,961 | 0,960 |
| CLC późna koda | 0,918 | 0,885 |
| RIO przed zdarzeniem | 0,993 | 0,993 |
| RIO wczesna koda | 0,996 | 0,996 |
| RIO późna koda | 1,000 | 1,000 |

Wniosek kontrolny: część autokorelacji CLC, zwłaszcza przed zdarzeniem, współwystępuje z wolnym trendem. Nie znika jednak cała zależność po detrendowaniu. RIO jest w tych oknach znacznie mniej wrażliwe na usunięcie trendu liniowego. Detrendowanie liniowe nie zastępuje kontroli pasma, instrumentu ani nieliniowego trendu.

### 10.3 Permutacje blokowe

Wykonano po 199 deterministycznych przestawień bloków dla każdej długości od 5 do 200 próbek. W każdym przypadku obserwowana autokorelacja surowego sygnału przekraczała 97,5. percentyl rozkładu kontrolnego, również przy blokach długości 200 próbek.

Przykład dla bloków 25 próbek — przedział 2,5–97,5 percentyla kontroli:

| Stacja / okno | Obserwowane lag-1 | Kontrola blokowa |
|---|---:|---:|
| CLC przed zdarzeniem | 0,953 | [0,909; 0,919] |
| CLC wczesna koda | 0,961 | [0,916; 0,927] |
| CLC późna koda | 0,918 | [0,882; 0,890] |
| RIO przed zdarzeniem | 0,993 | [0,948; 0,957] |
| RIO wczesna koda | 0,996 | [0,948; 0,959] |
| RIO późna koda | 1,000 | [0,954; 0,966] |

Interpretacja pozostaje ograniczona: przestawianie bloków zachowuje następstwo wewnątrz bloków, ale tworzy nowe granice między blokami. Jest to test wrażliwości na zachowanie krótkich fragmentów, a nie idealny model zerowy. Nie przypisujemy mu klasycznego p-value ani nie traktujemy sześciu okien jako niezależnych replikacji.

### 10.4 Nowe ustalenia robocze

1. **Rozdzielenie poziomów jest konieczne:** autokorelacja sygnału, tempa i zmiany tempa może mieć różny znak i skalę. Jedna liczba opisująca „uporządkowanie sygnału” gubi tę różnicę.
2. **Zależność jest lokalizacyjnie zróżnicowana:** w badanych oknach RIO zachowuje silną ciągłość tempa i zmiany tempa, której CLC nie wykazuje. To różnica między zapisami, nie dowód, że jej przyczyną jest sama geometria ośrodka.
3. **Trend może być składnikiem wyniku:** w CLC przed zdarzeniem liniowe detrendowanie obniża lag-1 z 0,953 do 0,820. W przyszłych porównaniach należy raportować surowe i detrendowane serie równolegle.
4. **Przestawianie blokowe wzmacnia ostrożny wniosek o kolejności:** zależność nie znika po zachowaniu krótkich bloków, ale wynik zależy od długości bloków i artefaktów na ich granicach.
5. **Pochodne wzmacniają wpływ szumu:** autokorelacja i RMS drugiej różnicy nie są automatycznie „głębszą informacją”. Przed ich interpretacją trzeba sprawdzić pasmo, odpowiedź instrumentu, szum i stabilność względem filtracji.

### 10.5 Korekta wniosku statystycznego

Poprzednie p=1/201 dla globalnego tasowania nie jest traktowane jako wiarygodny poziom istotności dla procesu autokorelacyjnego: globalna permutacja narusza wymienność próbek i usuwa całą lokalną zależność. Wcześniejsze wartości pozostają opisem kontrastu z losowym tasowaniem, lecz nie należy przedstawiać ich jako potwierdzenia formalnej istotności. Kontrole blokowe są analizą wrażliwości, nie zastępują modelu zerowego opartego na jawnej hipotezie.

### 10.6 Konsekwencja dla Chronoprocesu

Nie dodajemy teraz wygładzania ani kolejnych pochodnych do rdzenia. Obecne `x_rate()` i `x_acceleration()` wystarczają do ujawnienia, że poziomy dynamiki zachowują się odmiennie. Następnym krokiem jest operator analityczny/raportujący, który porównuje poziomy na wspólnych przedziałach i jawnie raportuje wrażliwość na trend, próbkowanie oraz filtrację. Nie powinien on ukrywać tych zależności w jednym scalonym wskaźniku.

### 10.7 Status reprodukcji

Zaktualizowano skrypt tak, aby wczytywał rzeczywiste znaczniki czasu, liczył sygnał, tempo i zmianę tempa oraz wykonywał globalne i blokowe kontrole. Skrypt nie został jeszcze uruchomiony w środowisku z repozytoriami siostrzanymi. Testy Pythona rozszerzonego Chronoprocesu również wymagają osobnego przebiegu. Powyższe liczby pochodzą z niezależnego obliczenia na zawartości obu plików CSV, a nie z deklarowanego uruchomienia nowej wersji skryptu.


### 10.8 Kontrola między stacjami CLC i RIO

Dodatkowo porównano równocześnie zarejestrowane przebiegi CLC i RIO w tych samych trzech oknach. Przed obliczeniem korelacji odjęto osobny trend liniowy w każdym oknie i stacji. Przeszukano przesunięcia od −15 do +15 sekund. Konwencja: korelacja (corr(CLC[i], RIO[i+lag])); dodatnie opóźnienie oznacza parowanie próbki CLC z późniejszą próbką RIO.

| Okno | Korelacja przy zerowym przesunięciu | Największa dodatnia korelacja w ±15 s | Przesunięcie |
|---|---:|---:|---:|
| przed zdarzeniem | 0,009 | 0,317 | −6,01 s |
| wczesna koda | 0,012 | 0,200 | +4,50 s |
| późna koda | −0,084 | 0,233 | −8,35 s |

Korelacja przy zerowym przesunięciu jest bliska zeru w każdym oknie. Maksima w przeszukiwanym zakresie pozostają umiarkowane i wypadają przy różnych opóźnieniach. Nie wykazano więc prostego, silnego podobieństwa przebiegów CLC i RIO po jednym stałym przesunięciu czasowym.

**Ostrożna interpretacja:** silna ciągłość wewnątrz pojedynczej stacji nie oznacza silnej zgodności próbek między stacjami. Lokalna dynamika zapisu i wspólna składowa rejestrowanego zdarzenia to odrębne pytania. Nie wolno jednak wyciągać z tej tabeli wniosku, że stacje nie rejestrują tego samego zdarzenia: niska korelacja może wynikać z odległości, różnic propagacji, lokalnego ośrodka, orientacji/odpowiedzi instrumentu, wielodrogowości i niejednorodności sygnału.

To porównanie nie jest testem lokalizacji źródła ani rekonstrukcji geometrii. Dwa kanały jednego zdarzenia nie stanowią też niezależnych replikacji. Dodatkowo maksimum korelacji jest wybierane spośród wielu opóźnień, dlatego nie podajemy dla niego p-value bez osobnego modelu zerowego i korekty za przeszukiwanie opóźnień.

Skrypt powtarzający zawiera teraz tę kontrolę między stacjami; jego wykonanie w środowisku repozytoriów siostrzanych nadal pozostaje do potwierdzenia.


### 10.9 Audyt integracji: kopia formalizmu w GIA-TIMDR

Kontrola workflow ujawniła, że GIA-TIMDR zawiera własną kopię katalogu `TIMDR-Time-Formalism/`, której testy uruchamia CI tego repozytorium. Kopia ta była starsza od samodzielnego repozytorium Chronoprocesu: nie zawierała jeszcze `signal`, `x_rate()` ani `x_acceleration()`. W konsekwencji wcześniejszy zielony przebieg 38 testów formalizmów nie obejmował nowego rozszerzenia, mimo że testował starszy Chronoproces.

Skorygowano rozjazd: zsynchronizowano w GIA-TIMDR:
- `TIMDR-Time-Formalism/timdr_time/chronoprocess.py`;
- `TIMDR-Time-Formalism/tests/test_chronoprocess.py`.

Kopia vendored i samodzielne repozytorium mają teraz tę samą implementację i testy Chronoprocesu. Nowy workflow CI został uruchomiony po synchronizacji; jego wynik trzeba odczytać osobno. Samo zsynchronizowanie plików nie jest dowodem przejścia testów.
