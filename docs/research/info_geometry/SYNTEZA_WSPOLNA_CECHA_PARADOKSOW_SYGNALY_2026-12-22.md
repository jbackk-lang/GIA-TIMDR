# SYNTEZA BADAWCZA — wspólny schemat paradoksów i możliwy pomost do sygnałów

Data: 2026-12-22
Status: mapa porównawcza i hipoteza robocza. Nie jest dowodem jednej wspólnej przyczyny paradoksów ani nowym aksjomatem TIMDR.

## 1. Korekta kierunku

Na tym etapie badanie paradoksu trójkąta nie powinno być utożsamiane z badaniem sygnałów. Trójkąt pozostaje osobnym przypadkiem do zrozumienia. Równolegle należy porównać pozostałe paradoksy i sprawdzić, czy istnieje wspólna struktura abstrakcyjna, którą da się następnie przełożyć na testy sygnałowe.

Zakres porównania:
- paradoks trójkąta — konstrukcja użytkownika; szczegółowa definicja wymaga osobnego, wiernego odtworzenia, więc nie przypisujemy mu jeszcze mechanizmu;
- hotel Hilberta;
- Banach–Tarski;
- paradoks Zenona;
- paradoks Simpsona;
- paradoks Russella.

## 2. Porównanie mechanizmów — bez wymuszania jednego wyjaśnienia

| Przypadek | Co daje pozorną sprzeczność | Co trzeba przywrócić lub doprecyzować |
|---|---|---|
| Hotel Hilberta | Nieskończony zbiór można przestawić bijektywnie, zwalniając miejsce mimo pełnego obłożenia | Rodzaj nieskończoności, bijekcja, założenie o nieograniczonej liczbie pokoi |
| Banach–Tarski | Rozkład i przekształcenia skończonej bryły prowadzą do dwóch kopii tej samej objętości | Aksjomat wyboru, nieprzystające/measurable pieces, brak zachowania zwykłej miary na tych częściach |
| Zenon | Skończona droga jest opisana jako nieskończona sekwencja etapów | Zbieżność szeregu/ciągu i rozróżnienie liczby etapów od sumy ich długości lub czasów |
| Simpson | Trendy w podgrupach mogą odwrócić się po agregacji | Warunkowanie, wagi grup, rozkład zmiennej ukrytej/zakłócającej |
| Russell | Naiwna reguła tworzenia zbioru prowadzi do sprzeczności przy samoodniesieniu | Ograniczenia schematu tworzenia zbiorów, typy lub aksjomaty teorii mnogości |
| Trójkąta | Mechanizm nieustalony w tej notatce | Najpierw formalna definicja konstrukcji, operacji i warunku uznawanego za paradoks |

Nie są to sześć wariantów jednego twierdzenia. Hilbert jest konstrukcją bijektywną; Banach–Tarski dotyczy miary i rozkładu; Zenon — granicy; Simpson — agregacji; Russell — samoodniesienia i reguł zbiorotwórczych. Wspólny mianownik, jeśli istnieje, musi być abstrakcyjniejszy niż „utrata informacji”.

## 3. Hipoteza wspólnej struktury: opis, operacja i warunek zachowania

Proponowany schemat do testowania:

1. Jest obiekt lub układ \(X\).
2. Wybieramy opis/obserwację \(\pi(X)\), który zachowuje tylko pewne cechy.
3. Wykonujemy operację \(T\) (przestawienie, rozkład, przejście graniczne, agregację, samoodniesienie).
4. Formułujemy wniosek na podstawie opisu po operacji.
5. Pozorna sprzeczność pojawia się, gdy niejawnie zmieniono dziedzinę, miarę, kolejność granicy i operacji, poziom agregacji, regułę samoodniesienia lub klasę dopuszczalnych obiektów.

Kluczowe pytanie nie brzmi zatem „czy każdy paradoks traci informację?”, lecz:
**jaki warunek lub niezmiennik jest zachowany przez operację, a jaki został pominięty w opisie?**

Można roboczo zapisać:
\[
X \xrightarrow{\pi} z, \qquad X\xrightarrow{T}T(X), \qquad
\pi(T(X))\;?\;\widehat T(\pi(X)).
\]
Jeżeli nie istnieje dobrze określona operacja \(\widehat T\) na skróconym opisie albo diagram nie komutuje, sam opis \(z\) może nie wystarczać do przewidzenia wyniku transformacji. To jest kandydat na wspólny wzorzec reprezentacyjny, nie twierdzenie wyjaśniające wszystkie paradoksy.

## 4. Co jest naprawdę wspólne, a co tylko analogiczne

