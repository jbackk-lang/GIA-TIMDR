# Axioms G — TIMDR-Geometry: aksjomaty gałęzi geometrycznej

**EN:** Formal axioms for the geometric domain of TIMDR — the triangle
model, surfaces, normals, and surface-twist. Its mathematical objects
and operators are distinct from the signal-domain and modal-domain
objects; this formal separation does not assert ontological isolation.
**PL:** Gałąź G formalizuje domenę geometryczną TIMDR — model trójkąta,
powierzchnie, normalne i skręt powierzchniowy. Jej obiekty i operatory
są matematycznie odrębne od obiektów gałęzi sygnałowej i modalnej;
to rozdzielenie formalne nie oznacza ontologicznej izolacji. Nadrzędne
powiązanie określa A0-A9 w
[Axioms_0_Primary_Structure_Signal_Information.md](./Axioms_0_Primary_Structure_Signal_Information.md).

Status całej gałęzi pozostaje **koncepcyjny** (G7): nie oznacza to braku
implementacji poszczególnych operatorów. G1-G3 definiują obiekty i
podstawowe wielkości; G8-G9 formalizują analitycznie operator skrętu
powierzchniowego i jego związek z operatorem Weingartena, a
`TIMDR-Geometry-Formalism/timdr_geometry/weingarten.py` implementuje
dyskretny operator kształtu i porównanie \(T_S\) empirycznego z
przewidywanym na syntetycznych siatkach płaszczyzny, sfery i walca.
G10 formalizuje parametr obwiedni \((P,Q)\), a
`TIMDR-Geometry-Formalism/timdr_geometry/envelope.py` implementuje
konstrukcję i numeryczne kontrole na jawnie zadanych trójkątach
syntetycznych. Oba zestawy testów geometrii przeszły w GitHub Actions
w kroku `Test Geometry formalism` dla commitu `582d7380`.
To potwierdza testy implementacji w ich zadanym zakresie, nie walidację
empiryczną na rzeczywistych pomiarach ani pełne domknięcie teorii.
Operator G-Rezonans z G5 jest odrębną implementacją dotyczącą
sprzężonej krzywej węzłowej; jego ograniczony zakres walidacji opisuje
G5f.

---

## Aksjomat G1 — Przestrzeń i obiekty podstawowe

Istnieje trójwymiarowa przestrzeń euklidesowa \(\mathbb{R}^3\) oraz
klasa dopuszczalnych powierzchni \(S \subset \mathbb{R}^3\), takich że:

- **(G1a)** Każda powierzchnia \(S\) jest lokalnie homeomorficzna z
  dyskiem (dwuwymiarowa, bez osobliwości topologicznych w lokalnej
  skali).
- **(G1b)** Na każdej powierzchni \(S\) istnieje dobrze określone pole
  normalnych \(n: S \to \mathbb{S}^2\) prawie wszędzie (z wyjątkiem
  zbioru miary zero).

---

## Aksjomat G2 — Trójkąt jako minimalna jednostka asymetrii

Istnieje wyróżniony obiekt \( \Delta = (A,B,C) \), trójkąt w
\(\mathbb{R}^3\), taki że:

- **(G2a)** Trójkąt równoboczny \(\Delta_{\text{eq}}\) reprezentuje
  stan idealnej symetrii: \(|AB| = |BC| = |CA|\).
- **(G2b)** Każde odejście od równoboczności (różnoboczność lub
  równoramienność) definiuje **asymetrię geometryczną** jako pierwotne
  źródło różnicy w gałęzi G.
- **(G2c)** Asymetria trójkąta jest minimalnym, nieredukowalnym
  źródłem skrętu w gałęzi geometrycznej.

---

## Aksjomat G3 — Skręt powierzchniowy jako lokalna zmiana orientacji

Dla powierzchni \(S\) z polem normalnych \(n(p)\) definiujemy
**lokalny skręt powierzchniowy** w punkcie \(p\), dla dopuszczalnego
przesunięcia \(\Delta p\), jako:

\[
T_S(p,\Delta p) = \|n(p+\Delta p) - n(p)\|
\]

gdzie \(\Delta p\) jest lokalnym przesunięciem wzdłuż powierzchni.
Wartość zależy zarówno od punktu, jak i od wybranego przesunięcia.

- **(G3a)** Skręt \(T_S(p, \Delta p)\) jest dobrze określony prawie wszędzie na
  \(S\).
- **(G3b)** \(T_S(p, \Delta p) = 0\) oznacza lokalny brak zmiany orientacji
  (brak skrętu).
- **(G3c)** Dodatnie wartości \(T_S(p, \Delta p) > 0\) oznaczają lokalną zmianę
  orientacji powierzchni (skręt).
- **(G3d)** Skręt powierzchniowy jest własnością pola normalnych, nie
  torsji krzywej — gałąź G nie utożsamia \(T_S\) z \(\tau\) krzywej 1D.

---

## Aksjomat G4 — Krzywizna i operator kształtu (Weingarten)

Istnieje dyskretny odpowiednik operatora kształtu (Weingarten) \(W_S\)
dla powierzchni \(S\), taki że:

- **(G4a)** \(W_S\) jest operatorem kształtu wyznaczanym przez
  różniczkowanie pola normalnych \(n(p)\); w punkcie \(p\) działa
  na wektorach stycznych \(v\in T_pS\) i opisuje lokalną krzywiznę
  powierzchni.
- **(G4b)** Skręt powierzchniowy \(T_S(p,\Delta p)\) jest
  asymptotycznie wyznaczany przez lokalny operator kształtu: istnieje
  funkcja \(F\) taka, że
  \(T_S(p,\Delta p)=F(W_S(p),\Delta p)+O(\|\Delta p\|^2)\)
  w zakresie regularności i małych przesunięć określonym w G9.
- **(G4c)** W gałęzi G krzywizna (poprzez \(W_S\)) jest pierwotna
  względem skrętu — skręt jest pochodną miarą zmiany orientacji, nie
  niezależnym obiektem.

*(G4 wyznacza kierunek, a nie kompletną implementację. G8-G9 podają
analityczną postać \(F\); jej numeryczna realizacja znajduje się w
`TIMDR-Geometry-Formalism/timdr_geometry/weingarten.py` i jest
sprawdzana na syntetycznych siatkach o znanej geometrii. Otwarte
pozostają formalny zakres klasy dopuszczalnych powierzchni oraz
walidacja empiryczna i niezależna — patrz G7.)*

---

## Aksjomat G8 — \(T_S\) jako formalny operator: domena, przeciwdziedzina, ciągłość, stabilność

Aksjomat G3 podaje wzór na \(T_S(p,\Delta p)\); ten aksjomat formalizuje go jako
właściwy operator matematyczny, nie tylko wyrażenie.

- **(G8a) Domena.** \(T_S\) jest funkcją częściową
  \(T_S: S \times \mathbb{R}^3 \rightharpoonup \mathbb{R}_{\geq 0}\),
  określoną w punktach \((p, \Delta p)\) takich że \(p \in S\),
  \(p + \Delta p \in S\), oraz \(n\) jest określone w obu punktach (co,
  z G1b, wyklucza jedynie zbiór miary zero) — zgodnie z G3a.
- **(G8b) Przeciwdziedzina jest ograniczona.** Ponieważ
  \(n(p), n(p+\Delta p) \in \mathbb{S}^2\) (wektory jednostkowe), z
  nierówności trójkąta na sferze jednostkowej wynika
  \(T_S(p, \Delta p) \in [0, 2]\) dla każdego dopuszczalnego \((p,\Delta p)\) —
  \(T_S\) nie tylko jest nieujemny (G3c), ale ma jawnie skończony,
  uniwersalny (niezależny od \(S\)) zakres.
- **(G8c) Ciągłość w granicy \(\Delta p \to 0\).** Jeśli pole
  normalnych \(n\) jest różniczkowalne w \(p\), to
  \(\lim_{\Delta p \to 0} T_S(p,\Delta p)=0\). Jest to dodatkowe
  założenie regularności: samo G1b (istnienie normalnej prawie wszędzie)
  nie gwarantuje różniczkowalności pola normalnych. G9 podaje
  asymptotyczny wyraz pierwszego rzędu. Ponieważ \(T_S\) zawiera normę,
  na ogół nie jest różniczkowalny w \(\Delta p=0\); twierdzimy tu
  ciągłość i rozwinięcie asymptotyczne, nie różniczkowalność w zerze.
