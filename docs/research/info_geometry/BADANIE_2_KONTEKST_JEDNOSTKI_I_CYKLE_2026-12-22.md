# Badanie 2 — kontekst relacyjny jednostki informacji i rozdział łączenia od cyklu (2026-12-22)

## Status

Eksperyment kombinatoryczny na skończonych, prostych, nieskierowanych grafach. To badanie modelu relacyjnego, nie bezpośredni eksperyment fizyczny. Nie ustanawia aksjomatu ontologicznego TIMDR.

## Pytanie badawcze

Czy pojedyncza zmiana relacji ma własną, niezależną charakterystykę, czy jej skutek zależy od całej struktury, w której zachodzi? Czy istnieje elementarna klasyfikacja skutków, która nie wymaga współrzędnych ani metryki przestrzeni fizycznej?

## Metoda

Dla n=4 i n=5 rozpatrzono wszystkie nieizomorficzne proste grafy nieskierowane, a następnie wszystkie możliwe dodania jednej brakującej krawędzi. Izomorfizm grafów usuwa zależność od nazw wierzchołków.

Dla grafu G z n wierzchołkami i m krawędziami zdefiniowano:
- c(G): liczbę składowych spójności;
- β(G)=m−n+c(G): liczbę niezależnych cykli (rząd cyklomatyczny);
- d(u), d(v): stopnie końców dodawanej relacji;
- dist(u,v): długość najkrótszej istniejącej ścieżki między końcami, jeśli istnieje;
- CN(u,v): liczbę wspólnych sąsiadów końców.

Każde dodanie krawędzi e=(u,v) zwiększa m o 1, nie zmienia n. Są dokładnie dwa przypadki:
1. u i v były w różnych składowych: c maleje o 1, a β pozostaje bez zmian;
2. u i v były w tej samej składowej: c pozostaje bez zmian, a β rośnie o 1.

Wynika to bezpośrednio z definicji β. Nie jest to przybliżenie numeryczne.

## Wyniki enumeracji

| n | Nieizomorficzne grafy wejściowe | Dopuszczalne dodania relacji | Klasy przejść (G przed, G po) |
|---:|---:|---:|---:|
| 4 | 11 | 33 | 14 |
| 5 | 34 | 170 | 74 |

Dla n=5:
- 77 z 170 dodań połączyło wcześniej rozłączne składowe;
- 93 z 170 dodań zamknęło co najmniej jeden nowy niezależny cykl;
- w pierwszym przypadku Δc=−1 i Δβ=0;
- w drugim przypadku Δc=0 i Δβ=+1.

Odległość między końcami dodawanej relacji, jeśli już istniała ścieżka, wynosiła: 2 dla 82 operacji, 3 dla 10, 4 dla 1. W 77 operacjach końce należały do różnych składowych, więc taka odległość nie istniała.

## Test wpływu dalszego kontekstu

Sprawdzono, czy lokalny opis końców dodawanej relacji wystarcza do przewidzenia skutku. Użyto sygnatury lokalnej:
- uporządkowana para stopni końców przed zmianą;
- liczba wspólnych sąsiadów.

W 13 różnych sygnaturach lokalnych znaleziono dwie, dla których występowały różne skutki globalne.

Przykładowo sygnatura końców o stopniach (1,1) i zerowej liczbie wspólnych sąsiadów wystąpiła zarówno wtedy, gdy dodanie relacji łączyło rozłączne składowe, jak i wtedy, gdy zamykało cykl długości 3 albo 4. Lokalna charakterystyka końców nie rozstrzyga więc, jaki skutek nastąpi: potrzebny jest dalszy kontekst struktury.

To jest ważniejszy wynik niż sama liczba klas przejść: **identyczny lokalny opis zmiany może odpowiadać różnym zmianom globalnej organizacji relacji.**

## Wniosek matematyczny

Dla pojedynczego dodania relacji do grafu istnieje dychotomia:
- relacja łącząca składowe zwiększa spójność i nie zwiększa rzędu cyklomatycznego;
- relacja wewnątrz składowej zwiększa rząd cyklomatyczny i nie zmienia liczby składowych.

Można to zapisać:
Δc ∈ {−1,0}, Δβ ∈ {0,+1}, a dokładniej Δc=−1 wtedy i tylko wtedy, gdy Δβ=0; Δc=0 wtedy i tylko wtedy, gdy Δβ=+1.

Jest to cecha konkretnej klasy modeli: prostych grafów i dodawania jednej krawędzi. Nie wolno automatycznie przenosić jej na relacje kierunkowe, ważone, wieloargumentowe, dynamiczne ani na fizyczną czasoprzestrzeń.

