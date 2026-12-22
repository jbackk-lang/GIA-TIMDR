# Aksjomaty nadrzędne TIMDR — struktura, geometria, sygnał, czas i informacja

**Status: warstwa fundamentów / propozycja formalna do dalszej walidacji.**
Dokument porządkuje relacje nadrzędne dla gałęzi M/S, G i K. Nie zastępuje
ich aksjomatów domenowych, nie zmienia automatycznie kodu i nie ogłasza
hipotez fizycznych jako ustalonych praw.

## 0. Cel i hierarchia

TIMDR rozróżnia:
- **strukturę rzeczywistości** — to, co istnieje i ma relacje;
- **geometrię** — opis relacji i form zaistniałej struktury;
- **liczby** — zapis ilościowy relacji geometrycznych i wyników pomiaru;
- **sygnał** — fizyczne zaistnienie, stan lub zmianę rozpatrywaną jako przejaw struktury;
- **informację** — rozróżnialną zmianę/treść uzyskiwaną z następstwa stanów, nie osobną strukturę rzeczywistości.

Roboczy porządek wyprowadzania:
\[
\text{struktura}\;\longrightarrow\;\text{relacje geometryczne}
\;\longrightarrow\;\text{ruch i zmiana}
\;\longrightarrow\;\text{przejawy sygnałowe}
\;\longrightarrow\;\text{następstwo czasowe}
\;\longrightarrow\;\text{informacja}.
\]
Liczby są narzędziem opisu/pomiaru relacji i zmian; nie są ich źródłem.
Schemat wyraża porządek pojęciowy, nie twierdzenie, że każdy etap jest
osobnym zdarzeniem fizycznym lub że każda relacja musi być liczbowo
mierzalna.

## A0 — Pierwotność struktury

Rzeczywistość jest rozpatrywana jako istniejąca struktura relacji i
ograniczeń. Opis matematyczny nie tworzy tej struktury.

**Konsekwencja:** nie należy utożsamiać obiektu rzeczywistego z jego
współrzędnymi, próbkami, etykietą ani modelem.

## A1 — Pierwotność relacji geometrycznych względem opisu liczbowego

Geometria relacji zaistniałych elementów jest logicznie wcześniejsza
niż liczbowy zapis tych relacji. Punkt/zdarzenie staje się elementem
opisu geometrycznego przez relacje z innymi punktami/zdarzeniami;
pojedynczy punkt bez relacji nie wyznacza jeszcze odcinka ani drogi.

**Konsekwencja:** długość, krzywizna, kąt i droga są wielkościami
geometrycznymi; liczby przypisane tym wielkościom są ich reprezentacją
w określonym układzie i jednostkach.

## A2 — Sygnał w sensie nadrzędnym

Każde fizyczne zaistnienie, stan lub zmiana może być rozpatrywane jako
**przejaw sygnałowy** struktury, jeżeli określono:
1. stan/zdarzenie źródłowe;
2. cechę lub relację, która ulega zmianie albo jest przenoszona;
3. sposób, w jaki ten przejaw może oddziaływać na dalszy układ.

To jest szerokie, ontologiczno-modelowe znaczenie sygnału. Nie oznacza,
że każdy obiekt jest sygnałem w każdej analizie, że każdy sygnał jest
falą, ani że każdy odbiornik może go rozpoznać. Sygnał M/S
\(x:T\to\mathbb R^d\) pozostaje węższą, operacyjną reprezentacją
pomiarową.

## A3 — Zmiana jako nośnik różnicy

Dla dwóch stanów struktury \(q_a,q_b\) informacyjnie istotna może być
ich rozróżnialna różnica:
\[
\Delta q = q_b\ominus q_a.
\]
Symbol \(\ominus\) oznacza tu różnicę właściwą dla modelowanej
przestrzeni stanów; nie zakłada, że stany zawsze można odejmować
liczbowo.

Zmiana może powstać wskutek wewnętrznej dynamiki formy, oddziaływania
z inną formą albo obu mechanizmów jednocześnie. Źródło zmiany i jej
późniejszy odczyt są odrębnymi rolami, choć mogą występować w jednym
układzie.

## A4 — Czas jako relacja następstwa zmian

Na poziomie nadrzędnym czas jest rozpatrywany przez relację
wcześniej/później między zdarzeniami oraz przez geometryczne warunki
propagacji oddziaływań. Nie jest utożsamiany z samym zbiorem liczb
użytych do oznaczania próbek.

Chronoproces może używać uporządkowanego zbioru indeksów \(T\), ale
sam indeks \(T\) nie stanowi jeszcze fizycznej definicji czasu.

## A5 — Hipoteza geometryczno-fotonowa czasu