- **(G8d) Stabilność (ograniczenie Lipschitza).** W punktach, gdzie
  krzywizna główna powierzchni jest ograniczona przez
  \(\kappa_{\max}(p) = \max(|\kappa_1(p)|, |\kappa_2(p)|)\) (G9),
  zachodzi \(T_S(p,\Delta p) \leq \kappa_{\max}(p)\cdot\|\Delta p\| +
  O(\|\Delta p\|^2)\) — \(T_S\) jest lokalnie Lipschitzowski w
  \(\Delta p\) ze stałą daną przez lokalną krzywiznę, nie dowolnie
  wrażliwy na wybór kroku dyskretyzacji. To czyni \(T_S\) właściwym
  kandydatem na operator numeryczny (na siatce), pod warunkiem że krok
  siatki jest mały względem \(1/\kappa_{\max}\) — warunek jawnie
  sprawdzalny, nie założony milcząco.

*(G8b-G8d są twierdzeniami wynikającymi z G1 + G3 + G9, nie nowymi
założeniami — dowody: G8b z nierówności trójkąta na \(\mathbb{S}^2\)
(elementarne); G8c-G8d z rozwinięcia Taylora pola normalnych, patrz
G9.)*

---

## Aksjomat G9 — Dyskretny operator Weingartena i jawna postać \(F\)

Ten aksjomat podaje jawną definicję \(W_S\) i funkcji \(F\) z G4b —
domykając kierunek wyznaczony przez G4, w zakresie opisanym w
zastrzeżeniu na końcu.

- **(G9a) Operator kształtu (Weingarten) w wersji różniczkowej.** Dla
  \(p \in S\) z płaszczyzną styczną \(T_pS\), klasyczny operator
  kształtu \(S_p: T_pS \to T_pS\) jest zdefiniowany jako
  \(S_p(v) = -D_v n(p)\) — ujemna pochodna kierunkowa pola normalnych
  wzdłuż \(v\). To jest standardowy obiekt geometrii różniczkowej
  (mapa Weingartena), nie nowa konstrukcja TIMDR: jego wartości własne
  są krzywiznami głównymi \(\kappa_1(p), \kappa_2(p)\), ślad daje
  krzywiznę średnią \(H=(\kappa_1+\kappa_2)/2\), wyznacznik daje
  krzywiznę Gaussa \(K=\kappa_1\kappa_2\).
- **(G9b) Dyskretna aproksymacja na siatce.** Dla powierzchni
  reprezentowanej jako siatka (wierzchołki/krawędzie/normalne
  wierzchołkowe lub facetowe), dyskretny operator kształtu w punkcie
  \(p\) wzdłuż krawędzi \(\Delta p\) jest aproksymowany różnicą
  skończoną, rzutowaną na płaszczyznę styczną:
  \[
  S_p^{\text{dysk}}(\Pi_{T_pS}\Delta p) \approx
  -\Pi_{T_pS}\!\left[n(p+\Delta p) - n(p)\right].
  \]
  Równoważnie, dla jednostkowego kierunku stycznego
  \(\hat v=\Pi_{T_pS}\Delta p/\|\Pi_{T_pS}\Delta p\|\):
  \[
  S_p^{\text{dysk}}(\hat v) \approx
  -\frac{\Pi_{T_pS}[n(p+\Delta p)-n(p)]}
  {\|\Pi_{T_pS}\Delta p\|}.
  \]
  Znak minus wynika z konwencji G9a, \(S_p=-D_v n\); w pierwszej
  postaci operator działa na wektor przesunięcia, więc po prawej
  stronie nie dzielimy przez jego długość. To odpowiada implementacji
  MNK w `timdr_geometry/weingarten.py`, która dopasowuje różnice
  normalnych do rzutów stycznych przesunięć, a następnie neguje
  dopasowaną macierz. Jest to standardowa konstrukcja różnic
  skończonych dla operatora Weingartena na siatkach, nie coś
  specyficznego dla TIMDR.
- **(G9c) Jawna postać \(F\) domykająca G4b.** Z rozwinięcia Taylora
  pola normalnych do pierwszego rzędu:
  \[
  T_S(p, \Delta p) = \|n(p+\Delta p) - n(p)\| =
  \|v\| \cdot \|S_p(\hat v)\| + O(\|\Delta p\|^2),
  \qquad
  v=\Pi_{T_pS}\Delta p,\quad \hat v=v/\|v\|.
  \]
  Wektor \(v\) jest styczną składową przesunięcia; wzór dotyczy
  \(v\ne0\) i małych przesunięć po regularnej powierzchni. To definiuje
  \(F\) z G4b jawnie:
  \[
  F(W_S)(p,\Delta p) := \|v\| \cdot \|S_p(\hat v)\|,
  \qquad v=\Pi_{T_pS}\Delta p.
  \]
  Ponieważ \(\|v\|\leq\|\Delta p\|\), G9d daje ograniczenie przez
  \(\kappa_{\max}\|\Delta p\|\) z błędem drugiego rzędu.
- **(G9d) Ograniczenie przez krzywizny główne.** Ponieważ
  \(\|S_p(v)\| \leq \kappa_{\max}(p)\) dla jednostkowego \(v\) (z
  definicji wartości własnych), zachodzi
  \(T_S(p, \Delta p) \leq \kappa_{\max}(p)\cdot\|\Delta p\| + O(\|\Delta p\|^2)\)
  — dokładnie ograniczenie użyte w G8d.

*(**Zastrzeżenie o zakresie domknięcia.** G9a-G9d mają wyprowadzenie
analityczne, a dyskretny operator został zaimplementowany w
`TIMDR-Geometry-Formalism/timdr_geometry/weingarten.py`. Testy
numeryczne obejmują syntetyczne siatki płaszczyzny, sfery i walca oraz
zbieżność przy zagęszczaniu siatki; zestaw geometrii przeszedł w CI
(`Test Geometry formalism`, commit `582d7380`). Nie jest to jeszcze
walidacja empiryczna na niezależnych, rzeczywistych danych geometrycznych.
Formalna przestrzeń powierzchni, walidacja empiryczna i niezależna
pozostają otwarte zgodnie z G7.)*

---

## Aksjomat G10 — Parametr redukcji/rozwinięcia obwiedni \((P,Q)\)

Ten aksjomat formalizuje inny obiekt niż G3-G9: nie krzywiznę
**powierzchni** \(S\) (operator Weingartena \(W_S\), wartości własne
\(\kappa_1,\kappa_2\)), tylko krzywiznę **krzywej** — obwiedni
zbudowanej na trójkącie \(\Delta=(A,B,C)\) z G2. To rozróżnienie jest
takiej samej natury, co G3d/G6c (to samo słowo "krzywizna", inny obiekt
matematyczny) i musi być utrzymane: \(\kappa\) tutaj jest skalarną
krzywizną krzywej 1D, nie wartością własną \(W_S\).

- **(G10a) Konstrukcja: obwiednia zaokrąglona \(\partial_R(\Delta)\).**
  Dla trójkąta \(\Delta=(A,B,C)\) o kątach wewnętrznych
  \(\theta_1,\theta_2,\theta_3\) (\(\theta_1+\theta_2+\theta_3=\pi\)) i
  promieniu zaokrąglenia \(R \geq 0\), \(\partial_R(\Delta)\) jest
  standardową konstrukcją zaokrąglonego wielokąta (jak w CAD/geometrii
  obliczeniowej, nie nowość TIMDR): każdy wierzchołek zastąpiony łukiem
  stycznym do obu sąsiednich boków, promienia \(R\), boki skrócone o
  odcinki styczne \(t_i = R\cot(\theta_i/2)\) na każdym końcu.
  Konstrukcja jest dobrze określona (łuki się nie przecinają) dla
  \(R \in [0, R_{\max}(\Delta))\), gdzie
  \(R_{\max}(\Delta) = \min_{\{i,j\}} \dfrac{a_{ij}}{\cot(\theta_i/2)+\cot(\theta_j/2)}\)
  (minimum po trzech bokach \(a_{ij}\) — bok nie może zostać skrócony
  do długości ujemnej).

