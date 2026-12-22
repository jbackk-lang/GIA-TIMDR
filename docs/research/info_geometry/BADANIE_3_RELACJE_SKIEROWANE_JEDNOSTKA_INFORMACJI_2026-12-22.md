# BADANIE 3 — kierunek relacji a jednostka informacji (2026-12-22)

## Pytanie

Czy wnioski z modelu prostych grafów nieskierowanych utrzymują się, gdy relacje mają kierunek? To test falsyfikacyjny: sprawdzamy, czy wcześniejsza dychotomia „połączenie składowych albo zamknięcie cyklu” była cechą ogólną, czy artefaktem symetrii relacji nieskierowanych.

## Model i metoda

- Wierzchołki: cztery abstrakcyjne elementy.
- Relacje: skierowane łuki między różnymi wierzchołkami; bez pętli.
- Rozpatrzono wszystkie 2^12 = 4096 oznakowanych grafów skierowanych.
- Zidentyfikowano grafy równoważne przez dowolną permutację nazw wierzchołków.
- Dla każdego grafu dodano po jednym brakującym łuku i porównano klasy izomorfizmu pary (stan przed, stan po).
- Dodatkowo mierzono liczbę silnie spójnych składowych (SCC). Jest to własność skierowanej osiągalności, a nie metryka geometryczna.

## Wyniki

| Wielkość | Wynik |
|---|---:|
| Grafy oznakowane | 4096 |
| Klasy grafów z dokładnością do izomorfizmu | 218 |
| Wszystkie pojedyncze operacje dodania brakującego łuku | 24 576 |
| Klasy przejść (przed → po), z dokładnością do izomorfizmu | 1036 |

Zmiana liczby SCC po dodaniu łuku:

| Zmiana liczby SCC | Liczba operacji |
|---:|---:|
| 0 | 15 384 |
| −1 | 7 464 |
| −2 | 1 512 |
| −3 | 216 |

W grafie skierowanym pojedynczy nowy łuk może więc scalić więcej niż dwie SCC naraz. Nie ma już prostej dychotomii z grafu nieskierowanego, gdzie dodanie jednej krawędzi albo łączy dwie składowe, albo zwiększa rangę cykliczną o jeden.

## Kontrpróba: lokalny opis nie wyznacza skutku globalnego

Zdefiniowano prosty lokalny podpis dodawanego łuku: stopnie wejściowe i wyjściowe obu końców, liczba wspólnych poprzedników i następników oraz informacja, czy istnieje łuk przeciwny.

Ten sam podpis lokalny wystąpił w 168 różnych konfiguracjach; w 52 podpisach obserwowano więcej niż jedną zmianę liczby SCC. Co istotne, można znaleźć kontrprzykład nawet przy tym samym stanie początkowym:

- istnieją łuki: 0→2 oraz 1→0;
- dodanie łuku 1→2 nie zmienia liczby SCC;
- dodanie łuku 2→1 zmniejsza liczbę SCC o 2.

Dla obu kandydatów lokalny podpis końców jest taki sam według powyższej definicji, ale skutek zależy od globalnego układu osiągalności. To mocniejszy przykład niż porównanie różnych grafów początkowych: sama lokalna charakterystyka końców nie wystarcza nawet wtedy, gdy tło relacyjne jest identyczne.

## Wniosek dla TIMDR

1. Nie można przenosić wyniku z relacji nieskierowanych na relacje skierowane bez ponownego dowodu.
2. Kandydat na jednostkę zmiany nadal powinien zawierać kontekst przejścia, np. U = (S_przed, ΔR, S_po), a nie tylko lokalny opis zmienionej relacji.
3. Trzeba rozdzielić co najmniej trzy poziomy:
   - zmianę relacji w strukturze;
   - skutek globalny tej zmiany dla osiągalności/spójności;
   - rozróżnialność i rejestrację tego skutku przez określoną procedurę lub odbiornik.
4. Liczba SCC jest tu wyłącznie wskaźnikiem strukturalnym w modelu grafowym. Nie jest sama w sobie jednostką informacji ani dowodem na geometrię fizyczną.
5. Wynik wspiera kontekstowy charakter opisu zmiany, ale nie dowodzi, że informacja jest geometrią. Nie wprowadzamy na tej podstawie nowego aksjomatu.

## Ograniczenia i następny test

To pełne przeszukanie małego, skończonego modelu, a nie eksperyment fizyczny. Następny test powinien wprowadzić wagi relacji albo relacje wyższego rzędu i sprawdzić, czy kandydat U=(S_przed, ΔR, S_po) nadal daje stabilny opis, oraz czy można znaleźć różne przejścia o tych samych prostych niezmiennikach globalnych.