**Hipoteza robocza TIMDR:** różnica dróg związana z propagacją fotonu
może stanowić geometryczną podstawę operacyjnego wyznaczania różnicy
czasowej w określonym układzie odniesienia.

W prostym układzie, w którym porównywane drogi są mierzone w tym samym
układzie i foton porusza się w próżni:
\[
\Delta t = \frac{\Delta L}{c}.
\]
To równanie wiąże różnicę długości dróg z różnicą czasu przelotu w
określonych warunkach. Nie dowodzi, że każda definicja czasu jest po
prostu różnicą dróg ani że foton ma dodatni czas własny — w OTW/STR
czas własny wzdłuż idealnej trajektorii światła jest zerowy. Uogólnienie
tej hipotezy wymaga wskazania zdarzeń, układu odniesienia, geometrii
propagacji i procedury porównania.

## A6 — Informacja nie jest strukturą

Informacja nie jest dodatkowym obiektem geometrycznym ani strukturą
własną. W tym ujęciu jest treścią wynikającą z rozróżnialnej zmiany,
która zostaje zarejestrowana w następstwie procesu.

Zapis ogólny:
\[
I_{a\to b}=\mathcal D\big(R(q_a),R(q_b)\big),
\]
gdzie \(R\) oznacza stan/rejestrację procesu, a \(\mathcal D\)
relację rozróżnialności właściwą dla badanego układu. Nie narzuca to
uniwersalnej metryki informacji ani jednostki liczbowej.

Ważne rozróżnienie:
- **różnica fizyczna** może istnieć niezależnie od świadomego obserwatora;
- **rejestracja** oznacza, że następstwo procesu pozostawia rozróżnialny
  skutek w dalszym stanie układu;
- **odczyt** jest późniejszą interpretacją lub pomiarem tego skutku.

Czas nie jest tu świadomym odbiornikiem. „Czas rejestruje” jest skrótem
dla tego, że zmiana ma następstwo i może pozostawić fizyczny ślad w
kolejnych stanach. Jeśli ślad nie jest zachowany ani rozróżnialny,
nie wolno twierdzić, że informacja została skutecznie odtworzona.

## A7 — Zasada transmisji i przekształcenia

Jeżeli stan jednego układu oddziałuje na drugi, skutek może zostać
przeniesiony, przekształcony, wzmocniony, osłabiony lub utracony.
Informacja nie musi podróżować jako niezmienny przedmiot: może być
odtwarzana w kolejnych stanach fizycznych.

Nie wynika stąd automatycznie zachowanie informacji. Zachowanie,
utrata i odwracalność wymagają osobnych warunków dynamiki i modelu
kanału.

## A8 — Zasada operacyjnego zawężenia

Każda gałąź TIMDR jest określoną projekcją nadrzędnego procesu:
- **M/S**: mierzalne szeregi i operatory na danych sygnałowych;
- **G**: wybrane obiekty i operatory geometryczne;
- **K**: wybrane konfiguracje/modalności i ich relacje.

Gałęzie zachowują odrębne domeny matematyczne. Ich rozdzielenie
operacyjne nie oznacza, że w rzeczywistości są ontologicznie
niepowiązane. Most między gałęziami wymaga jawnego odwzorowania i
własnej walidacji; nie wolno utożsamiać samych nazw operatorów.

## A9 — Warunek uzyskania informacji

Nie każde zaistnienie daje informację dla każdego układu. Informacja
względem określonej procedury występuje wtedy, gdy:
1. istnieją co najmniej dwa możliwe stany/przebiegi;
2. różnią się w cesze istotnej dla tej procedury;
3. różnica pozostawia rozróżnialny skutek w następnym stanie lub
   rejestrze;
4. sposób rozróżnienia i ograniczenia pomiaru są jawne.

To nie ogranicza istnienia fizycznych różnic do obserwatora. Ogranicza
jedynie twierdzenie, że dana różnica została zarejestrowana lub
odczytana jako informacja.


## Uzupełnienie po sprawdzającym 8–9 (2026-12-22)

### A10 — Geometria jako organizacja relacji strukturalnych

Geometria TIMDR nie jest tworzona przez liczbowy opis ani nie musi być
z góry utożsamiana z gotową przestrzenią współrzędnych. Jest wyprowadzana
z tych relacji zaistniałej struktury, które określają geometryczną
organizację elementów, np. sąsiedztwo, połączenie, rozdzielenie,
zawieranie, ciągłość, porządek lub relacje metryczne.

Zmiana takich relacji może zmienić geometrię nawet wtedy, gdy zbiór
elementów i ich tożsamość pozostają niezmienione. Nie każda dowolna
relacja między elementami jest jednak relacją geometryczną; potrzebne
jest jawne wskazanie jej znaczenia i warunków, na których można
zbudować obiekt geometryczny.