- **(G10b) Rozkład L0/Lk i parametr \((P,Q)\).** Obwiednia
  \(\partial_R(\Delta)\) rozkłada się jednoznacznie na część prostą
  (krzywizna \(\kappa=0\)) o łącznej długości \(L_0(R)\) i część
  łukową (krzywizna stała \(\kappa=1/R\)) o łącznej długości
  \(L_k(R)\), \(L(R)=L_0(R)+L_k(R)\). Definiujemy
  \[
  P(R) = \frac{L_0(R)}{L(R)}, \qquad Q(R) = \frac{L_k(R)}{L(R)} = 1-P(R).
  \]
  \(P\) mierzy udział części zredukowanej (rozwijalnej, płaskiej —
  "2D-jak"), \(Q\) udział części rozwiniętej (krzywoliniowej — o
  nieznikającej krzywiźnie).

- **(G10c) Jawna postać liniowa.** Z twierdzenia o sumie kątów
  zewnętrznych dowolnego wypukłego wielokąta (\(=2\pi\), fakt
  standardowy) wynika \(L_k(R) = 2\pi R\) **dokładnie**, niezależnie od
  kształtu \(\Delta\). Z G10a, \(L_0(R) = P_0 - 2Rc(\Delta)\), gdzie
  \(P_0\) jest obwodem \(\Delta\) i \(c(\Delta)=\sum_{i=1}^3\cot(\theta_i/2)\).
  Obie funkcje są więc afiniczne w \(R\); w szczególności
  \(L(R) = P_0 + 2R(\pi - c(\Delta))\).

- **(G10d) Monotoniczność i odwracalność (kierunek "i odwrotnie").**
  Ponieważ \(\cot(x/2)\) jest wypukła na \((0,\pi)\), z nierówności
  Jensena \(c(\Delta) \geq 3\sqrt3 > \pi\) dla każdego trójkąta (równość
  tylko dla \(\Delta_{\text{eq}}\), G2a) — więc \(L(R)\) jest ściśle
  malejąca. Bezpośredni rachunek (regułą ilorazu) daje
  \(dP/dR = -2(c(\Delta)L_k(R)+\pi L_0(R))/L(R)^2 < 0\) na całej
  dziedzinie \([0,R_{\max}(\Delta))\) poza punktem zerowym — \(P(R)\)
  jest więc **ściśle monotoniczna**, zatem odwracalna. To daje DWA
  kierunki przekształcenia, oba jawnie zdefiniowane na tej rodzinie:
  - **redukcja** (pomiar, "3D→2D" w sensie tego aksjomatu): krzywa
    \(\mapsto (P,Q)\), z G10b — ekstrakcja parametru z danej obwiedni;
  - **rozwinięcie** (konstrukcja, odwrotny kierunek — **"i
    odwrotnie"**): zadany \(P\in(P_{\min}(\Delta),1]\)
    \(\mapsto R=P^{-1}(P) \mapsto \partial_R(\Delta)\) — jednoznaczne
    odtworzenie obwiedni o zadanym stopniu "spłaszczenia", bo \(P(R)\)
    jest bijekcją na swojej dziedzinie (G10d); po poprawce G10e
    \(Q_{\max}(\Delta)=1\) dla KAŻDEGO \(\Delta\) (granica
    \(R\to R_{\max}\)), więc \(P_{\min}(\Delta)=0\) dla każdego
    trójkąta — patrz G10e za poprawną treścią.
  *(Zastrzeżenie o zakresie: ta odwracalność jest udowodniona dla TEJ
  KONKRETNEJ jednoparametrowej rodziny \(\{\partial_R(\Delta)\}_R\) przy
  ustalonym \(\Delta\), nie dla dowolnej krzywej o zadanym \(P\) — wiele
  różnych krzywych może mieć to samo \(P\), więc "odwrotność" poza tą
  rodziną wymaga dodatkowego wyboru/regularyzacji, nie jest tu
  twierdzona.)*

- **(G10e) \(R_{\max}(\Delta)=r_{\text{in}}(\Delta)\) dla KAŻDEGO
  trójkąta — poprawka wcześniejszej wersji tego punktu.** *(Ta wersja
  G10e zastępuje wcześniejszą z tej samej sesji, która twierdziła, że
  złamanie symetrii ścinało \(R_{\max}\) poniżej \(r_{\text{in}}\) —
  błąd znaleziony i naprawiony przy pisaniu przykładu liczbowego do
  `TIMDR_Gravity_Speculative.md`; szczegóły w dopisku na końcu tego
  punktu.)* Ze standardowej tożsamości stycznej-do-okręgu-wpisanego,
  \(\cot(\theta_i/2) = (s-a_i)/r_{\text{in}}\) (\(a_i\) = bok
  PRZECIWLEGŁY wierzchołkowi \(i\), \(s\) = półobwód), oraz z tożsamości
  \(a_{ij}=(s-a_i)+(s-a_j)\) (bok między wierzchołkami \(i,j\) jako suma
  dwóch stycznych z incentera) wynika dla KAŻDEGO boku:
  \[
  \frac{a_{ij}}{\cot(\theta_i/2)+\cot(\theta_j/2)}
  = \frac{a_{ij}\cdot r_{\text{in}}}{(s-a_i)+(s-a_j)}
  = \frac{a_{ij}\cdot r_{\text{in}}}{a_{ij}} = r_{\text{in}}(\Delta),
  \]
  identycznie dla wszystkich trzech boków — więc
  \(R_{\max}(\Delta)=\min\{r_{\text{in}},r_{\text{in}},r_{\text{in}}\}=r_{\text{in}}(\Delta)\)
  **dokładnie, dla dowolnego trójkąta**, nie tylko \(\Delta_{\text{eq}}\).
  Sumując te trzy tożsamości dodatkowo dostajemy
  \(c(\Delta)=\sum\cot(\theta_i/2)=s/r_{\text{in}}(\Delta)\) dokładnie,
  skąd \(L_0(R_{\max}) = P_0-2r_{\text{in}}c(\Delta) = 2s-2r_{\text{in}}\cdot(s/r_{\text{in}})=0\)
  — obwiednia degeneruje się DOKŁADNIE do okręgu wpisanego (\(P\to0\),
  \(Q\to1\) osiągalne w granicy \(R\to R_{\max}\)) **dla każdego
  trójkąta**, symetrycznego czy nie. Złamanie symetrii (G2b) NIE
  ogranicza więc osiągalny zakres \(Q\) tą drogą — to twierdzenie z
  wcześniejszej wersji tego punktu było błędne.

  Co POZOSTAJE prawdą i wynika wprost z G10d (nierówność Jensena,
  \(c(\Delta)\geq3\sqrt3\), równość tylko dla \(\Delta_{\text{eq}}\)):
  z \(c(\Delta)=s/r_{\text{in}}(\Delta)\) dostajemy
  \(r_{\text{in}}(\Delta)\leq s/(3\sqrt3)\), równość tylko dla
  \(\Delta_{\text{eq}}\) — czyli **przy ustalonym obwodzie \(P_0=2s\)**,
  trójkąt równoboczny ma NAJWIĘKSZY promień wpisany, więc NAJWIĘKSZY
  \(R_{\max}\) spośród wszystkich trójkątów o tym samym obwodzie.
  Złamanie symetrii nie blokuje więc Q=1 (osiągalne zawsze), tylko
  zmniejsza BEZWZGLĘDNY promień \(R\), przy którym to następuje, dla
  ustalonego obwodu — inna, słabsza, ale poprawna wersja "asymetria ma
  koszt".

  *(Dopisek o znalezieniu błędu: poprzednia wersja tego punktu twierdziła
  matematycznie fałszywy fakt, sprawdzony i naprawiony w tej samej
  sesji, w której dopisano `TIMDR_Gravity_Speculative.md` — przy próbie
  policzenia konkretnego przykładu liczbowego (trójkąt 3-4-5) okazało
  się, że \(R_{\max}=r_{\text{in}}=1\) i \(L_0(R_{\max})=0\) mimo że
  trójkąt jest ostro asymetryczny, co jest sprzeczne z wcześniejszym
  tekstem — stąd ręczne wyprowadzenie ogólnej tożsamości powyżej.
  Zachowane tu jawnie, zgodnie z konwencją tego repo ujawniania
  znalezionych błędów zamiast ich cichego poprawiania.)*

*(**Zastrzeżenie o statusie i o analogii z topologią.** (1) G10c-G10e
mają wyprowadzenie analityczne i są zaimplementowane numerycznie w
`TIMDR-Geometry-Formalism/timdr_geometry/envelope.py`; testy
`tests/test_envelope.py` sprawdzają wzory, monotoniczność,
odwracalność i numeryczną długość skonstruowanej obwiedni na pięciu
syntetycznych trójkątach. Zestaw geometrii przeszedł w CI
(`Test Geometry formalism`, commit `582d7380`). To nie jest
walidacja empiryczna na zmierzonych danych geometrycznych. (2)
\(P,Q\) są parametrem
CIĄGŁYM (modułem geometrycznym, \(P\in[0,1]\)) — to inny TYP obiektu
niż rodzaj/genus (odróżniający torus od wstęgi Möbiusa) czy wymiar
sympleksu (odróżniający trójkąt-jako-2-sympleks od czworościanu-jako-
3-sympleksu), które są niezmiennikami DYSKRETNYMI, stałymi pod
homeomorfizmem — zaokrąglony trójkąt i ostry trójkąt są homeomorficzne
(oba to okrąg topologicznie), mimo różnego \(P\). Intuicja, która
zainspirowała ten aksjomat (jeden typ parametru rządzący przejściem
między jakościowo różnymi reżimami — tu: wielokątnym i gładkim) jest
tym, co G10 formalizuje; dosłowne utożsamienie z rodzajem/wymiarem
sympleksu byłoby nadinterpretacją i nie jest tu twierdzone. Jedyny
ścisły punkt styku z opisem sympleksowym: granica \(R\to0\) (\(P\to1\))
odtwarza dokładnie brzeg gołego 2-sympleksu (sam trójkąt, zero
krzywizny) — to jest właściwy, ograniczony sens, w jakim \(P\)
"dotyka" opisu kombinatorycznego.)*

---

## Aksjomat G5 — Operator G-Rezonans

*(Ta wersja Aksjomatu G5 ZASTĘPUJE wcześniejszą z tej rodziny
dokumentów, która stwierdzała jawny, celowy brak operatora rezonansu w
gałęzi G — "Brak operatora rezonansu geometrycznego (na tym etapie)".
Ten brak był, w chwili napisania, uczciwym stwierdzeniem stanu, nie
błędem — ale na wyraźną prośbę użytkownika, prototyp zbudowany i
przetestowany wcześniej dla trójwęzła
[`core/trefoil_resonance_model.py`](../../core/trefoil_resonance_model.py),
[`TIMDR_Trefoil_ResonanceModel.md`](../geometry/TIMDR_Trefoil_ResonanceModel.md))
został tu podniesiony do rangi formalnego operatora gałęzi G, w wersji
ogólnej (dowolna liczba węzłów \(N\geq3\), nie tylko trójwęzeł) —
`core/geometric_resonance_operator.py`. Poprzednia treść jest
zachowana w historii gita tego pliku, zgodnie z konwencją tego repo
ujawniania zmian aksjomatów zamiast ich cichego nadpisywania.)*

