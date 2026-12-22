# Badanie 5 — niezmiennik jednostki zmiany przy przekształcaniu wag

**Data:** 2026-12-22  
**Status:** eksperyment matematyczny na modelu grafowym; wynik nie jest jeszcze prawem fizycznym TIMDR.

## Pytanie

Czy jednostka zmiany zachowuje tożsamość, gdy zmienimy liczbowy sposób opisu wag relacji, ale zachowamy ich porządek?

Rozróżniamy strukturę nośną (które relacje istnieją), porządek wag, geometrię operacyjną (wynik konkretnej reguły wyznaczania odległości) oraz samą zmianę strukturalną.

## Test 1 — niezmienniki topologiczne

Zastosowanie tej samej ściśle rosnącej funkcji do wszystkich dodatnich wag, np. f(w)=w², zachowuje:
- obecność i brak każdej relacji;
- liczbę składowych;
- stopnie wierzchołków;
- cykle i rangę cykliczną;
- relację porządku wag oraz równość wag.

Są to niezmienniki względem takiej transformacji, o ile stosujemy ją jednakowo i nie zmieniamy znaczenia zera jako braku relacji.

## Test 2 — kontrprzykład dla geometrii najkrótszej drogi

W grafie czterech wierzchołków przyjmijmy wagi:
- 0—1 = 1
- 0—2 = 2
- 0—3 = 2
- 1—2 = 1
- 1—3 = 2
- 2—3 = 1

Odległość definiujemy jako sumę wag na ścieżce.

Przed transformacją:
- droga bezpośrednia 0—3 ma koszt 2;
- droga 0—1—2—3 ma koszt 1+1+1=3;
- wygrywa droga bezpośrednia.

Po zastosowaniu ściśle rosnącej transformacji f(w)=w²:
- droga bezpośrednia ma koszt 4;
- droga 0—1—2—3 ma koszt 1+1+1=3;
- wygrywa droga wieloetapowa.

Porządek pojedynczych wag nie został odwrócony, a jednak wybór najkrótszej drogi się zmienił. Sama klasa monotonicznie równoważnych opisów wag nie zachowuje więc geometrii addytywnej.

W enumeracji wszystkich 4^6=4096 przypisań wag 1–4 do sześciu krawędzi K4 znaleziono 328 przypadków, w których dla pary 0,3 zbiór najkrótszych ścieżek zmieniał się po transformacji kwadratowej. To wynik dla małego modelu, nie oszacowanie dla wszystkich sieci.

## Test 3 — alternatywna reguła: odległość wąskiego gardła

Jeżeli koszt ścieżki definiujemy jako maksimum wag na jej krawędziach, a odległość jako minimum tego maksimum po wszystkich ścieżkach, każda ściśle rosnąca transformacja f zachowuje ścieżki optymalne:

min_path max_edge f(w) = f(min_path max_edge w).

Wynika to z zachowania porządku przez f. Wartość odległości się przekształca, ale optymalna ścieżka pozostaje ta sama.

To pokazuje, że niezmienniczość zależy także od reguły, która przekształca relacje w geometrię.

## Wniosek dla kandydata jednostki informacji

Kandydat U=(S_przed, ΔR, S_po) nadal opisuje zmianę strukturalną, ale trzeba doprecyzować tożsamość jednostki:

1. **Tożsamość strukturalna:** przejście modulo izomorfizm, przy zachowaniu relacji i ich typów.
2. **Tożsamość porządkowa:** przejście modulo wspólną ściśle monotoniczną zmianę skali wag.
3. **Tożsamość geometryczna:** przejście zachowujące wybraną geometrię operacyjną — co nie wynika automatycznie z punktu 2.
4. **Rozróżnialność informacyjna:** zależy dodatkowo od procedury, która potrafi odróżnić dane przejście od alternatyw.

Najmocniejszy wynik: nie ma jednego niezmiennika geometrycznego bez określenia reguły interpretacji wag. Są natomiast niezmienniki strukturalne, które można badać przed wyborem metryki.

## Znaczenie dla TIMDR

Nie należy utożsamiać jednostki informacji z samą liczbą zmiany wagi ani z odległością wyliczoną jedną arbitralną funkcją. Bezpieczniejszy kierunek to najpierw opisać zmianę relacyjną i jej niezmienniki strukturalne, następnie określić warunki geometrycznej interpretacji, a dopiero później badać rejestrację i rozróżnialność.

To rozdziela strukturę i jej zmianę, geometryczną reprezentację oraz informację jako zmianę rozróżnialną i zarejestrowaną. Nie dowodzi jeszcze, że informacja jest geometrią ani że każda zmiana struktury staje się informacją.

## Następna próba falsyfikacji

Sprawdzić relacje o różnych typach i kierunkach oraz transformacje, które nie są wspólną monotoniczną zmianą skali. Następnie zbadać, czy da się zdefiniować niezmiennik jednostki przejścia bez arbitralnego wyboru metryki i bez utraty istotnych różnic strukturalnych.