Schematycznie, dla stałego zbioru elementów (V) i zmiennej rodziny
relacji geometrycznie istotnych (R_t):
\[
G_t=\Phi(V,R_t),
\]
gdzie \(\Phi\) jest regułą wyprowadzania geometrii, którą trzeba
zdefiniować dla konkretnej klasy struktur. Zapis nie zakłada, że
każda relacja automatycznie wyznacza metrykę ani że wynik musi być
euklidesowy.

Geometria może zatem:
- istnieć jako organizacja relacji, zanim zachodzi jej dalsza zmiana;
- zmieniać się wskutek zmiany relacji strukturalnych;
- ograniczać dopuszczalne dalsze zmiany i ruchy;
- być opisywana liczbowo dopiero po określeniu odpowiednich miar
  i procedur pomiarowych.

### U8 — Test zmiany geometrii przy stałych elementach

**Warunek testowy:** zbiór elementów i ich tożsamość pozostają stałe,
natomiast zmienia się co najmniej jedna relacja uznana wcześniej za
geometrycznie istotną.

\[
V_{t_1}=V_{t_2}=V,\qquad R_{t_1}\neq R_{t_2}.
\]

Jeżeli wyprowadzona geometria zależy od tej relacji, może zachodzić:
\[
\Phi(V,R_{t_1})\neq\Phi(V,R_{t_2}).
\]

**Próba 1 — geometria kombinatoryczna:** dla trzech stałych elementów
\(A,B,C\) zmiana relacji połączenia z \(A-B, B-C\) na
\(A-B, B-C, A-C\) zmienia graf relacji. Zmieniają się jego własności
kombinatoryczne, mimo że nie dodano ani nie usunięto elementów.
To jest przykład zmiany struktury relacyjnej, nie dowód zmiany
odległości fizycznych.

**Próba 2 — geometria metryczna:** przy stałym zbiorze punktów i
stałej relacji sąsiedztwa można zmienić przypisanie odległości między
nimi. Wtedy zmienia się geometria metryczna bez konieczności zmiany
tożsamości elementów. Sam przykład formalny nie rozstrzyga, jaki
mechanizm fizyczny powoduje taką zmianę.

**Próba 3 — relacja niegeometryczna:** zmiana etykiety, nazwy lub
zewnętrznego opisu elementu nie zmienia geometrii, jeśli nie zmienia
żadnej relacji geometrycznie istotnej. To kontrola negatywna: nie każda
zmiana relacji/opisu jest zmianą geometrii.

**Wynik U8:** zmiana geometrii bez zmiany zbioru elementów jest
matematycznie możliwa, jeśli zmieniają się relacje, z których dana
geometria jest konstruowana. Nie wynika stąd, że każda taka zmiana
jest ruchem w przestrzeni fizycznej.

### U9 — Rozróżnienie ruchu i rekonfiguracji strukturalnej

Ruch w geometrii już określonej oznacza zmianę położenia lub relacji
geometrycznych elementu względem przyjętej struktury odniesienia.
Rekonfiguracja strukturalna oznacza zmianę samych relacji, z których
geometria jest wyprowadzana.

Rekonfiguracja może więc zachodzić bez ruchu elementów w uprzednio
założonej przestrzeni zewnętrznej. Nazywanie jej ruchem wymagałoby
dodatkowej geometrii tła i nie może być przyjmowane automatycznie.

**Wniosek testu:** TIMDR nie powinien definiować każdej zmiany jako
ruchu w gotowej przestrzeni. Najpierw należy określić, czy zmiana
dotyczy elementów w geometrii, czy samej organizacji relacji
konstytuujących geometrię.


## U10 — Wyłanianie się geometrii z dynamiki oddziaływań

Sprawdzający 11 badał, czy organizacja geometryczna może powstać bez
założenia z góry stałej sieci sąsiedztwa. Wynik należy rozumieć
warunkowo: dynamika oddziaływań może wytwarzać i utrwalać relacje,
z których następnie wyprowadza się określone własności geometryczne.
Nie oznacza to, że dowolna dynamika automatycznie tworzy geometrię ani
że geometria powstaje z absolutnego braku struktury. Elementy, ich
stany i zdarzenia oddziaływania są już składnikami rozpatrywanej
rzeczywistości.

### A11 — Warunkowe wyłanianie geometrii przez organizację dynamiczną

Jeżeli proces oddziaływań między elementami struktury wytwarza
rozróżnialną i dostatecznie stabilną organizację relacji, to dla klasy
takich procesów można wyprowadzić geometrię odpowiadającą tej
organizacji.