Gałąź geometryczna G definiuje operator **G-Rezonans** \(\mathcal{R}_G\)
na zamkniętych krzywych z wyróżnionymi, cyklicznie sprzężonymi węzłami —
obiekcie geometrycznym INNYM niż powierzchnia \(S\) z G1-G4/G8-G9
(normalne, operator Weingartena) i innym niż obwiednia trójkąta z G10
(choć, podobnie jak G10, jest to obiekt zbudowany na krzywej, nie na
powierzchni — ten sam wzorzec "ta sama gałąź, różne obiekty", co
G3d/G6c dla skrętu, stosowany tu do rezonansu).

- **(G5a) Domena.** Zamknięta krzywa \(C \subset \mathbb{R}^3\) z
  \(N \geq 3\) wyróżnionymi węzłami sprzężenia
  \(p_0, \dots, p_{N-1}\) rozłożonymi cyklicznie wzdłuż \(C\) (węzeł
  \(i\) sąsiaduje z węzłami \((i{-}1) \bmod N\) i
  \((i{+}1) \bmod N\)). Każdy węzeł \(i\) niesie lokalną krzywiznę
  krzywej \(\kappa_i\) w tym punkcie; każdy segment \(C\) łączący węzeł
  \(i\) z węzłem \((i{+}1)\bmod N\) niesie torsję tego segmentu
  \(\tau_i\). (\(N=3\), \(\kappa_i\equiv\kappa_{\text{idealne}}\),
  \(\tau_i\equiv\tau_{\text{idealne}}\) dla wszystkich \(i\) to
  przypadek trójwęzła idealnego — jedyny, dla którego G5c-G5e są dziś
  numerycznie sprawdzone, patrz G5f.)
- **(G5b) Przeciwdziedzina.** Widmo rezonansowe
  \(\Sigma = (\{\omega_k\}_{k=1}^{N}, \{Q_k\}, A(\omega))\): zbiór
  częstości własnych układu, ich dobroć (ostrość piku, metoda połowy
  mocy) i profil amplitudy odpowiedzi \(A(\omega)=|X(\omega)|\) w
  funkcji częstości pobudzenia \(\omega\).
- **(G5c) Definicja.** \(\mathcal{R}_G\) przypisuje krzywej
  \((C,\{p_i\},\{\kappa_i\},\{\tau_i\})\) układ \(N\) tłumionych
  oscylatorów harmonicznych sprzężonych w pierścień:
  \[
  M x'' + \Gamma x' + Kx = F(t),\qquad
  K_{ii} = k_{\text{scale}}\kappa_i + kc_{\text{scale}}(|\tau_{i-1}|+|\tau_i|),\qquad
  K_{i,i+1}=K_{i+1,i}=-kc_{\text{scale}}|\tau_i|
  \]
  (indeksy mod \(N\)), pobudzany LOKALNIE (jeden węzeł \(j\)):
  \(F(t) = F_0\cos(\omega t)\,e_j\). Odpowiedź ustalona (phasor):
  \(X(\omega) = (K - \omega^2 M + i\omega\Gamma)^{-1}F\). Widmo
  \(\Sigma\) = lokalne maksima \(|X(\omega)|\) powyżej progu, z ich
  dobrocią \(Q_k=\omega_k/\text{szerokość pasma 3dB}\). Implementacja:
  `core/geometric_resonance_operator.py`
  (`build_ring_matrices`, `natural_frequencies`,
  `steady_state_response`, `find_peaks`, `estimate_Q`).
- **(G5d) Warunek stabilności.** \(\mathcal{R}_G\) NIE dopuszcza
  destrukcyjnego (nieograniczonego) wzrostu odpowiedzi dla ŻADNEGO
  skończonego pobudzenia, gdy \(M\), \(K\), \(\Gamma\) są symetryczne i
  ściśle dodatnio określone (masy > 0, sztywności > 0, tłumienie > 0 na
  KAŻDYM węźle): wtedy macierz układu
  \(A(\omega)=K-\omega^2M+i\omega\Gamma\) jest nieosobliwa dla każdego
  rzeczywistego \(\omega\) — przy \(\omega=0\), \(A=K\) (nieosobliwa z
  założenia); przy \(\omega\neq0\), część urojona \(\omega\Gamma\) jest
  ściśle dodatnio określona, więc \(A\) (hermitowska, z niezerową,
  dodatnio określoną częścią urojoną) nie może mieć zerowej wartości
  własnej. Brak zer \(\det A(\omega)=0\) na rzeczywistej osi \(\omega\)
  oznacza SKOŃCZONĄ odpowiedź dla każdej skończonej częstości
  pobudzenia — formalny, sprawdzalny odpowiednik nieformalnego "Q nie
  eksploduje" używanego jako kryterium rewizji w prototypie
  trójwęzła. Implementacja predykatu: `is_stable()` w
  `core/geometric_resonance_operator.py`.
- **(G5e) Defekt węzła jako źródło zmiany widma.** Lokalna perturbacja
  \(D_i(\Delta\kappa_i,\Delta\tau_i)\) geometrii w węźle \(i\) (zmiana
  krzywizny węzła i/lub torsji przyległych segmentów) zmienia \(K\), a
  przez to widmo \(\Sigma\) — RÓŻNE rodzaje defektu dają JAKOŚCIOWO
  różne odciski widmowe. Sprawdzone numerycznie dla \(N=3\) (trójwęzeł
  symetryczny): defekt sprzężenia (\(\Delta\tau\) na segmentach
  przyległych do jednego węzła) rozszczepia zdegenerowany dublet
  częstości własnych monotonicznie z siłą defektu; defekt sztywności
  węzła (\(\Delta\kappa\) tego węzła) przesuwa głównie tryb
  niezdegenerowany (singlet), z dubletem prawie nietkniętym — dwa
  jakościowo różne "podpisy" defektu w tym samym widmie
  (`tests/test_trefoil_resonance_model.py`, kroki 6).
