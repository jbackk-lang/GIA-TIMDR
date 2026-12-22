# Badanie jednostki informacji jako zmiany relacji — eksperyment strukturalny 2026-12-22

## Status

Notatka badawcza i wynik eksperymentu modelowego. Nie jest nowym aksjomatem ani potwierdzeniem fizycznej ontologii TIMDR. Model używa skończonych grafów relacyjnych; nie zakłada osadzenia w przestrzeni euklidesowej ani współrzędnych.

## Pytanie

Czy jednostkę informacji można scharakteryzować przez samą wielkość zmiany, czy trzeba uwzględnić strukturę przed zmianą i po niej?

Jeśli ten sam rodzaj elementarnej zmiany daje różne skutki zależnie od kontekstu relacyjnego, jednostka nie może być opisana wyłącznie jako izolowana różnica.

## Model i procedura

Przyjęto cztery abstrakcyjne elementy i wszystkie nieizomorficzne proste grafy nieskierowane na czterech wierzchołkach. Relacja oznacza tu wyłącznie obecność/nieobecność połączenia; nie przypisano długości, współrzędnych ani metryki.

Dla każdego grafu wykonano wszystkie dopuszczalne pojedyncze dodania brakującej relacji. Porównywano:
- liczbę składowych spójności;
- liczbę niezależnych cykli (rząd cyklomatyczny);
- uporządkowany ciąg stopni;
- średnicę składowych;
- klasę izomorfizmu struktury przed i po zmianie.

Izomorfizm grafów służył do pominięcia samych nazw/etykiet wierzchołków. Nie jest to odległość geometryczna.

## Wynik

- Liczba nieizomorficznych struktur wejściowych: 11.
- Liczba dopuszczalnych pojedynczych dodań relacji we wszystkich reprezentantach: 33.
- Liczba różnych klas przejść (klasa struktury przed → klasa struktury po): 14.

Zatem 33 operacje dodania jednej relacji nie redukują się do jednej uniwersalnej jednostki strukturalnej. Nawet przy identycznej liczbie zmienionych relacji otrzymujemy różne klasy przejść.

Pojedyncze dodanie relacji może:
- połączyć wcześniej rozłączne składowe;
- zamknąć cykl bez zmiany liczby składowych;
- zmienić rozkład stopni;
- zmienić średnicę;
- zmienić kilka z tych własności jednocześnie.

To pokazuje, że liczność zmiany (tu: jedna dodana relacja) nie wystarcza do określenia jej skutku strukturalnego.

## Wniosek modelowy

Najmniejsza sensowna jednostka badania nie powinna być zapisywana jako samo ΔR. Należy zachować kontekst przejścia:

U = (S_przed, ΔR, S_po)

a następnie rozważać klasy równoważności takich przejść względem jawnie określonych przekształceń zachowujących relacje. W tym eksperymencie użyto izomorfizmu grafów.

Proponowana definicja robocza:

**Jednostka informacji TIMDR (kandydat): rozróżnialna klasa przejścia strukturalnego, określona przez zmianę relacji wraz z kontekstem struktury przed zmianą i po niej.**

Ta definicja nie zakłada, że informacja jest osobnym obiektem ani że ma własną strukturę. Strukturę mają konfiguracje relacji; jednostką badania jest ich rozróżnialna zmiana. Rejestracja i zachowanie śladu pozostają odrębnym etapem: samo przejście fizyczne nie gwarantuje, że jego ślad jest później dostępny.

## Ograniczenia i ryzyko kołowości

1. Graf jest już strukturą relacyjną. Eksperyment nie dowodzi, że fizyczna geometria powstaje z informacji.
2. Izomorfizm definiuje równoważność etykiet, a nie fizyczną równoważność układów.
3. Nie ma tu dynamiki fizycznej, propagacji, czasu fizycznego ani odbiornika.
4. Wybór relacji binarnej ogranicza klasę struktur. Relacje kierunkowe, ważone, wieloargumentowe i zależne od procesu mogą dać inne wyniki.
5. Nie wprowadzono metryki do identyfikowania jednostki. Własności takie jak średnica są użyte dopiero jako diagnostyka skutków przejścia i są wyprowadzane z grafu.
6. Wynik nie uzasadnia jeszcze utożsamienia jednostki z informacją ontologiczną. Jest testem definicji operacyjnej.