Schemat:
\[
(V,\mathcal E_{\leq t})\xrightarrow{\;\Psi\;}R_t
\xrightarrow{\;\Phi\;}G_t,
\]
gdzie:
- \(V\) jest zbiorem rozpatrywanych elementów;
- \(\mathcal E_{\leq t}\) jest historią oddziaływań do chwili/etapu
  \(t\), bez zakładania uprzedniej stałej sieci sąsiedztwa;
- \(\Psi\) jest regułą wydobywania lub utrwalania relacji z historii
  oddziaływań;
- \(R_t\) jest relacyjną organizacją uzyskaną dla danego etapu;
- \(\Phi\) jest regułą wyprowadzania określonej geometrii;
- \(G_t\) jest geometrią wynikającą z tej organizacji.

Reguły \(\Psi\) i \(\Phi\) muszą być jawnie określone dla badanej
klasy struktur. Stabilność relacji wymaga wskazania kryterium, np.
odporności na zakłócenia, utrzymywania się przez określony zakres
procesu albo powtarzalności w niezależnych realizacjach. Nie wolno
utożsamiać samej częstości wystąpień z fizyczną trwałością bez
uzasadnienia.

A11 nie zakłada, że każda wyłoniona geometria jest metryczna,
ciągła, euklidesowa ani fizycznie przestrzenna. Każda z tych własności
wymaga osobnych warunków i testów.

### Próby i kontrole

**Próba 1 — powtarzalne oddziaływania.** Kolejne zdarzenia mogą
utrwalać powtarzalne relacje między elementami. Jeżeli przyjęta reguła
\(\Psi\) uznaje te relacje za stabilne, można z nich zbudować np.
graf relacji. Otrzymuje się geometrię kombinatoryczną, niekoniecznie
metrykę fizyczną.

**Próba 2 — oddziaływania zmienne i nietrwałe.** Jeżeli relacje
zmieniają się bez stabilnego wzorca, określona procedura może nie
wyznaczyć trwałej organizacji geometrycznej. Nie dowodzi to braku
jakiejkolwiek geometrii rzeczywistości; oznacza, że zastosowana reguła
wyprowadzania nie uzyskała stabilnego obiektu.

**Próba 3 — oddziaływanie jednakowe lub pełne.** Jeżeli każdy element
oddziałuje z każdym w nierozróżnialny sposób, powstaje relacja pełna,
ale sama taka relacja nie wyznacza jednoznacznie odległości, wymiaru
ani osadzenia przestrzennego.

**Próba 4 — rekonfiguracja bez przestrzeni tła.** Relacje mogą
powstawać lub zmieniać się bez opisywania elementów jako poruszających
się w uprzednio założonej przestrzeni. Jest to zmiana organizacji
konstytuującej wyprowadzaną geometrię, a nie automatycznie ruch w
zewnętrznej przestrzeni.

### Wynik U10

Geometria może być wyprowadzana z organizacji relacji wytworzonej
przez dynamikę oddziaływań. Jest to mechanizm warunkowy: wymaga
określenia elementów, historii zdarzeń, reguły identyfikacji relacji,
kryterium ich stabilności oraz reguły konstrukcji geometrii.

Test nie dowodzi, że fizyczna przestrzeń naszego świata powstała w ten
sposób. Nie rozstrzyga też, czy otrzymana geometria jest jednoznaczna.
To pozostaje przedmiotem następnego sprawdzającego.


## Konsekwencje dla istniejących dokumentów

1. Aksjomaty S, G i K pozostają aksjomatami domenowymi, a nie trzema
   konkurencyjnymi definicjami całej rzeczywistości.
2. Sygnał \(x:T\to\mathbb R^d\) z Aksjomatu S1 jest szczególnym
   przypadkiem reprezentacji sygnałowej, nie definicją każdego
   możliwego przejawu fizycznego.
3. Rozdział G od M/S w G6 należy czytać jako rozdział typów obiektów i
   operatorów w aktualnym formalizmie, nie jako zakaz nadrzędnego
   powiązania geometrycznych zaistnień z sygnałami.
4. Chronoproces \(\Xi=(T,x,\Gamma,\varphi)\) pozostaje istniejącym
   mostem formalnym trzech projekcji. Nie jest jeszcze pełną
   implementacją aksjomatów A0-A11 ani fizyczną teorią czasu.
5. Hipoteza A5 wymaga osobnego wyprowadzenia i testów; nie wolno
   przedstawiać jej jako już dowiedzionej definicji czasu.
6. Dotychczasowe wyniki empiryczne i statusy gałęzi nie ulegają zmianie
   przez samo przyjęcie tej warstwy nadrzędnej.