- **(G5f) Status i zakres walidacji — zastrzeżenie analogiczne do
  G8-G10.** G5a-G5e są skonstruowane i przetestowane NUMERYCZNIE (nie
  tylko wyprowadzone ręcznie, w odróżnieniu od G8-G10, które są
  wyprowadzeniem analitycznym bez implementacji) dla \(N=3\) na
  geometrii idealnego trójwęzła — sześć testów w
  `tests/test_trefoil_resonance_model.py` (degeneracja bazowa,
  łamanie symetrii przez defekt, dokładnie 2 piki bazowe,
  rozszczepienie/przesunięcie per typ defektu, stabilność w
  przetestowanym zakresie). Ogólność implementacji (dowolne
  \(N\geq3\), nie ukryty przypadek szczególny \(N=3\)) jest sprawdzona
  STRUKTURALNIE (nie na realnej geometrii innej niż trójwęzeł) w
  `tests/test_geometric_resonance_operator.py`. To, co NIE jest
  zrobione: (1) żadna walidacja na realnej, zmierzonej krzywej 3D —
  kontrast z gałęzią M/S, gdzie realna walidacja już się odbyła
  (`TIMDR-Math-Formalism/docs/REAL_DATA_VALIDATION.md`); (2) stałe
  \(k_{\text{scale}}, kc_{\text{scale}}, \gamma\) (przejście geometria
  → mechanika) są wyborem modelowym, NIE skalibrowanym na danych — ten
  sam status co `min_curvature` w `the_geo_pro_4d.py`; (3) przesunięcie
  węzła WZDŁUŻ krzywej (jeden z trzech parametrów oryginalnie
  proponowanego defektu \(D_i(\Delta z_i,\Delta r_i,\Delta\tau_i)\))
  nie jest reprezentowane w macierzach \(M,K,\Gamma\) — zmienia tylko
  położenie równowagi układu, nie jego widmo; (4) próba praktycznego
  zastosowania TEJ SAMEJ figury geometrycznej (trójwęzeł jako model
  sygnału, nie jako G-Rezonans) na realnych danych pogodowych dała
  jawny wynik negatywny z innych, niezależnych przyczyn
  (`docs/geometry/TIMDR_Trefoil_RealDataValidation.md`) — to NIE jest
  test operatora \(\mathcal{R}_G\) samego w sobie, ale ostrzeżenie
  przed myleniem dwóch różnych twierdzeń, systematycznie mylonych w
  tym ekosystemie: "działa poprawnie na kontrolowanych, syntetycznych
  przykładach" i "jest użyteczne w praktycznym zastosowaniu na realnych
  danych". Status ogólny: **skonstruowany i zweryfikowany numerycznie
  na kontrolowanych przykładach, nie zwalidowany empirycznie** — ten
  sam poziom pewności co G8-G10 pod względem braku walidacji
  empirycznej, ale silniejszy pod względem implementacji (kod
  uruchomiony i przetestowany, nie tylko wyprowadzony na papierze).

---

## Aksjomat G6 — Rozdział typów matematycznych gałęzi G, M i K

**Interpretacja skorygowana przez warstwę nadrzędną A0-A9**
([Axioms_0_Primary_Structure_Signal_Information.md](./Axioms_0_Primary_Structure_Signal_Information.md)):
G6 rozdziela domeny formalne i operatory, a nie odcina geometrii od
rzeczywistości sygnałowej. Obiekt geometryczny może być rozpatrywany
jako fizyczny przejaw struktury w nadrzędnym sensie sygnału, ale nie
staje się przez to automatycznie szeregiem M/S ani modalnością K.

- **(G6a) Rozdział typów.** Obiekty gałęzi G (trójkąt, powierzchnia,
  normalne, skręt powierzchniowy, krzywa z węzłami sprzężenia — G5)
  nie są bezpośrednio elementami przestrzeni sygnałów
  \\(x:T\\to\\mathbb{R}^d\\) ani modułów \\((f,\\phi,A)\\)
  **w aktualnych formalizmach domenowych**. Ich reprezentacja w M/S
  lub K wymaga jawnego odwzorowania, pomiaru albo projekcji.

- **(G6b) Rozdział operatorów.** Operatory gałęzi G (Λ, τ, ρ, J,
  \\(T_S\\), \\(W_S\\), \\(\\mathcal{R}_G\\) — G5) nie są
  automatycznie rozszerzeniami ani szczególnymi przypadkami operatorów
  gałęzi M (anomalia, defekt, skręt sygnałowy, rezonans M) ani gałęzi K
  (rezonans modalny). Każde utożsamienie wymaga osobnego twierdzenia
  o odwzorowaniu i walidacji. W szczególności \\(\\mathcal{R}_G\\)
  (G5) NIE jest szczególnym przypadkiem rezonansu modalnego z
  [Axioms_K_TIMDR.md](./Axioms_K_TIMDR.md) (Aksjomat 5).

- **(G6c) Rozdział nazw nie jest rozdziałem ontologicznym.** Wspólne
  słowa ("skręt", "rezonans") oznaczają różne obiekty matematyczne w
  gałęziach G, M i K. Nie wynika z tego, że gałęzie są odrębnymi
  poziomami rzeczywistości bez wspólnego fundamentu. Ich nadrzędne
  powiązanie określa warstwa A0-A9; konkretne mosty pozostają
  zadaniami formalnymi i empirycznymi.

## Aksjomat G7 — Status gałęzi geometrycznej

- **(G7a)** Gałąź geometryczna G jest na tym etapie **koncepcyjna**:
  posiada obiekty, wzory i kierunki, ale nie pełną formalną teorię ani
  walidację empiryczną.
- **(G7b)** Wszelkie twierdzenia o fizycznej rzeczywistości,
  kosmologii, polach, czasie globalnym itp. w gałęzi G mają status
  **metafory strukturalnej**, nie teorii naukowej.
- **(G7c)** Rozszerzenie gałęzi G do pełnej teorii matematycznej
  wymaga: (1) pełnej definicji \(W_S\) — **domknięte analitycznie przez
  G8-G9 i zaimplementowane numerycznie w osobnym repo,
  `TIMDR-Geometry-Formalism`** (moduł `timdr_geometry/weingarten.py`:
  normalne wierzchołkowe, dyskretny operator kształtu metodą MNK na
  1-ringu, testy na płaszczyźnie/sferze/walcu/zbieżności siatki) — testy
  tego repo zostały odtąd faktycznie uruchomione (2026-09-19, `pytest
  tests/ -v`) i ZWERYFIKOWANE: **102/102** (98/98 testy śledzone w repo +
  4/4 `test_b4_bearing_data_gate.py`, dopisany osobno tego samego dnia po
  przeczytaniu w całości i niezależnym uruchomieniu), status "zaimplementowane
  i potwierdzone wykonaniem", (2) formalnej przestrzeni powierzchni — wciąż
  otwarte, (3) testów empirycznych — **częściowo domknięte, wzmocnione
  2026-09-19**: pierwszy realny (nie syntetyczny) test na danych
  geometrycznych istnieje i ma teraz DWIE niezależne sesje nagraniowe
  (Brownie v0.3, Eggs v0.1 — ten sam uczestnik, inne przepisy, obie
  SUPPORTED) — patrz dopisek "B4-Kitchen" niżej. To wzmacnia wewnątrz-
  osobniczą wiarygodność wyniku (drugie, świeże uruchomienie ZAMROŻONEJ
  metody, bez multiple-comparisons z Brownie, bo to zupełnie inny zbiór
  danych), ale NIE zamyka luki (3): obie sesje dzielą tego samego
  uczestnika, tę samą kuchnię i sprzęt — CMU Kitchen Capture nie
  udostępnia przekonwertowanego mocapu dla żadnego innego uczestnika, więc
  testu MIĘDZYOSOBNICZEGO wciąż nie ma. Kontrast z gałęzią sygnałową M
  (gdzie realna walidacja ma wiele dni danych pogodowych —
  `TIMDR-Math-Formalism/docs/REAL_DATA_VALIDATION.md`) pozostaje w mocy co
  do SKALI i RÓŻNORODNOŚCI walidacji, nie co do jej istnienia, (4)
  niezależnej walidacji — otwarte. *(Wyjątek częściowy: operator
  \(\mathcal{R}_G\) z G5 JEST zaimplementowany i przetestowany
  numerycznie w tym repo, w odróżnieniu od \(W_S\) powyżej — ale nadal
  bez testów empirycznych i niezależnej walidacji, więc punkty (3)-(4)
  pozostają otwarte także dla niego; patrz zastrzeżenie G5f.)*

