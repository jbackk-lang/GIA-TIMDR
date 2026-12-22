# BADANIE 4 — ważona relacja i wpływ zmiany na geometrię operacyjną (2026-12-22)

## Pytanie

Czy jednostkę zmiany można opisać samą zmianą wartości jednej relacji, czy jej skutek zależy od całej sieci? Czy waga relacji wpływa na wielkości geometryczne wyznaczane z sieci?

## Model i metoda

- Cztery wierzchołki.
- Sześć możliwych relacji nieskierowanych między różnymi wierzchołkami.
- Każda relacja ma wagę 0, 1 albo 2; zero oznacza brak relacji.
- Przebadano wszystkie 3^6 = 729 oznakowanych stanów.
- Stany utożsamiano przez permutacje wierzchołków: uzyskano 66 klas izomorfizmu.
- W każdym stanie zmieniano wagę jednej relacji na jedną z dwóch pozostałych wartości.
- Łącznie: 729 × 6 × 2 = 8748 przejść oznakowanych; 486 klas przejść (stan przed → stan po) z dokładnością do izomorfizmu.

Aby sprawdzić wpływ wagi na odległość, przyjęto wyłącznie jako model operacyjny koszt krawędzi c(e)=1/w(e), a odległość między wierzchołkami jako najkrótszą sumę kosztów. To założenie nie jest wyprowadzone z TIMDR ani nie jest jedyną możliwą interpretacją wagi.

## Wyniki strukturalne

Zmiana wagi może:
- pozostawić liczbę składowych i rangę cykliczną bez zmian;
- przy zmianie 0 ↔ dodatnia dodać lub usunąć połączenie, co może zmienić liczbę składowych;
- przy zmianie dodatniej wagi 1 ↔ 2 zachować topologię nośnika relacji, ale zmienić odległości operacyjne.

To rozdziela dwa rodzaje skutku: zmianę samego istnienia relacji oraz zmianę jej intensywności/kosztu.

## Kontrpróba lokalności

Znaleziono dwa stany początkowe spójne, w których dodawana relacja ma identyczny lokalny podpis:
- oba jej końce mają siłę relacyjną 1;
- każdy koniec ma ten sam profil wag incydentnych: (0,0,1);
- między końcami nie ma wspólnego sąsiada;
- zmiana jest taka sama: waga 0 → 1.

Stan A ma wagi (01,02,03,12,13,23) = (0,0,1,0,1,1). Po dodaniu relacji 0–1 o wadze 1 średnica operacyjna pozostaje bez zmiany.

Stan B ma wagi (0,0,1,0,1,2). Po tej samej zmianie średnica operacyjna maleje o 0,5.

W obu przypadkach nowa relacja zamyka cykl w nośniku grafowym. Różnica wynika z alternatywnej drogi i jej wagi w całej sieci. Lokalny opis końców oraz sama wartość zmienianej relacji nie wyznaczają więc skutku metrycznego.

## Wniosek

1. Jednostka zmiany nie jest w pełni opisana przez lokalne Δw. Jej skutek zależy od stanu całej sieci.
2. Trzeba odróżnić zmianę topologiczną (czy relacja istnieje) od zmiany metrycznej (jaki koszt/odległość jej przypisujemy).
3. Dwa przejścia mogą mieć ten sam lokalny podpis i tę samą zmianę wagi, a jednak dawać różne zmiany odległości globalnych.
4. Kandydat U=(S_przed, ΔR, S_po) nadal jest lepszym opisem przejścia niż samo ΔR. Do porównania przejść należy dodatkowo określić, jakie cechy są obserwowane i z jaką dokładnością.
5. To nie dowodzi, że informacja jest geometrią. Pokazuje, że zmiana relacji może modyfikować strukturę nośnika oraz geometrię operacyjną wyznaczoną przez jawnie przyjętą regułę wag.

## Ograniczenia i kolejny test

Wagi 0/1/2 są dyskretne i bez jednostki fizycznej. Koszt 1/w został wybrany jako jedna z możliwych konwencji. Następny test powinien porównać kilka reguł przekształcenia wagi w koszt, a następnie sprawdzić, które wnioski są niezmienne względem tej konwencji. Dopiero cechy odporne na zmianę reguły mają szansę być kandydatami na ogólniejsze niezmienniki TIMDR.