## Znaczenie dla kandydata na jednostkę informacji

Poprzednia notatka proponowała jednostkę jako rozróżnialną klasę przejścia:
U=(S_przed, ΔR, S_po).

Ten eksperyment wzmacnia tę ostrożną definicję. Samo ΔR i lokalne parametry końców nie wystarczają do określenia skutku; potrzebny jest kontekst globalny relacji. Jednostka nie jest zatem identyfikowana tylko przez wielkość lokalnej zmiany.

Jednocześnie trzeba rozdzielić trzy pojęcia:
1. **zmiana strukturalna** — rzeczywiste przejście między konfiguracjami relacji;
2. **rozróżnialność** — możliwość odróżnienia tego przejścia od innych przejść w określonym modelu lub procedurze;
3. **rejestracja** — zachowanie śladu umożliwiającego późniejsze rozpoznanie.

Dopiero trzecia warstwa wiąże się z wcześniejszym roboczym ujęciem informacji jako zmiany zarejestrowanej w następstwie czasowym. Sam model grafowy nie zawiera jeszcze fizycznego czasu ani odbiornika.

## Filozoficzna konsekwencja

Wynik podważa obraz jednostki informacji jako małego, samodzielnego atomu o stałej charakterystyce niezależnej od otoczenia. W tym modelu znaczenie zmiany wynika z miejsca, jakie zajmuje ona w całej sieci relacji.

Nie dowodzi to, że informacja jest geometrią. Pokazuje jednak, że jeśli informacja ma być pochodną struktury, to jej jednostki należy charakteryzować kontekstowo, przez zmianę relacji i jej skutki, a nie tylko przez lokalny sygnał lub wartość liczbową.

Ważna korekta terminologiczna: graf ma strukturę relacyjną, ale nie jest automatycznie geometrią fizyczną. Można z niego wyprowadzać pewne własności topologiczne i grafowe; metryka grafowa jest wtórnym opisem długości ścieżek, a nie odległością fizyczną bez dodatkowego uzasadnienia.

## Porównanie z matematyką i fizyką

### Grafowe matroidy i ranga

W teorii matroidów grafowych ranga zbioru krawędzi jest związana z liczbą wierzchołków i składowych, a cykle odpowiadają zależnościom. Dodanie krawędzi łączącej składowe zwiększa rangę lasu rozpinającego; dodanie krawędzi wewnątrz składowej tworzy cykl i nie zwiększa tej rangi. To formalne zaplecze opisanej dychotomii.

### Zbiory przyczynowe

W podejściach causal-set porządek zdarzeń jest strukturą pierwotną, a odzyskanie geometrii wymaga dodatkowych warunków, takich jak lokalna informacja o objętości i odpowiednia zgodność z kontinuum. Sam porządek nie wyznacza całej geometrii. Jest to analogia metodologiczna, nie tożsamość z modelem grafowym.

### Korelacje czasowe w mechanice kwantowej

Prace o geometrii wyprowadzanej z korelacji czasowych pokazują, że relacje pomiarowe mogą kodować strukturę geometryczną w określonych modelach kwantowych. Nie dowodzą, że dowolny układ relacji wytwarza fizyczną geometrię. Dla TIMDR pozostaje otwarte pytanie, jakie własności jednostek i procesu są konieczne do takiego przejścia.

## Następny test

Kolejny krok powinien być próbą falsyfikacji kandydata na jednostkę:
- porównać przejścia zachowujące te same Δc i Δβ, ale różniące się strukturą cykli i rozkładem stopni;
- sprawdzić, czy da się zdefiniować niezmienniki przejścia, które zachowują tożsamość przy izomorfizmach;
- następnie zmienić klasę relacji: kierunkowe lub ważone, aby sprawdzić, czy dychotomia jest własnością ogólną, czy wyłącznie grafów nieskierowanych.

Nie wprowadzać jeszcze nowego aksjomatu. Wynik jest kandydatem na zasadę strukturalną w ograniczonej klasie modeli.

## Źródła matematyczne

- Graphic matroid rank: r(A)=|V|−c(A); cycle rank/corank: https://people.ece.uw.edu/bilmes/classes/ee563/ee563_fall_2020/lecture6p.pdf
- Graph rank and cyclomatic number: https://link.springer.com/chapter/10.1007/978-1-4614-8957-3_2

## Zastrzeżenie

Liczby w tabelach pochodzą z pełnej enumeracji nieizomorficznych prostych grafów na 4 i 5 wierzchołkach oraz wszystkich możliwych dodawań pojedynczej krawędzi. Nie są danymi eksperymentalnymi z natury.