# Badanie 6 — niezmiennik przejścia bez metryki

**Data:** 2026-12-22  
**Status:** dokładna enumeracja małych grafów; wynik matematyczny dla modelu, nie uniwersalne prawo fizyczne.

## Pytanie

Czy można opisać jednostkę zmiany niezmiennikiem, który nie wymaga wag, odległości ani wyboru metryki?

## Procedura

Przebadano wszystkie 64 oznakowane proste grafy nieskierowane na czterech wierzchołkach. Dla każdego grafu wykonano wszystkie sześć możliwych operacji przełączenia relacji: dodanie nieobecnej krawędzi albo usunięcie obecnej.

Łącznie: 64 × 6 = 384 przejścia.

Przejścia uznawano za równoważne, jeżeli istniało jedno przestawienie wierzchołków, które jednocześnie odwzorowywało stan przed zmianą i stan po zmianie. Nie wolno niezależnie przemianować stanu początkowego i końcowego, bo utracilibyśmy informację o tym, które elementy uczestniczyły w zmianie.

## Wynik dokładnej klasyfikacji

384 oznakowane operacje zredukowały się do 28 klas przejść z dokładnością do wspólnego izomorfizmu wierzchołków.

To daje konkretny niezmiennik bez metryki: **klasa izomorfizmu całego przejścia** (stan przed, zmieniona relacja, stan po). Nie wymaga ona wag ani współrzędnych. Zachowuje jednak całą strukturę relacyjną, więc nie jest małym skalarnym skrótem.

## Próba obalenia krótkiego niezmiennika

Sprawdzono skrót złożony z rodzaju operacji (dodanie/usunięcie), posortowanego multizbioru zmian stopni wierzchołków, zmiany liczby składowych oraz zmiany rangi cyklicznej.

Ten podpis nie wystarcza. Dla czterech różnych podpisów znaleziono po siedem nieizomorficznych klas przejść.

Przykład dla dodania krawędzi:
- stan początkowy pusty, dodajemy jedną krawędź;
- stan początkowy zawiera jedną krawędź, dodajemy drugą do tego samego wierzchołka;
- stan początkowy zawiera jedną krawędź, dodajemy krawędź rozłączną.

W każdym przypadku zmiana stopni ma ten sam posortowany podpis (0,0,1,1), liczba składowych maleje o jeden, a ranga cykliczna się nie zmienia. Jednak otrzymane przejścia nie są izomorficzne: w pierwszym przypadku przechodzimy z czterech izolowanych wierzchołków do pojedynczej pary; w drugim powstaje ścieżka długości dwóch i dwa izolowane wierzchołki; w trzecim powstają dwie rozłączne pary.

## Wniosek

1. Istnieje niezmiennik przejścia niezależny od metryki: pełna klasa przejścia modulo wspólne przemianowanie elementów.
2. Proste agregaty liczbowe nie zachowują całej tożsamości przejścia.
3. Jeżeli chcemy skrócić opis do niewielkiej liczby cech, musimy jawnie wskazać, jakie różnice wolno utracić. Nie ma podstaw, by uznać jeden zestaw lokalnych lub globalnych liczb za uniwersalny.
4. Sama klasa przejścia nie jest jeszcze jednostką informacji w sensie TIMDR. To kandydat na obiektywny opis zmiany strukturalnej. Informacyjność wymaga jeszcze określenia, czy i przez jaki proces ta zmiana staje się rozróżnialna oraz zarejestrowana.

## Znaczenie dla TIMDR

To badanie daje istotne rozdzielenie: można zdefiniować tożsamość zmiany relacyjnej przed wyborem geometrii liczbowej. Geometria może być później wyprowadzana lub przypisywana przez określoną regułę, ale nie musi być zakodowana w samym niezmienniku przejścia.

Nie wynika z tego, że geometria jest zbędna ani że informacja jest samą strukturą. Wynika jedynie, że opis relacyjnej zmiany może być pierwotniejszy od jej metrycznego pomiaru.

## Następny test

Przejść od grafów prostych do struktur z wieloma typami relacji i relacjami skierowanymi, a następnie sprawdzić, czy wspólny izomorfizm przejścia nadal daje naturalną klasę równoważności. Trzeba też zbadać, jakie dodatkowe dane o chronologicznym następstwie i rejestracji są konieczne, aby przejście strukturalne stało się jednostką informacyjną.
