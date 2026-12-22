# Obserwacje: naturalna krzywizna a anomalia relacyjna w TIMDR

**Data:** 2026-12-22  
**Status:** notatka badawcza; hipotezy do walidacji, nie nowe aksjomaty.  
**Powiązanie:** eksperymenty syntetyczne dotyczące anomalii, sprzężonych sygnałów i zmiany dalszej dynamiki; badanie rzeczywistych sygnałów Ridgecrest opisane w `EXPERIMENT_REAL_SIGNAL_ORDER_CHRONOPROCESS_2026-12-22.md`.

## 1. Pytanie

Czy anomalię sygnału należy definiować jako odchylenie od prostej lub idealnej geometrii, czy raczej jako zmianę organizacji relacji dynamicznych właściwych danemu układowi?

Pytanie wynika z założenia roboczego, że rzeczywiste procesy nie muszą przebiegać po prostych trajektoriach, a zakrzywienie i nieliniowość mogą należeć do naturalnej organizacji ruchu.

## 2. Najważniejsze obserwacje z testów syntetycznych

W serii modeli syntetycznych uzyskano następujące jakościowe wyniki:

1. Duże, krótkotrwałe odchylenie jednego sygnału nie musi zmienić dalszego stanu drugiego sygnału.
2. Mniejsze, dłużej działające zaburzenie może wywołać większą reakcję, a w modelu z dwoma stabilnymi stanami nawet przełączyć układ do innego stanu.
3. W modelu nieliniowym pojawiło się krytyczne spowolnienie: tempo odzyskiwania równowagi zmniejszało się przed przejściem między stanami.
4. Sama krzywizna trajektorii nie oznaczała anomalii. Naturalna trajektoria mogła być zakrzywiona i zmieniać krzywiznę.
5. Detekcja zależała od tego, jakie relacje mierzono: odległość/promień, zmiany kąta, tempo ruchu i geometria kolejnych odcinków dawały różne wyniki.
6. Zmiana tempa ruchu mogła być słabo widoczna w cechach amplitudowych, a wyraźniejsza w cechach relacyjnych.
7. Stopniowa zmiana krzywizny okazała się trudniejsza do odróżnienia od naturalnej zmienności niż nagłe odchylenie promieniowe.

### 2.1 Wyniki liczbowe z ostatniego modelu trajektorii

W poprzednim przebiegu uzyskano następujące wartości ROC AUC:

| Rodzaj zaburzenia | Detektor promieniowy/amplitudowy | Detektor relacji kątowych | Detektor geometryczny odcinków |
|---|---:|---:|---:|
| Chwilowe odchylenie promieniowe | 0,999 | 0,486 | 0,567 |
| Trwała zmiana tempa ruchu | 0,510 | 0,694 | 0,674 |
| Stopniowa zmiana krzywizny | 0,508 | 0,598 | 0,573 |

**Ograniczenie reprodukcji:** te wartości zostały przekazane w podsumowaniu poprzedniego przebiegu, ale w tej notatce nie ma kompletnego kodu generatora, ziaren losowych, definicji wszystkich cech ani procedury podziału danych. Nie należy traktować ich jako niezależnie odtworzonego benchmarku ani jako dowodu przewagi TIMDR. Zachowujemy je jako wyniki wstępne, wymagające odtworzenia.

## 3. Rozróżnienie pojęć

Na potrzeby dalszych badań należy rozdzielać:

- **Krzywizna naturalna:** zakrzywiony przebieg zgodny z modelem odniesienia danego procesu.
- **Zmiana krzywizny:** zmiana kształtu trajektorii; sama w sobie nie przesądza o anomalii.
- **Odchylenie lokalne:** różnica względem przewidywanego przebiegu w danym miejscu/czasie.
- **Anomalia relacyjna:** zmiana relacji między elementami procesu, której nie wyjaśnia przyjęty model odniesienia.
- **Skutek dynamiczny:** wpływ zaburzenia na dalszy przebieg jednego lub wielu sygnałów.
- **Zmiana organizacji układu:** trwała lub metastabilna zmiana relacji/dynamiki, np. przejście do innego stanu.

Anomalia jest zależna od modelu odniesienia. To samo zjawisko może być anomalią względem prostego modelu, a zachowaniem normalnym względem dokładniejszego modelu fizycznego. Dlatego nie wolno utożsamiać anomalii z samą krzywizną, nieliniowością ani dużą amplitudą.