---

## Dopisek: widmo Laplasjanu na wstędze Möbiusa (2026-09-17, nie nowy aksjomat)

Osobny, samodzielnie zweryfikowany wynik — NIE jest częścią G1-G10 i
nie zmienia żadnego z nich. Dla wstęgi Möbiusa jako ilorazu płaskiego
cylindra \(S^1\times[-1,1]\) przez wolne działanie \(\mathbb{Z}/2\),
\(\psi(s,t)=(s+\pi,-t)\), zwykły płaski Laplasjan \(\Delta u=u_{ss}+u_{tt}\)
(operator BEZ zmian; skręt wchodzi wyłącznie przez dziedzinę — funkcje
spełniające \(u(s+\pi,-t)=u(s,t)\)) ma przy warunku Dirichleta na
\(t=\pm1\) widmo \(\lambda_{k,n}=k^2+(n\pi/2)^2\) ograniczone do par
\((k\text{ parzyste},n\text{ nieparzyste})\) lub \((k\text{ nieparzyste},
n\text{ parzyste})\) — zweryfikowane dwiema niezależnymi metodami
(forma zamknięta + niezależna dyskretyzacja 2D z jawną projekcją na
podprzestrzeń niezmienniczą).

To jest siódme, formalnie odrębne znaczenie "skrętu" w tym ekosystemie
(`TIMDR_Twists.md` punkt 7) — NIE jest skrętem powierzchniowym G3/G8/G9
powyżej (inna definicja: tam pole normalnych i operator Weingartena na
ustalonej siatce, tu widmo operatora różniczkowego) ani skrętem
topologicznym τ z `Operators_N_TIMDR.md` (tam rodzina powierzchni
\(S_\lambda\) i zdarzenie na ścieżce deformacji, tu ustalona,
pojedyncza powierzchnia). Pełny opis, dowód i weryfikacja numeryczna:
[`../geometry/TIMDR_Mobius_Laplacian_Spectrum.md`](../geometry/TIMDR_Mobius_Laplacian_Spectrum.md).
Kandydujący (NIE ustalony) most do gałęzi K — patrz dopisek w
`Axioms_K_TIMDR.md`. Tam też (2026-09-17) doprecyzowany jawny,
policzalny operator `MC_{K↔G}(k,n)=T(k,n)·(ω_{k,n}/ω_ref)`, gdzie
`T(k,n)∈{0,1}` koduje regułę doboru par — forma operatorowa tej samej,
już opisanej reguły selekcji, NIE nowy kandydat.