Wspólne na wysokim poziomie:
- trzeba jawnie określić dziedzinę obiektów i dozwolone operacje;
- wynik zależy od tego, jakie relacje/warunki uznajemy za zachowane;
- przejście między opisem szczegółowym i skróconym może zmienić prawdziwość wniosku;
- nie wolno przenosić własności przez transformację bez dowodu niezmienniczości.

Różnice, których nie wolno zacierać:
- Hilbert nie wymaga utraty informacji: bijekcja zachowuje pełną strukturę zbiorową;
- Banach–Tarski nie jest zwykłą utratą danych, lecz ograniczeniem intuicji miary dla nieprzystających części;
- Zenon nie jest sprzecznością matematyki analizy: granice i szeregi rozwiązują standardowe wersje;
- Simpson jest najbliższy problemowi agregacji i pominiętej zmiennej;
- Russell dotyczy niespójnej reguły definicji, a nie pomiaru obiektu.

Dlatego hipoteza „wszystkie paradoksy to utrata informacji” zostaje odrzucona jako zbyt mocna i niepoprawna.

## 5. Możliwy pomost do sygnałów — tylko operacyjny

Najbardziej obiecujący pomost nie polega na przeniesieniu paradoksów wprost do fizyki sygnału. Polega na zbudowaniu testów, w których kontrolujemy opis, transformację i niezmiennik.

Dla sygnału \(x(t)\) porównać:
- pełną sekwencję próbek;
- histogram/amplitudowe MIN–MAX;
- widmo lub moduł STFT;
- widmo wraz z fazą;
- kolejność zdarzeń i czasy ekstremów;
- agregację okien w grupy;
- trajektorię opóźnieniową.

Testy:
1. **Kontrola permutacji:** tasowanie próbek zachowuje histogram, ale niszczy kolejność czasową. Czy klasyfikator/miara nadal odróżnia reżimy?
2. **Kontrola agregacji:** skonstruować dwie grupy o trendach warunkowych i wagach, które dają odwrócenie po połączeniu (analog Simpsona). Sprawdzić, czy model raportuje wynik globalny i wyniki grupowe.
3. **Kontrola fazy:** sygnały o tym samym module widma, ale różnej fazie/strukturze czasowej. Sprawdzić, które cechy odróżniają przebiegi.
4. **Kontrola reparametryzacji czasu:** zmienić tempo próbkowania lub mapę zegara bez zmiany mechanizmu źródłowego; sprawdzić, czy wykryta „zmiana geometrii” nie jest artefaktem czasu odbiornika.
5. **Kontrola wielu odbiorników:** rozdzielić zmianę generatora, kanału i odbiornika zgodnie z istniejącą macierzą G/H/R.

Nie wszystkie testy są testami paradoksu. To operacjonalizacje wspólnej kwestii: co przetrwało transformację i czy obserwacja zawiera wystarczające dane do wnioskowania.

## 6. Kryterium możliwego odkrycia

Wspólna cecha miałaby wartość naukową dopiero wtedy, gdy:
- zostanie zdefiniowana niezależnie od nazw paradoksów;
- da się wskazać, w których przypadkach występuje, a w których nie;
- przewidzi konkretny wynik testu, którego nie przewiduje prosty model bazowy;
- przejdzie testy negatywne i ablacją wykaże, która część opisu jest konieczna;
- w sygnałach poprawi wykrywanie/predykcję na danych odłożonych, bez przecieku i bez przypisywania źródłu zmian, które mogły powstać w kanale lub odbiorniku.

Sukces sygnałowy oznaczałby użyteczność konkretnej reprezentacji lub niezmiennika dla danego zadania. Nie dowodziłby automatycznie, że znaleziono uniwersalny mechanizm wszystkich paradoksów ani „elementarną cząstkę informacji”.

## 7. Decyzja badawcza

- Wstrzymać rozszerzanie geometrii trójkąta jako głównego toru badania sygnałów.
- Zachować dotychczasowe notatki o trójkącie jako osobną linię.
- Główny tor porównawczy: sześć przypadków, ich operacje, dziedziny i niezmienniki.
- Główny kandydat na wspólną strukturę: **niedopasowanie między pełnym układem a jego reprezentacją po transformacji**, z obowiązkowym rozróżnieniem przypadków, w których informacja jest tracona, przypadków bijektywnych oraz przypadków niezgodności definicyjnej.
- Dopiero potem wybrać 2–3 testy sygnałowe, które dają falsyfikowalne przewidywania.

Nie zmieniono aksjomatów, formalizmów ani kodu. Zachowano rozdział między hipotezą matematyczną a testowalnym programem sygnałowym.