## Porównanie z aktualną literaturą

### 1. Geometria z korelacji kwantowych w czasie

Fullwood i Vedral (2025), *Geometry from quantum temporal correlations*, pokazują, że korelacje czasowe z sekwencyjnych pomiarów obserwabli Pauliego na pojedynczym kubicie odtwarzają strukturę metryczną przestrzeni euklidesowej 3D w przestrzeni obserwabli. Wynik jest niezależny od początkowego stanu kubitu. To mocny przykład, że relacje czasowe mogą kodować geometrię, ale dotyczy konkretnej konstrukcji kwantowej, nie dowodzi ogólnego prawa TIMDR.

### 2. Relacyjno-informacyjny model emergentnej geometrii

Buzea i współautorzy (2026), *An Axiomatic Relational–Informational Framework for Emergent Geometry and Effective Spacetime*, konstruują model, w którym ograniczenia dostępności relacyjnej na ważonych grafach prowadzą do efektywnej odległości, krzywizny i wymiaru po uśrednianiu. Autorzy jawnie zaznaczają, że jest to framework aksjomatyczny, a nie kompletna fenomenologiczna teoria fizyczna; pełna sygnatura Lorentzowska i równania grawitacyjne pozostają otwarte. Ważna różnica względem obecnej ontologii TIMDR: tam informacja relacyjna jest prymitywem, tutaj w TIMDR punktem wyjścia pozostaje struktura/geometria, a informacja ma być jej pochodną lub zarejestrowaną zmianą. Nie wolno utożsamiać tych stanowisk.

### 3. Causal sets

Carlip (2024), *Causal sets and an emerging continuum*, omawia, jak porządek przyczynowy wraz z lokalną informacją o objętości może odtwarzać geometrię czasoprzestrzeni w odpowiednich warunkach. Sam porządek nie ustala pełnej skali metrycznej, a większość możliwych zbiorów przyczynowych nie przypomina kontinuum. To wspiera wymóg badania, jakie dodatkowe własności jednostek/relacji są potrzebne do jednoznacznego wyłonienia geometrii.

### 4. Niejednoznaczność reprezentacji czasowej

Lie i Kwon (2026), *Probing Quantum States over Spacetime through Interferometry*, pokazują, że różne zespoły dynamik kwantowych mogą odpowiadać temu samemu quantum state over time (QSOT), a więc być nierozróżnialne w danym protokole interferometrycznym. To ostrzeżenie dla TIMDR: równoważność obserwowanych jednostek nie gwarantuje równoważności ukrytych procesów. Każda definicja jednostki musi podać, względem jakiego zbioru obserwacji i jakiej procedury jest rozróżnialna.

## Konsekwencja dla dalszego programu TIMDR

Nie należy jeszcze modyfikować aksjomatów ontologicznych ani rekonstruować fizycznej geometrii. Następny etap powinien rozdzielić trzy pytania:

1. **Tożsamość przejścia:** kiedy dwie zmiany są tą samą jednostką (równoważność strukturalna)?
2. **Rozróżnialność operacyjna:** jakie obserwacje/odbiorniki potrafią je odróżnić i jaki ślad musi przetrwać?
3. **Wpływ geometrii:** które cechy przejścia zmieniają się, gdy zmienia się geometria relacji, a które pozostają niezmiennicze?

Dopiero po tym można sprawdzać, czy charakterystyka jednostek informacji wyznacza geometrię relacji, czy tylko geometrię przestrzeni obserwacji.

## Źródła

- Fullwood, J.; Vedral, V. (2025), *Geometry from quantum temporal correlations*, arXiv:2502.13293: https://arxiv.org/abs/2502.13293
- Buzea, C.G. et al. (2026), *An Axiomatic Relational–Informational Framework for Emergent Geometry and Effective Spacetime*, Axioms 15(2), 154: https://doi.org/10.3390/axioms15020154
- Carlip, S. (2024), *Causal sets and an emerging continuum*, General Relativity and Gravitation 56, 95: https://doi.org/10.1007/s10714-024-03281-1
- Lie, S.H.; Kwon, H. (2026), *Probing Quantum States over Spacetime through Interferometry*, Physical Review Letters 136, 250201: https://doi.org/10.1103/t6jg-z17r