## 4. Kandydat na zasadę badawczą TIMDR

**Wartość anomalii może zależeć bardziej od tego, jak zmienia ona dalsze relacje i dynamikę układu, niż od wielkości jej chwilowego odchylenia.**

Wynika z tego propozycja, by badać anomalię co najmniej na trzech poziomach:

1. **Odchylenie:** jak bardzo lokalny przebieg różni się od przewidywania?
2. **Oddziaływanie relacyjne:** jak zmieniają się zależności między sygnałami/składowymi?
3. **Następstwo:** czy zmiana relacji wpływa na dalszą ewolucję, powoduje powrót, trwałe przesunięcie lub przejście stanu?

Nie jest to jeszcze aksjomat ontologiczny TIMDR. To hipoteza operacyjna, która wymaga sprawdzenia na danych rzeczywistych i porównania z istniejącymi metodami detekcji zmian.

## 5. Ważne rozdzielenie: geometria a dynamika

Nieliniowość równania ruchu nie jest tym samym co krzywizna geometryczna. Zakrzywiona trajektoria w przestrzeni euklidesowej nie dowodzi zakrzywienia czasoprzestrzeni. Zmiana relacji w sygnale pomiarowym nie dowodzi sama przez się zmiany geometrii fizycznej.

W dalszych badaniach trzeba osobno określać:
- geometrię przestrzeni stanów lub relacji;
- kształt trajektorii w wybranej reprezentacji;
- prawo dynamiki i sprzężenia między sygnałami;
- geometrię fizycznego ośrodka/czasoprzestrzeni, jeśli istnieje niezależny pomiar lub model pozwalający ją identyfikować.

Nie należy przyjmować prostej jako uniwersalnego wzorca. Wzorzec musi wynikać z modelu procesu, a jego niepewność powinna być jawna.

## 6. Czego wyniki jeszcze nie dowodzą

- Nie dowodzą, że przyroda zawsze koduje istotne sygnały jako anomalie.
- Nie dowodzą, że każda anomalia zmienia dalszą dynamikę.
- Nie dowodzą, że małe zaburzenia są ogólnie ważniejsze od dużych.
- Nie dowodzą przewagi TIMDR nad klasycznymi metodami.
- Nie dowodzą wykrywania zakłóceń czasu ani krzywizny czasoprzestrzeni.
- Nie identyfikują fizycznej przyczyny obserwowanych zmian.
- Nie uzasadniają jeszcze zmiany aksjomatów ani implementacji Chronoprocesu.

## 7. Następne testy

1. Odtworzyć poprzedni model trajektorii z jawnym kodem, ziarnami, podziałem train/test i przedziałami ufności.
2. Wygenerować naturalne trajektorie o zmiennej krzywiźnie i sprawdzić, czy detektor nie nazywa ich anomaliami tylko dlatego, że są zakrzywione.
3. Wprowadzić zaburzenia o tej samej amplitudzie, lecz różnych skutkach dla dalszej dynamiki.
4. Rozdzielić zaburzenia przejściowe, odwracalne, trwałe i wywołujące przejście stanu.
5. Zastosować kontrole zachowujące rozkład amplitud, lokalną ciągłość i widmo, aby wykluczyć artefakty granic okien.
6. Sprawdzić te same miary na rzeczywistych sygnałach CLC/RIO oraz na innych zdarzeniach i stacjach; kontrolować pasmo, odpowiedź instrumentu, trend, szum i różnice ośrodka.
7. Porównać metody amplitudowe, relacyjne i dynamiczne z prostymi baseline'ami oraz metodami zmiany reżimu.
8. Dopiero po replikacji zdecydować, czy potrzebny jest nowy operator TIMDR lub korekta aksjomatów.

## 8. Roboczy wniosek

Najważniejszą obserwacją do zachowania jest rozdzielenie **naturalnej krzywizny** od **anomalii relacyjnej**. Nie należy mierzyć sygnału wyłącznie względem idealnej prostej ani utożsamiać anomalii z wielkością odchylenia. Trzeba badać, czy zmiana relacji wpływa na dalszy przebieg procesu i czy efekt ten pozostaje po uwzględnieniu naturalnej dynamiki układu.

To kierunek badawczy, nie zamknięty wynik teorii.