## Otwarte zadania formalne

- Zdefiniować klasę struktur \(\mathcal S\), relacje i dopuszczalne
  transformacje bez zakładania z góry współrzędnych liczbowych.
- Zdefiniować warunki, w których geometria jest wyprowadzana z relacji
  zdarzeń, a nie jedynie narzucona jako gotowa przestrzeń.
- Uściślić „rejestrację przez następstwo” jako relację stanów i pamięci
  fizycznej, bez traktowania czasu jako dosłownego urządzenia.
- Wyprowadzić szczególną postać A5 dla konkretnych układów fotonowych
  i porównać ją z relatywistyczną definicją czasu.
- Zbudować jawne odwzorowania z modelu nadrzędnego do M/S, G i K oraz
  sprawdzić, które dotychczasowe operatory są zachowane.
- Nie zmieniać operatorów ani wyników testów istniejących gałęzi bez
  osobnych testów regresyjnych i walidacji.


## Uzupełnienie po sprawdzających 1–7 (2026-12-22)

Poniższe ustalenia doprecyzowują A3–A7 i A9. Są wynikami analizy logicznej
przypadków granicznych, a nie osobnymi dowodami fizycznymi ani nowymi
aksjomatami empirycznie potwierdzonymi.

### U1 — Stan, różnica, zmiana i następstwo

Należy rozdzielić:
- stan struktury \(q\);
- różnicę między stanami \(\Delta(q_a,q_b)\), która sama nie przesądza
  jeszcze o kierunku czasowym;
- zmianę, czyli przejście między stanami powiązane z następstwem zdarzeń;
- rejestrację, czyli fizyczny skutek przejścia zachowany w określonym
  układzie.

Schematycznie:
\[
q_a\xrightarrow{\chi}q_b,\qquad e_a\prec e_b.
\]
Nie należy zakładać, że różnica, zmiana, rejestracja i odczyt są tym samym
zdarzeniem lub pojęciem.

### U2 — Rejestracja, zachowanie śladu i odczyt są odrębne

Fizyczna rejestracja może nastąpić bez jednoczesnego odczytu. Ślad może
być zachowany przez pewien przedział procesu, a odczyt może nastąpić
później. Odczyt nie tworzy wstecznie pierwotnego zdarzenia ani jego
śladu.

Brak trwałego śladu w jednym badanym układzie nie dowodzi, że zmiana
nie zaszła. Może natomiast oznaczać, że z tego układu nie da się jej
później odtworzyć. Ślad może być zachowany w innym elemencie układu lub
otoczenia; nie wymaga świadomego ani zewnętrznego obserwatora.

### U3 — Zachowanie rozróżnialności przy transformacji

