# WYKONANIE TESTOW RELACYJNYCH, AGREGACJI I NIEZMIENNIKOW — 2026-12-22

**Status:** wykonano ponowne uruchomienia/reprodukcje syntetycznych eksperymentów z kodu badawczego oraz dodatkowy test agregacji Simpsona. To nie są wyniki na rzeczywistych sygnałach. Nie zmieniano kodu produkcyjnego, wag ani aksjomatów TIMDR.

## 1. Środowisko i zakres

Uruchomiono eksperymenty w środowisku Python z:
- NumPy 2.3.5
- scikit-learn 1.8.0
- SciPy 1.17.0

Odtworzono logikę następujących skryptów repozytorium:
- `relational_information_intervention.py`
- `relational_causal_homometry.py`
- `relational_sequence_test.py`

Dodatkowo wykonano kontrolowany eksperyment agregacyjny inspirowany paradoksem Simpsona. Wyniki należy traktować jako weryfikację mechanizmów w danych syntetycznych, a nie walidację TIMDR na rzeczywistych pomiarach.

## 2. Test relacji czasowych i pamięci procesu

W konstrukcji są trzy identyczne zdarzenia lokalne, a ich odstępy występują w dwóch kolejnościach: (18, 38) oraz (38, 18). Globalne lokalne trójki MIN–MAX–czas są identyczne dla wszystkich próbek. Stan końcowy jest wyliczany przez rekurencyjną pamięć z parametrem `alpha=0.97`.

Podział: 4000 próbek treningowych, 2000 testowych.

| Reprezentacja | R² — naturalny stan | R² — po resecie pamięci |
|---|---:|---:|
| tylko lokalne trójki | -0.00030 | -0.00013 |
| uporządkowane odstępy | **0.87123** | -0.00015 |
| nieuporządkowany zestaw odstępów | -0.00030 | -0.00013 |
| trójki + uporządkowane odstępy | **0.87123** | -0.00015 |

Średni stan pamięci: 0.76540 dla kolejności (18,38) oraz 0.90031 dla (38,18). Po resecie pamięci cel staje się losowy i przewidywalność znika.

**Powtórzenie z 10 ziarnami:** średnie R² dla uporządkowanych odstępów wyniosło 0.87975 (SD 0.00389); po resecie pamięci -0.00123 (SD 0.00092).

**Interpretacja:** w tej konkretnej konstrukcji kolejność relacji czasowych przewiduje stan pamięci, ale same lokalne trójki i nieuporządkowany zbiór odstępów tego nie robią. Reset pamięci jest ważną kontrolą: pokazuje, że zależność wynika z założonej dynamiki pamięci, a nie z samego rozkładu etykiet. To dowód działania syntetycznego mechanizmu, nie dowód uniwersalnej przewagi cech relacyjnych.

## 3. Test homometrii: ta sama moc widma, różna kolejność

Odtworzono parę wzorców zdarzeń:
- A = [0, 1, 4, 10, 12, 17]
- B = [0, 1, 8, 11, 13, 17]

Oba wzorce mają identyczny multizbiór odległości między wszystkimi parami punktów, ale różne uporządkowane odstępy sąsiednie:
- A: [1, 3, 6, 2, 5]
- B: [1, 7, 3, 2, 4]

Dla idealnych, bezszumowych impulsów:
- MIN i MAX są identyczne;
- różnica indeksów pierwszego maksimum i minimum jest identyczna;
- maksymalna różnica mocy DFT wynosiła około 2.84e-14 (błąd numeryczny na poziomie precyzji zmiennoprzecinkowej).

W klasyfikacji syntetycznej:
- uporządkowane odstępy: accuracy 0.9647 w danych obserwacyjnych;
- globalna trójka: 0.4947;
- moc widma: 0.5167;
- pełny przebieg: 0.5553.

Po interwencji, która losowo odrywa stan pamięci od historii wzorca:
- uporządkowane odstępy: 0.4900;
- globalna trójka: 0.5073;
- moc widma: 0.4713.

Cecha `actual_memory` osiągała około 0.965 również po interwencji, ale jest to bezpośrednio podana zmienna stanu/wyrocznia, a nie uczciwa cecha dostępna z samego sygnału. Nie należy traktować tego wyniku jako skuteczności predykcyjnej.

**Interpretacja:** test pokazuje, że nawet moc widma i globalna trójka mogą nie rozróżniać określonych układów zdarzeń, podczas gdy uporządkowane odstępy rozróżniają je w obserwacyjnym modelu z pamięcią. Po rozłączeniu historii i stanu predykcja z odstępów spada do poziomu losowego. To istotny wynik metodologiczny: relacja może być predykcyjna tylko przy określonym mechanizmie przyczynowym.