**Wynik na realnych danych (2026-09-17, zadanie #64)**: 36/60 komórek
surowo "przeszło" (łożyska 24/30, sejsmika 12/20, BTC 0/10), ale
diagnoza geometrii kratownicy (niezależna od danych) pokazała ~79%
bazowy wskaźnik trafień w punkt dopuszczalny dla `x` blisko 1 — z SAMEJ
gęstości kratownicy wokół stanu podstawowego, nie z sygnału. Wniosek:
wynik NIE jest wiarygodnym dowodem struktury Möbiusa, most odrzucony w
obecnej formie (ani selektor, ani wiarygodna diagnostyka). Pełny opis:
`Axioms_K_TIMDR.md` (ten sam dopisek po stronie K),
`docs/geometry/RESULT_MOBIUS_COHERENCE_BRIDGES_REAL_DATA.md`.

## Dopisek: kandydujący (NIE ustalony) most G↔K #2 — koherencja topologiczna vs pierwsza częstotliwość modalna (2026-09-17, nie nowy aksjomat)

Odrębny kandydat od mostu G↔K opisanego w dopisku powyżej (widmo
Laplasjanu Möbiusa): TAMTEN łączy `ω_{k,n}=√λ_{k,n}`, wartości własne
ustalonego operatora różniczkowego, z modalnością Aksjomatu K3 — TEN
testuje empiryczną korelację między istniejącymi metrykami
`winding_number`/`crossing_number`/`phase_winding` (punkt 19 skilla
`timdr-signal-framework`, już przetestowanymi na 3 realnych domenach:
łożyska CWRU 82%, sejsmika Ridgecrest 47%, BTC/USD 12% —
`../geometry/RESULT_REAL_{BEARING,SEISMIC,BTC}_NOISE_ROBUSTNESS.md`) i
pierwszą istotną częstotliwością modalną `ω1` z gałęzi K. Różne obiekty
pod tym samym ogólnym nagłówkiem "most G↔K" — nie mylić.

Propozycja (2026-09-17): `G_i` = znormalizowana kombinacja
`(W_i,C_i,P_i)` na oknie `S_i`; test, czy `G_i` koreluje z `ω1`, jest
stabilne między oknami, nie znika przy rozcieńczeniu regionu
pozytywnego (metodologia identyczna do już wykonanej kontroli
homogeniczności w `../geometry/AUDIT_G_COMPLEXITY_HYPOTHESIS.md`), i
nie jest tylko przemalowaną kurtozą/entropią widmową (już sprawdzone
jako NIE dla samych `W/C/P` w tym samym audycie — `|ρ|<0,25`, ale ta
kontrola była względem kurtozy/entropii, NIE względem `ω1`).

**To NIE jest ustalony most** — ten sam wzorzec dyscypliny co most
Fouriera M/S↔K i most G↔K (widmo Möbiusa) powyżej. Brakuje:
pre-rejestrowanego progu `θG`, kontroli pozytywnej/negatywnej dla
SAMEJ pary `(G_i,ω1)`, i jakiegokolwiek przebiegu na realnych danych
dla tej konkretnej korelacji.

**Świadomie ROZDZIELONE od kandydata M/S↔K** (`Z0`/`ω1`, dopisek w
`Axioms_S_TIMDR_Signal.md`, sekcja "Pozostałe braki formalne").
Pierwotna propozycja użytkownika łączyła `Z0` (M/S), `ω1` (K) i `G_i`
(G) w JEDNYM operatorze trzy-gałęziowym (`MöbiusCoherence(S)`) — to
łamałoby zasadę nieredukowalności gałęzi bez uzasadnienia analogicznego
do mostu Fouriera, dokładnie jak wcześniej odrzucony
`TIMDR_Gravity_Speculative.md` (tensor `Ω=(P,Q)⊗(k_MS,k_G,k_K)`).
Rozbite na dwa niezależne kandydaty 2-gałęziowe (ten i M/S↔K powyżej),
każdy wymagający własnej, osobnej walidacji przed jakimkolwiek
połączeniem.

Powiązane: [`Axioms_K_TIMDR.md`](./Axioms_K_TIMDR.md) (dopisek "most
G↔K #2" po stronie K), [`Axioms_S_TIMDR_Signal.md`](./Axioms_S_TIMDR_Signal.md)
(kandydat M/S↔K #2, `Z0`/`ω1`), [`../geometry/AUDIT_G_COMPLEXITY_HYPOTHESIS.md`](../geometry/AUDIT_G_COMPLEXITY_HYPOTHESIS.md)
(istniejące kontrole homogeniczności/korelacji — metodologia do
powtórzenia dla tego kandydata), [`TIMDR_Gravity_Speculative.md`](./TIMDR_Gravity_Speculative.md)
(wcześniejszy, analogiczny przypadek 3-gałęziowego mieszania odrzucony
z tego samego powodu).

## Dopisek: USTALONY (diagnostyka) most M/S↔G #1 — tłumienie trybu zerowego vs koherencja topologiczna (2026-09-17, podniesiony z częściowo ustalony 2026-09-18, nie nowy aksjomat)

Trzeci kandydat wywiedziony z tej samej pierwotnej propozycji
`MöbiusCoherence(S)` (patrz dopisek "most G↔K #2" powyżej) — po
usunięciu `ω1` (K) z jej przeredagowanej wersji "Kandydat A" zostają
tylko `Z0` (M/S) i `G_i` (G), czyli GENUINE 2-gałęziowy most M/S↔G, bez
pośrednictwa gałęzi K. Operator ciągły
`MC_{M/S↔G}(S_i)=w1·(1-Z0)+w3·(G_i/Gref)`, binarny
`MC_{M/S↔G}(S_i)=1[Z0<θ0]·1[G_i>θG]`. Pełna definicja `Z0` i `G_i`:
`Axioms_S_TIMDR_Signal.md`, sekcja "Pozostałe braki formalne".

**Stan PRZED testem na realnych danych (2026-09-17, opis historyczny —
patrz status zaktualizowany niżej)**: brakowało wag `w1`/`w3` (wersja
ciągła), progów `θ0`/`θG` (wersja binarna), kontroli
pozytywnej/negatywnej, jakiegokolwiek przebiegu na realnych danych —
ten sam wzorzec dyscypliny co pozostałe kandydaty w tym dokumencie w
momencie ich zgłoszenia. Odrębny od mostu G↔K #2
powyżej (tam `G_i` testowane przeciw `ω1`, gałąź K; tu przeciw `Z0`,
gałąź M/S) — trzy różne kandydaty (M/S↔K #2, G↔K #2, M/S↔G #1) dzielą
część składników, ale żaden nie jest podzbiorem/rozszerzeniem innego;
nie mylić.

Powiązane: [`Axioms_S_TIMDR_Signal.md`](./Axioms_S_TIMDR_Signal.md)
(dopisek "most M/S↔G #1" po stronie M/S, pełne definicje `Z0`),
[`../geometry/RESULT_REAL_BEARING_NOISE_ROBUSTNESS.md`](../geometry/RESULT_REAL_BEARING_NOISE_ROBUSTNESS.md)
i towarzyszące pliki (źródło `G_i`).

**Wynik na realnych danych (2026-09-17, zadanie #64)**: uruchomiony na
3 domenach, `core/real_zero_mode_topology_bridge.py`, pełny wynik
`docs/geometry/RESULT_MOBIUS_COHERENCE_BRIDGES_REAL_DATA.md`. 140/240
komórek przeszło, wzorzec DOKŁADNIE zgodny z oczekiwaniem
sprzed testu (PREREG §0): `G_i` na łożyskach 30/30 (pełna separacja,
efekt zawsze "duży" — silniejszy niż oryginalny wynik winding/
crossing/phase_winding z punktu 19, 123/150), na sejsmice 10/20
(częściowa, kierunek niespójny między stacjami), na BTC 0/10 (brak
sygnału, spójnie we wszystkich 4 metrykach `Z0`/`G_i`/`MC_continuous`/
`MC_binary`). Znane zastrzeżenie: `MC_continuous` zakłada `Z0∈[0,1]`,
ale `Z0` jest nieograniczone — formuła zniekształcona domenowo
zależnie (silnie na sejsmice, gdzie `Z0` rzędu 20-39), nienaprawione
po zobaczeniu wyniku.

**Klasyfikacja: diagnostyka, nie selektor** (lekcja G-Rezonansu,
punkt 11 skilla) — klasy pozytywna/negatywna w każdej z 3 domen były
ustalone NIEZALEŻNIE od `G_i`/`Z0` (etykiety CWRU, znacznik czasu
mainshocku, podział medianowy po odchyleniu standardowym bloku BTC),
metryka nigdy nie była użyta do SAMODZIELNEGO wykrycia/wyboru tych
klas z nieoznakowanych danych — dokładnie ten sam status co pozostałe
metryki tej rodziny mostów (winding/crossing/phase_winding, torsja,
homologia trwała, punkt 19), nie gorszy ani lepszy pod tym względem.
`G_i` na łożyskach jest mimo to najsilniejszym dotąd zmierzonym
kandydatem diagnostycznym w całej rodzinie mostów M/S↔topologia/G/K.

**Status (podniesiony 2026-09-18, na wyraźną prośbę użytkownika):
USTALONY (diagnostyka)** — pierwszy most 2-gałęziowy w rodzinie mostów
Möbiusowych, który spełnia wszystkie sześć kryteriów tego tieru
(pre-rejestracja, kontrole syntetyczne, wynik realny zgodny z
przewidywaniem, przenośność na 3 domeny, spisane ograniczenia,
klasyfikacja diagnostyka-nie-selektor — pełna definicja tieru i
uzasadnienie różnicy względem pełnego "ustalony":
`TIMDR_Branch_Specification.md`, sekcja "Słownik statusów mostów
kandydujących"). Zakres wyniku (silny na łożyskach, częściowy na
sejsmice, zero na BTC) pozostaje bez zmian — etykieta mówi o
kompletności metodologicznej procesu, nie o uniwersalnej mocy metryki.
Pełne "ustalony" (bez kwalifikatora) wymagałoby dodatkowo niezależnej
replikacji i teoretycznego uzasadnienia analogicznego do mostu
Fouriera — świadomie NIE osiągnięte tym podniesieniem statusu.

## Mapowanie aksjomatów G na README / repo

| Aksjomat | Odniesienie |
|---|---|
| G1-G2 | Sekcja 1 głównego `README.md` GIA-TIMDR (model trójkąta, asymetria, impuls) |
| G3-G4 | Skręt powierzchniowy w `Resonance_M_Operator_Empiryczny.md` §6, plus sekcje o Mobiosotourys/Tetroidzie (README sekcja 6) |
| G5 | Operator G-Rezonans \(\mathcal{R}_G\) — `core/geometric_resonance_operator.py` (ogólny, N≥3), `core/trefoil_resonance_model.py` (warstwa N=3), pełny opis w [`TIMDR_GResonance_Operator.md`](../geometry/TIMDR_GResonance_Operator.md); wiersz "Rezonans" w tabeli porównawczej `TIMDR_Branch_Specification.md` i w tabeli "Trzy gałęzie TIMDR" (README) |
| G6 | Sekcja "🌿 Trzy gałęzie TIMDR — mapa terenu" w README |
| G7 | Ostrzeżenie na początku README ("model koncepcyjny / narzędzie do myślenia, nie teoria naukowa") |
| G8-G9 | Domykają analitycznie związek \(T_S = F(W_S)\) nazwany w G4 — patrz też `TIMDR_Branch_Specification.md` (gałąź G, sekcja operatorów) |
| G10 | Parametr redukcji/rozwinięcia \((P,Q)\) obwiedni trójkąta — nowy obiekt (krzywizna krzywej, nie powierzchni), powiązany z G2 (trójkąt; \(Q_{\max}=1\) dla KAŻDEGO trójkąta, poprawka G10e — symetria wpływa na bezwzględny \(R_{\max}=r_{\text{in}}\) przy ustalonym obwodzie, nie na osiągalność \(Q=1\)) i z rzutem G Chronoprocesu (`TIMDR_Chronoprocess.md` §3 — jeden generator \(\gamma_s\) rodziny \(\Gamma\) jako obwiednia) |

## Dopisek: B4-Kitchen — pierwszy realny test operatora Weingartena na danych geometrycznych (2026-09-19, nie nowy aksjomat)

Odpowiedź na lukę (3) z Aksjomatu G7c ("żaden z powyższych wzorów nie był
uruchomiony na rzeczywistych danych geometrycznych") — pierwszy test
`W_S`/`T_S` (G8-G9) na realnej, nie-syntetycznej geometrii: sesja **CMU
Kitchen Capture, Subject 13, Brownie** (mocap + audio), czworościan
tułowia (`pelvis`/`lclavicle`/`rclavicle`/`LowerNeck`) jako zamrożona
siatka, 82 219 klatek geometrii sparowanych z głośnością audio (proxy
sygnału META, `Λ_META,disp`) na tej samej osi czasu. Test koincydencji:
czy blokowa dyspersja krzywizny (`Λ_G`, z operatora Weingartena, gałąź G)
koreluje rangowo z blokową dyspersją głośności (`Λ_META,disp`, gałąź
META-DYNAMICS) — **most między gałęzią geometryczną a META-DYNAMICS**, nie
formalny most między G/M/S/K opisany gdzie indziej w tym pliku.

**Trzy iteracje metodologiczne, ta sama, niezmieniona geometria i dane:**

| wersja | metoda null-distribution | kontrola negatywna | werdykt |
|---|---|---|---|
| v0.1 | pełna permutacja | p=0.0002 (NIE przeszła) | INCONCLUSIVE |
| v0.2 | permutacja blokowa L=12 | p=0.0173 (NIE przeszła, ~86× lepiej) | INCONCLUSIVE |
| v0.3 | Spearman + korekta n_eff AR(1) | p=0.6763 (przeszła) | **SUPPORTED** (rho=0.0708, p=0.0093) |

Diagnoza między v0.1 i v0.2: pełna permutacja jest niepoprawna dla
autoskorelowanych szeregów (niszczy autokorelację wewnątrz serii,
zawężając rozkład null). Diagnoza między v0.2 i v0.3
(`docs/geometry/B4_KITCHEN_v03_METHOD_SELECTION.md`): żadna z 10
wypróbowanych metod (4 długości bloku, 5 przepustowości HAC, korekta
n_eff) nie przeszła TEJ SAMEJ, pojedynczej pary ziaren kontrolnych — ale
kalibracja na 300 NIEZALEŻNYCH losowaniach syntetycznych AR(1) pokazała,
że korekta n_eff i korekta HAC są obie statystycznie zgodne z poprawną
kalibracją (4.33% i 5.33% fałszywych alarmów, oba przedziały ufności
zawierają nominalne 5%) — wybrana dla v0.3 metoda n_eff, z NOWĄ,
niesprawdzoną przed zamrożeniem parą ziaren kontroli negatywnej.

**Status (2026-09-19, pierwotna ocena z v0.3 poniżej, zaktualizowane
niżej po replice Eggs): NIE ustalony międzyosobniczo (wstępny sygnał
pozytywny, jedna sesja, bez repliki)** — mimo werdyktu "SUPPORTED" w
v0.3, to jest jedna domena (jedna sesja nagraniowa), bez testu
przenośności międzydomenowej i bez niezależnej repliki, w dodatku po
trzech iteracjach metodologicznych na tym samym zbiorze — rozmiar efektu
mały (`rho=0.0708`). Pełne omówienie ryzyka wielokrotnego próbowania i
uczciwe zastrzeżenia: `docs/geometry/RESULT_B4_KITCHEN_v0.3.md`.
Prerejestracje i pełne wyniki: `docs/geometry/PREREG_B4_KITCHEN_v0.2.md`/`v0.3.md`,
`docs/geometry/B4_KITCHEN_RESULT_v0.1/v0.2/v0.3.json`. Dane źródłowe:
`docs/geometry/b4_kitchen_manifest_template.json` (hashe SHA-256
archiwów i triangulacji). Kod: `core/b4_kitchen_run.py` (v0.1),
`core/b4_kitchen_run_v0_2.py` (v0.2), `core/_kitchen_v03_candidate_methods_synthetic_only.py`
+ `core/_kitchen_v03_calibration_check_synthetic_only.py` (dobór metody
v0.3, wyłącznie na syntetykach).

### Replika Eggs (2026-09-19, ten sam dzień): drugi, niezależny zbiór danych, ta sama zamrożona metoda

Odpowiedź na "co dalej" nazwane w `RESULT_B4_KITCHEN_v0.3.md`: replika
CAŁKOWICIE NOWEJ sesji nagraniowej (Subject 13, przepis Eggs zamiast
Brownie — jedyny inny przepis z gotowym, przekonwertowanym mocapem
AMC/ASF u tego samego uczestnika; sprawdzone na pełnej tabeli 39
uczestników CMU Kitchen Capture, że żaden INNY uczestnik nie ma takiego
mocapu). Prerejestracja PRZED dotknięciem geometrii/audio Eggs:
`docs/geometry/B3_KITCHEN_PREREG_EGGS_v0.1.md` — ta sama triangulacja
(reużyta bit-do-bitu, te same nazwy stawów ASF), ta sama metoda
statystyczna `ar1_effective_n_spearman` (v0.3, zero zmian parametrów),
nowe etykiety ziaren kontroli negatywnej wygenerowane tą samą regułą
PRZED zobaczeniem wyniku.

```text
n_geometry_frames = 58507, n_blocks = 1171
kontrola pozytywna: p≈0.0 ✓
kontrola negatywna: p=0.5602 ✓
test główny: rho=0.1249, n_eff=1067.5, p=0.0000396
werdykt: SUPPORTED
```

Silniejszy sygnał niż Brownie (`rho=0.0708`→`0.1249`, `p=0.0093`→`p≈4e-5`)
i, ważne, **wolny od zastrzeżenia "trzecia próba na tych samych danych"**
z v0.3 — to pierwsze i jedyne uruchomienie tej metody na danych Eggs,
zupełnie osobny zbiór (inna sesja nagraniowa, inne audio, inna
geometria), więc efekt wielokrotnego próbkowania z trzech iteracji na
Brownie się tu nie stosuje.

**To WCIĄŻ NIE jest replika międzyosobnicza** — oba dodatnie wyniki
(Brownie, Eggs) dzielą tego samego uczestnika, tę samą kuchnię, ten sam
dzień nagraniowy, ten sam sprzęt. Prawdziwa replika międzyosobnicza
pozostaje niewykonalna z tego zbioru danych bez samodzielnej konwersji
surowego Vicon innego uczestnika do AMC/ASF (poza zakresem tej sesji).

**Zaktualizowany status: SUPPORTED wewnątrz-osobniczo (2/2 przepisów
tego samego uczestnika, zero prób NOT SUPPORTED/INCONCLUSIVE na świeżych
danych), NIE ustalone międzyosobniczo.** Nie osiąga tieru "USTALONY
(diagnostyka)" z `TIMDR_Branch_Specification.md` (brakuje testu na ≥3
niezależnych domenach w sensie międzyosobniczym — tu mamy 2 domeny, ale
obie tego samego "podmiotu"), a tym bardziej pełnego "ustalony". Pełny
wynik i uczciwe zastrzeżenia: `docs/geometry/RESULT_B4_KITCHEN_EGGS_v0.1.md`.
Prerejestracja: `docs/geometry/B3_KITCHEN_PREREG_EGGS_v0.1.md`. Manifest:
`docs/geometry/b4_kitchen_manifest_eggs.json`. Surowy wynik:
`docs/geometry/B4_KITCHEN_RESULT_EGGS_v0.1.json`. Kod:
`core/b4_kitchen_run_eggs.py`, `core/_kitchen_h_checkpoint_runner_eggs.py`.

Powiązane: [`Axioms_K_TIMDR.md`](./Axioms_K_TIMDR.md) (gałąź modalna),
[`Axioms_S_TIMDR_Signal.md`](./Axioms_S_TIMDR_Signal.md) (gałąź
sygnałowa — sekcja "Pozostałe braki formalne" tam odnosi się wprost do
G4/G8/G9 powyżej), [`Resonance_M_Operator_Empiryczny.md`](./Resonance_M_Operator_Empiryczny.md)
§6 (pierwsze wprowadzenie \(T_S\), przed formalizacją jako G3, G8, G9),
[`TIMDR_Twists.md`](./TIMDR_Twists.md) (skonsolidowane formalne
definicje wszystkich siedmiu znaczeń "skrętu" w ekosystemie, w tym
skrętu powierzchniowego z G3/G8/G9 i widma Laplasjanu Möbiusa, punkt 7),
[`TIMDR_Branch_Specification.md`](./TIMDR_Branch_Specification.md)
(formalna specyfikacja trzech gałęzi TIMDR — źródło prawdy dla
podziału M/S, G, K), [`../GLOSSARY_EN_PL.md`](../GLOSSARY_EN_PL.md) (kanoniczne nazwy
"skręt powierzchniowy" i rozgraniczenie od pozostałych sześciu znaczeń
skrętu oraz od pozostałych trzech znaczeń rezonansu),
[`../geometry/TIMDR_GResonance_Operator.md`](../geometry/TIMDR_GResonance_Operator.md)
(pełny opis operatora G-Rezonans z G5: konstrukcja, testy, status
walidacji, uczciwe ograniczenia), [`../geometry/TIMDR_Trefoil_ResonanceModel.md`](../geometry/TIMDR_Trefoil_ResonanceModel.md)
(pierwotny prototyp dla trójwęzła, przed podniesieniem do G5),
[`../geometry/TIMDR_Mobius_Laplacian_Spectrum.md`](../geometry/TIMDR_Mobius_Laplacian_Spectrum.md)
(widmo Laplasjanu na wstędze Möbiusa, dopisek powyżej).