Niech \(F\) będzie fizycznym przekształceniem nośnika/śladu. Zachowanie
konkretnej różnicy wymaga, aby rozróżnienie istotne przed transformacją
pozostało rozróżnialne po niej:
\[
r_a\not\sim_{\mathcal O}r_b
\quad\Rightarrow\quad
F(r_a)\not\sim_{\mathcal O'}F(r_b).
\]
Procedury \(\mathcal O\) i \(\mathcal O'\) mogą być różne, jeżeli
zmienił się sposób odczytu. Transformacja może zachować, częściowo
zatrzeć albo całkowicie zatrzeć określone rozróżnienia. Nie wolno
zakładać automatycznej ani całkowitej konserwacji informacji.

### U4 — Przekazywanie pośrednie i nowe lokalne różnice

Łańcuch oddziaływań
\[
A\rightarrow B\rightarrow C\rightarrow D
\]
może przekazać rozróżnienie pochodzące ze źródła A bez bezpośredniego
oddziaływania A z D. Warunkiem jest zachowanie rozróżnialności na
kolejnych etapach względem określonego odczytu. Każde oddziaływanie
może równocześnie wywołać nowe lokalne zmiany. Należy więc rozdzielać
pochodzenie rozróżnienia, jego kolejne fizyczne realizacje i lokalne
skutki transmisji.

### U5 — Czas, propagacja i porządek zdarzeń

Lokalny indeks próbek nie jest pełną definicją czasu fizycznego.
W opisie wielu układów trzeba odróżniać lokalne uporządkowanie zdarzeń,
mierzone odstępy czasu, geometrię propagacji oraz relację przyczynową.
Relacja przyczynowa jest co do zasady porządkiem częściowym: nie musi
ustalać kolejności każdej pary zdarzeń. Nie wolno jednak odwracać
następstwa przyczynowego. Różne czasy rejestracji tego samego źródłowego
zdarzenia mogą wynikać z różnych dróg propagacji.

Dla porównania dróg w tym samym układzie odniesienia i propagacji
w próżni obowiązuje szczególny przypadek:
\[
\Delta t=\frac{\Delta L}{c}.
\]
Nie jest to uniwersalna definicja czasu ani dowód, że czas jest wyłącznie
drogą fotonu.

### U6 — Sprawdzian historii o identycznym stanie końcowym

Rozważmy dwa przebiegi:
\[
H_1:q_0\rightarrow q_1\rightarrow q_f,
\qquad
H_2:q_0\rightarrow q_f.
\]
Jeżeli po zakończeniu oba przebiegi mają identyczny stan końcowy
rozpatrywanego układu, a żaden inny fizyczny element nie zachował śladu
różnicy, to z samego stanu końcowego nie da się odtworzyć, który
przebieg zaszedł. Historia procesu nie jest automatycznie zakodowana
w samym upływie czasu.

Jeżeli jednak w otoczeniu, innym układzie lub nośniku pozostał
rozróżnialny ślad, przebiegi mogą nadal być odróżnialne jako całość.
Dlatego test musi określać granice badanego układu: „brak śladu” w
jednym podukładzie nie oznacza braku śladu w całej rzeczywistości.

**Wynik sprawdzającego 7:** sam fakt, że dwa procesy zaszły w różnej
historii czasowej, nie gwarantuje zachowania informacji o tej różnicy.
Czasowe następstwo porządkuje zdarzenia, ale nie jest samo przez się
pamięcią fizyczną. Zachowanie historii wymaga fizycznego śladu lub
innego stanu, który zachowuje rozróżnienie.

### U7 — Status pojęcia informacji

Na potrzeby dalszej formalizacji należy jawnie wskazywać, o którym
poziomie mowa:
1. **różnica fizyczna** — rozróżnienie między stanami rzeczywistości;
2. **rejestracja fizyczna** — powstanie skutku/śladu tej różnicy;
3. **zachowana rozróżnialność** — ślad nadal pozwala odróżnić rozważane
   przebiegi;
4. **informacja dostępna względem procedury** — rozróżnienie może
   zostać wykazane przez określoną procedurę odczytu;
5. **odczyt/interpretacja** — faktyczne zastosowanie procedury.

Nie należy utożsamiać tych poziomów. W szczególności nie należy
twierdzić, że każda zmiana automatycznie daje informację możliwą do
odczytania, ani że informacja wymaga świadomego odbiorcy.

### Otwarte pytanie ontologiczne

Dotychczasowe testy nie rozstrzygają jeszcze w pełni, czy w nadrzędnym
języku TIMDR określenie „czas rejestruje zmianę” ma oznaczać wyłącznie
porządek następstwa, czy również głębszy mechanizm fizyczny, w którym
następstwo zmian jest utrwalane przez relacje i oddziaływania struktury.
Nie należy rozstrzygać tej kwestii samą definicją. Wymaga ona osobnego
wyprowadzenia i testu fizycznego.

## Konkluzja

W nadrzędnym ujęciu TIMDR rzeczywistość ma strukturę; geometria opisuje
relacje tej struktury; liczby opisują wielkości geometryczne; sygnał
jest fizycznym przejawem zaistnienia lub zmiany; czas porządkuje
następstwo i może być badany przez geometrię propagacji; informacja
jest rozróżnialną zmianą zarejestrowaną w następstwie procesu. Informacja
nie otrzymuje własnej struktury — strukturę ma rzeczywistość, a
informacja jest treścią, którą jej zmiany udostępniają.


## Uzupełnienie po sprawdzających 13–14 (2026-12-22)

### U11 — Minimalne warunki wyznaczenia określonej geometrii

Nie istnieje jeden, niezależny od celu zestaw właściwości struktury,
który wymusza każdą geometrię. Minimalność jest zawsze względna wobec
klasy geometrii, którą chcemy wyprowadzić, oraz wobec przyjętej
równoważności modeli.

Należy rozdzielić co najmniej następujące poziomy:

1. **Geometria kombinatoryczna:** elementy oraz jawnie określona
   relacja incydencji, sąsiedztwa lub połączenia mogą wyznaczyć graf,
   hipergraf albo kompleks. Nie wyznaczają przez to automatycznie
   długości fizycznych.
2. **Topologia:** potrzebna jest struktura sąsiedztw lub rodzina
   zbiorów otwartych spełniająca aksjomaty topologii. Samo
   sąsiedztwo w dowolnym grafie nie daje automatycznie topologii
   przestrzeni fizycznej.
3. **Geometria metryczna:** potrzebna jest relacja odległości
   spełniająca warunki metryki albo konstrukcja, która taką metrykę
   wyprowadza, np. długości krawędzi i reguła najkrótszej drogi.
4. **Geometria różniczkowa lub euklidesowa:** wymaga dalszej struktury
   i warunków regularności, wymiaru, lokalności oraz odpowiednich
   relacji metrycznych/afinicznych. Nie wynika z samego grafu.
5. **Geometria fizyczna:** wymaga wskazania, jak relacje struktury
   odpowiadają rzeczywistym procesom i jak to powiązanie jest
   sprawdzane pomiarowo.

Przykład kontrolny: ten sam graf łańcuchowy może otrzymać różne
dodatnie długości krawędzi. Zachowuje wtedy tę samą organizację
kombinatoryczną, ale ma różne metryki ścieżkowe. Z kolei sama zmiana
nazw elementów bez zmiany relacji nie zmienia geometrii.

Warunek jednoznaczności można zapisać warunkowo. Dla klasy struktur
\(\mathcal C\), zestawu warunków \(A\) i klasy geometrii
\(\mathcal G\), struktura wymusza geometrię \(G_0\), jeżeli
każda geometria zgodna z tymi warunkami jest równoważna \(G_0\):
\[
\forall G\in\mathcal G:\quad A(R)\Rightarrow G\cong G_0.
\]
Równoważność \(\cong\) musi być określona dla danego celu
(np. izometria, izomorfizm topologiczny lub izomorfizm
kombinatoryczny). Nie wolno utożsamiać jednoznaczności geometrii
z jednoznacznością jej współrzędnego przedstawienia.

**Wynik U11:** struktura może wymuszać konkretną geometrię, ale tylko
wtedy, gdy jej relacje i ograniczenia są wystarczająco bogate względem
jawnie określonej klasy geometrii. Nie ma uniwersalnego minimum
niezależnego od tej klasy.

### A12 — Warunkowe wyprowadzanie geometrii z propagacji

Jeżeli oddziaływania propagują się według określonego prawa, a
obserwowane czasy przejścia i relacje między zdarzeniami są dostępne
w dostatecznie bogatym i kontrolowanym zbiorze pomiarów, to dane
propagacyjne mogą wyznaczać lub ograniczać geometrię relacji, w
których zachodzi propagacja.

To nie jest twierdzenie, że pojedynczy czas przelotu sam w sobie
wyznacza przestrzeń. Jest to zasada warunkowa dla odwrotnego problemu
geometrycznego: z obserwowanych skutków propagacji próbujemy
zrekonstruować strukturę geometryczną, która te skutki dopuszcza.

Dla znanego prawa propagacji o lokalnej prędkości \(v\), czas
przejścia wzdłuż drogi \(\gamma\) można zapisać schematycznie:
\[
T(\gamma)=\int_\gamma \frac{ds}{v}.
\]
W szczególnym przypadku izotropowego ośrodka optycznego o współczynniku
załamania \(n(x)\):
\[
T(\gamma)=\frac{1}{c}\int_\gamma n(x)\,ds.
\]
W takim modelu pomiar czasu wiąże się bezpośrednio z długością
optyczną drogi. Jeżeli ośrodek jest jednorodny i prędkość znana,
czas przelotu daje długość drogi w tym modelu. Jeżeli prędkość,
współczynnik ośrodka lub anizotropia są nieznane, sam pomiar czasu
nie rozdziela jednoznacznie geometrii od właściwości ośrodka.

W bardziej ogólnym opisie prawo propagacji może wyznaczać metrykę
optyczną, akustyczną albo inną metrykę efektywną. Nie wolno bez
dodatkowego dowodu utożsamiać takiej metryki z pełną geometrią
przestrzeni ani z geometrią wszystkich oddziaływań.

#### Warunki identyfikowalności

Aby z danych propagacyjnych wnioskować o geometrii, należy określić:

1. **Zdarzenia źródłowe i odbiorcze** oraz sposób ich identyfikacji.
2. **Zegar i synchronizację:** dla pomiaru jednokierunkowego trzeba
   kontrolować synchronizację zegarów lub znać równoważną procedurę
   porównania. Pomiar obiegu tam i z powrotem ma inne założenia.
3. **Prawo propagacji:** prędkość, zależność od położenia, kierunku,
   częstotliwości i stanu ośrodka, o ile są istotne.
4. **Dostateczne pokrycie relacji:** wiele źródeł, odbiorników i
   kierunków lub dróg propagacji. Pojedyncza para zdarzeń daje
   ograniczenie, a nie pełną rekonstrukcję.
5. **Kontrolę dróg alternatywnych:** wielodrogowość, odbicia,
   załamania, rozpraszanie i wybór pierwszego nadejścia mogą zmieniać
   interpretację danych.
6. **Warunki jednoznaczności:** trzeba wskazać klasę dopuszczalnych
   geometrii i ośrodków oraz wykazać, że różne modele nie generują
   tych samych danych pomiarowych, poza dopuszczoną równoważnością.
7. **Stabilność:** małe błędy czasów pomiaru nie powinny powodować
   niekontrolowanie dużych zmian zrekonstruowanej geometrii.

#### Próby i kontrole

**Próba 1 — znana prędkość w jednorodnym ośrodku.** Dla znanej
prędkości i kontrolowanej drogi zależność czasu od długości pozwala
wyznaczyć długość w przyjętym modelu propagacji. To potwierdza
możliwość pomiaru geometrycznego, ale nie dowodzi, że geometria
została wyprowadzona bez założeń: prawo prędkości i model drogi
zostały już określone.

**Próba 2 — nieznany ośrodek.** Ten sam czas przejścia może wynikać
z krótszej drogi przy mniejszej prędkości albo dłuższej drogi przy
większej prędkości. Bez dodatkowych danych geometria i właściwości
ośrodka są nierozdzielone. To kontrola negatywna dla naiwnej
rekonstrukcji z pojedynczego czasu.

**Próba 3 — wiele dróg i wiele par źródło–odbiornik.** Zbiór czasów
przejścia może ograniczyć lub, przy odpowiednich założeniach,
jednoznacznie wyznaczyć metrykę. W matematyce istnieją takie
zagadnienia odwrotne, m.in. tomografia czasów przejścia i problem
sztywności brzegowej. Wyniki jednoznaczności zależą jednak od
założeń o klasie metryki, obszarze, dostępnych danych i geometrii
brzegu; nie są uniwersalną gwarancją dla dowolnego ośrodka.

**Próba 4 — kontrola współrzędnych.** Rekonstrukcję należy uznawać
za tę samą geometrię, jeżeli modele różnią się wyłącznie
przedstawieniem współrzędnym i zachowują odpowiednią strukturę
metryczną. Sama zmiana współrzędnych nie jest zmianą geometrii.

**Próba 5 — kontrola Chronoprocesu.** Obecny
\(\Xi=(T,x,\Gamma,\varphi)\) używa \(T\) jako uporządkowanego
indeksu próbek. Nie zawiera jeszcze jawnych danych źródło–odbiornik,
modelu drogi propagacji ani operatora rekonstrukcji metryki.
Dlatego nie można twierdzić, że istniejący Chronoproces wykonał już
rekonstrukcję geometrii z czasów propagacji. Do takiego testu trzeba
zaprojektować osobny protokół lub rozszerzenie z zachowaniem
dotychczasowych typów i rozdzielenia gałęzi.

#### Wynik sprawdzającego 14

Geometria może być wyznaczana lub ograniczana przez relacje
propagacyjne, a w określonych klasach problemów nawet rekonstruowana
z danych czasów przejścia. Nie jest to jednak wyprowadzenie
z samych liczb czasu bez założeń. Dane są skutkiem współdziałania
geometrii, prawa propagacji, ośrodka i procedury pomiarowej.

Dla TIMDR najważniejszy wniosek brzmi: **propagacja może być
źródłem ograniczeń geometrycznych, a nie tylko pomiarem wcześniej
założonej geometrii**, pod warunkiem że prawo propagacji i warunki
identyfikowalności są jawne i poddane testom.

### Podstawa matematyczna i empiryczna

- Gunther Uhlmann, [Inverse problems: seeing the unseen](https://link.springer.com/article/10.1007/s13373-014-0051-9), *Bulletin of Mathematical Sciences* (2014) — przegląd tomografii czasów przejścia i problemu sztywności brzegowej.
- Institute for Mathematics and its Applications, University of Minnesota, [Travel Time Tomography](https://cse.umn.edu/ima/travel-time-tomography) — opis rekonstrukcji metryki i prędkości propagacji z danych brzegowych.
- Joonas Ilmavirta i in., [Lipschitz Stability of Travel Time Data](https://link.springer.com/article/10.1007/s12220-025-02084-3), *Journal of Geometric Analysis* (2025) — wynik stabilnej rekonstrukcji określonych przestrzeni długościowych z danych czasów przejścia przy sprecyzowanych założeniach.

**Granica wyniku:** powyższe prace potwierdzają istnienie i matematyczną wykonalność określonych rekonstrukcji odwrotnych. Nie dowodzą aksjomatów TIMDR, nie potwierdzają hipotezy A5 w jej najszerszej postaci i nie oznaczają, że przeprowadzono już eksperyment na danych TIMDR.