## 4. Test globalnej redukcji reprezentacji

Odtworzono test `relational_sequence_test.py`:
- 2000 przykładów treningowych;
- 1000 niezależnych przykładów testowych;
- etykieta dotyczyła parametru przyszłego procesu AR(1);
- lokalne zdarzenia miały identyczne globalne MIN, MAX i czas między ekstremami.

| Reprezentacja | Liczba cech | Accuracy |
|---|---:|---:|
| globalna MIN–MAX–czas | 3 | 0.5000 |
| cztery lokalne okna relacyjne | 16 | **1.0000** |
| pełny przebieg | 128 | **1.0000** |

W zbiorze testowym globalna trójka miała tylko jedną unikalną wartość. Wynik 1.0 dla cech relacyjnych oznacza, że w tym generatorze etykieta została zakodowana w rozkładzie zdarzeń lokalnych. Nie jest to niezależny dowód na ogólną skuteczność takiej reprezentacji; generator i cechy należy traktować jako demonstrację konstrukcji.

## 5. Dodatkowy test agregacji Simpsona

Zbudowano dwa kanały/grupy trudności: easy i hard. Metoda A ma wyższą skuteczność od B w każdej grupie, ale udział grup różni się między metodami:
- A: 20% easy, 80% hard;
- B: 80% easy, 20% hard.

W pojedynczym przebiegu (100 000 prób na każdą komórkę):

| Grupa | A | B | A − B |
|---|---:|---:|---:|
| easy | 0.89938 | 0.84862 | +0.05076 |
| hard | 0.49788 | 0.44977 | +0.04811 |

Po zastosowaniu różnych wag:
- wynik globalny A: 0.57818;
- wynik globalny B: 0.76885;
- różnica globalna A − B: **-0.19067**.

Powtórzenie z 10 ziarnami:
- średnia różnica warunkowa A − B w easy: +0.04999;
- średnia różnica warunkowa A − B w hard: +0.04957;
- średnia różnica globalna A − B: **-0.18992** (SD 0.00140).

**Interpretacja:** odwrócenie wyniku jest stabilne i wynika wyłącznie ze zmiany wag grup. To syntetyczny przykład; nie oznacza, że w dotychczasowych danych TIMDR występuje paradoks Simpsona. Pokazuje, dlaczego wyniki globalne trzeba raportować razem z wynikami warunkowymi i udziałami grup.

## 6. Wspólny wniosek po wykonaniu

Wyniki wspierają węższą tezę roboczą:

**Opis sygnału jest wystarczający tylko względem określonego zadania, transformacji, mechanizmu procesu i sposobu agregacji.**

Trzy rozróżnienia są kluczowe:
1. **Niewystarczająca reprezentacja:** różne historie mogą mieć ten sam skrócony opis.
2. **Zmiana wag/agregacji:** globalny wynik może zmienić znak bez zmiany zależności wewnątrz grup.
3. **Zależność przyczynowa:** cecha relacyjna może przewidywać stan, dopóki rzeczywiście istnieje mechanizm wiążący historię z przyszłością; po interwencji zrywającej ten związek jej przewaga znika.

Nie wynika z tego, że wszystkie paradoksy mają jedną przyczynę ani że wykryto nową uniwersalną własność sygnału. Najmocniejszy wspólny mianownik pozostaje metodologiczny: przed przeniesieniem wniosku przez redukcję, transformację lub agregację trzeba sprawdzić, czy warunki jego prawdziwości nadal obowiązują.

## 7. Decyzja dla kolejnego etapu

1. Nie zmieniać definicji MIN–MAX–CZAS ani aksjomatów TIMDR na podstawie tych testów.
2. Następny test wykonać na rzeczywistych danych sygnałowych z podziałem po niezależnych sesjach i urządzeniach.
3. Dla każdej sesji zachować osobno: etykietę źródła, kanału, odbiornika, zegara/próbkowania oraz grupę agregacji.
4. Porównać MIN–MAX–CZAS, relacje uporządkowane, fazę i pełny przebieg przy wyrównanym budżecie cech.
5. Z góry ustalić klasę UNKNOWN, gdy przyczyny zmiany nie da się zidentyfikować.
6. Wyniki zerowe i negatywne zachować; nie wybierać reprezentacji na podstawie samego wyniku treningowego.

**Nie uruchomiono testu na rzeczywistych sygnałach**, ponieważ w tej sesji nie wskazano konkretnego zbioru danych ani jego ścieżki. Nie należy zastępować go kolejną symulacją i nazywać walidacją empiryczną.
