# BADANIE 7 — RELACJE WIELOTYPOWE I TOŻSAMOŚĆ PRZEJŚCIA

**Data:** 2026-12-22  
**Status:** eksperyment kombinatoryczny na skończonym modelu; wynik matematyczny dla przyjętej klasy struktur, nie prawo fizyczne.

## 1. Pytanie

Czy opis przejścia jako jednej klasy izomorfizmu przy wspólnym przekształceniu elementów pozostaje użyteczny, gdy między tymi samymi elementami mogą występować różne typy relacji? Czy proste zestawy liczników i stopni wystarczą do rozróżnienia takich zmian?

To rozszerza poprzednie badanie bezmetryczne. Nie zakładamy odległości ani współrzędnych. Rozróżniamy dwa typy relacji, oznaczone A i B.

## 2. Model i procedura

Badana struktura ma cztery oznaczone początkowo elementy. Dla każdej z sześciu nieuporządkowanych par stan relacji przyjmuje jedną z trzech wartości: brak relacji, relacja A albo relacja B. Liczba stanów oznaczonych wynosi zatem \(3^6=729\).

Dla każdej struktury wykonano każdą możliwą zmianę stanu jednej pary na jedną z dwóch pozostałych wartości. Obejmuje to dodanie relacji A/B, usunięcie istniejącej relacji oraz zmianę typu A↔B.

Łącznie: \(729\cdot6\cdot2=8748\) oznaczonych przejść.

Dwa przejścia uznano za równoważne wtedy i tylko wtedy, gdy **ta sama permutacja elementów** przekształca zarówno strukturę przed zmianą, jak i strukturę po zmianie. Nie wolno niezależnie przemianować elementów przed i po zmianie, bo zniszczyłoby to informację o tym, które elementy uczestniczyły w przejściu.

## 3. Wyniki

- Stany oznaczone: **729**.
- Oznaczone przejścia jednorelacyjne: **8748**.
- Klasy przejść przy wspólnym izomorfizmie: **486**.
- Różne wartości badanego podpisu zbiorczego: **126**.
- Podpisy, które łączyły więcej niż jedną klasę przejścia: **108**.
- Największa liczba klas przejścia o tym samym podpisie: **9**.

Podpis zbiorczy obejmował: rodzaj zmiany (stary typ → nowy typ), liczbę relacji każdego typu przed i po zmianie oraz posortowane zmiany stopni dla każdego typu relacji. Mimo tego 108 podpisów nie identyfikowało jednej klasy przejścia.

## 4. Kontrprzykład — ta sama zmiana lokalnych liczników, inna relacja przestrzenna

Weźmy strukturę początkową z jedną relacją B między elementami 2 i 3. W obu wariantach dodajemy jedną relację A.

- Wariant I: dodajemy A między 1 i 3. Nowa relacja A ma wspólny element z istniejącą relacją B.
- Wariant II: dodajemy A między 0 i 1. Nowa relacja A jest rozłączna z istniejącą relacją B.

W obu wariantach liczby relacji przed zmianą i po niej są identyczne: przed zmianą (A=0, B=1), po zmianie (A=1, B=1). Zmiany stopni A i B, po posortowaniu, również są identyczne. Mimo to przejścia nie są równoważne przy wspólnym przemianowaniu elementów: w pierwszym wariancie relacje A i B stykają się w jednym elemencie, w drugim są rozłączne.

To pokazuje, że same liczności i stopnie nie zachowują informacji o mieszanym układzie relacji. Potrzebna jest informacja o tym, jak typy relacji są wzajemnie osadzone na tych samych elementach.

## 5. Wniosek

W modelu wielotypowym utrzymuje się wcześniejszy wynik: pełna klasa przejścia przy wspólnym izomorfizmie jest jednoznacznym, bezmetrycznym opisem strukturalnej zmiany w obrębie badanego modelu. Proste agregaty — nawet osobne stopnie dla każdego typu relacji — mogą zgubić istotne różnice.

Ważne rozróżnienie:

1. **Tożsamość strukturalna przejścia** — klasa przejścia względem wspólnego izomorfizmu.
2. **Rozróżnialność operacyjna** — czy określona procedura pomiarowa potrafi odróżnić dwa przejścia.
3. **Rejestracja** — czy różnica pozostawia fizyczny, później rozróżnialny ślad.

Pierwszy poziom nie gwarantuje automatycznie drugiego ani trzeciego. Nie wolno więc utożsamiać klasy przejścia z gotową jednostką informacji.

## 6. Znaczenie dla hipotezy TIMDR

Wynik wspiera roboczą postać jednostki jako kontekstowego przejścia strukturalnego, a nie izolowanej zmiany jednej relacji:

\[
U=(S_{\mathrm{przed}},\Delta R,S_{\mathrm{po}}).
\]

Przy wielu typach relacji \(\Delta R\) musi zachowywać typ zmienionej relacji oraz jej osadzenie względem pozostałych relacji. Sama liczba zmienionych połączeń lub zmiana lokalnych stopni jest niewystarczająca.

Nie wynika z tego, że informacja jest strukturą. W zgodzie z przyjętym rozróżnieniem: struktura i jej zmiana są poziomem fizyczno-relacyjnym; informacja pojawia się wtedy, gdy zmiana jest rozróżnialna i zostaje zarejestrowana w odpowiednim procesie czasowym. To badanie testowało wyłącznie pierwszy poziom.

## 7. Ograniczenia i następny krok

- Relacje A i B są proste, niekierowane i binarne.
- Badanie dotyczy czterech elementów i pojedynczej zmiany jednej pary.
- Nie wprowadzono wag, kierunku, relacji wyższego rzędu, fizycznej propagacji ani rzeczywistego odbiornika.
- Wynik nie dowodzi uniwersalności opisu dla wszystkich struktur fizycznych.

Dalsze rozszerzenia wymagałyby relacji kierowanych i wieloargumentowych albo przejść wieloetapowych. Na tym etapie seria zostaje zamknięta zgodnie z poleceniem; nie zmieniono aksjomatów TIMDR.
