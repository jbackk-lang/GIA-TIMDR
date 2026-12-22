# TIMDR Branch Specification — formalna specyfikacja trzech gałęzi TIMDR

**Status:** dokument-indeks, źródło prawdy dla podziału "co formalnie
znaczy TIMDR" w tym repo. Nie definiuje niczego nowego matematycznie —
zbiera w jednym miejscu to, co już istnieje w `Axioms_S_TIMDR_Signal.md`,
`Axioms_G_TIMDR_Geometry.md` i `Axioms_K_TIMDR.md`, i jawnie rozdziela
semantykę wspólnych słów ("skręt", "rezonans", "anomalia") między
trzema gałęziami. W razie sprzeczności między tym dokumentem a
aksjomatami źródłowymi, aksjomaty źródłowe wygrywają — ten dokument ma
być zawsze aktualizowany razem z nimi, nie odwrotnie.

**Zasada nadrzędna (obowiązuje wszystkie trzy gałęzie):** gałęzie NIE są
rozszerzeniami ani szczególnymi przypadkami siebie nawzajem na poziomie
aktualnych operatorów i typów matematycznych. Wspólne słowo może nazywać
różne obiekty w różnych domenach. Nie oznacza to ontologicznej
niezależności gałęzi: nadrzędne relacje struktury, geometrii, przejawów
sygnałowych, następstwa i informacji określa
[Axioms_0_Primary_Structure_Signal_Information.md](./Axioms_0_Primary_Structure_Signal_Information.md).

---

## Warstwa nadrzędna — struktura, geometria, sygnał i informacja

Nadrzędne założenia ontologiczne i definicje pojęć zapisano w [Axioms_0_Primary_Structure_Signal_Information.md](./Axioms_0_Primary_Structure_Signal_Information.md). Gałęzie M/S, G i K poniżej są **projekcjami domenowymi** tego szerszego ujęcia, a nie wyczerpującą definicją wszystkich fizycznych przejawów sygnałowych. Rozdzielenie gałęzi oznacza odrębność ich typów matematycznych i operatorów; nie oznacza, że geometria, sygnały i informacja są w rzeczywistości niezależnymi bytami. Każdy most między formalizmami nadal wymaga jawnego odwzorowania i walidacji.

**Hierarchia pojęciowa:** struktura rzeczywistości → relacje geometryczne → ruch/zmiana → przejawy sygnałowe → następstwo czasowe → informacja rozróżnialna i zarejestrowana. Liczby opisują relacje i pomiary; nie ustanawiają ich.

---

## Gałąź M/S — sygnałowa

- **Domena:** dyskretny szereg czasowy \(x: T \to \mathbb{R}^d\), \(x
  \in \ell^\infty(T,\mathbb{R}^d)\) (Aksjomat 1).
- **Obiekty podstawowe:** sygnał \(x\), próg \(\mu_i \pm 2\sigma_i\)
  kalibrowany na żywo, okno jako operator (\(W_k\) przesuwne vs. \(P_k\)
  partycja, Aksjomat 10), hipoteza \(H\) z odciskiem SHA-256
  (Aksjomat 6), przestrzeń metryk \(\mathcal{M}\), funkcjonał testowy
  \(T: \mathcal{M}\times\mathcal{P}(\mathcal{X})\times\mathcal{P}(\mathcal{X})\to\mathbb{T}\)
  (Aksjomat 13).
- **Operatory:**
  - `anomalia` \(\mathbb{A}_i(x_i)(t) = \mathbb{1}[|x_i(t)-\mu_i|>2\sigma_i]\) (Aksjomat 2)
  - `rezonans sygnałowy (M)` \(\mathcal{R}_{\text{sig}}(x)(t) = \mathbb{1}[\sum_i \mathbb{A}_i(x_i)(t) \geq K]\) — koincydencja progowa (Aksjomat 3)
  - `skręt sygnałowy` — odwrócenie znaku lokalnego nachylenia regresji, próg \(1.5\sigma_\beta\) (Aksjomat 4)
  - `efekt jako operator` \(E: (\text{próbki},\text{próbki}) \to \mathbb{R}\times[-1,1]\), \(e_0=(0,0)\) (Aksjomat 11)
  - generatory kontroli jako próbniki rozkładów \(D_{\text{pos}}, D_A, D_B\), moc kontroli policzalna Monte Carlo (Aksjomat 12)
- **Aksjomaty:** 13 — `Axioms_S_TIMDR_Signal.md` (numeracja 1-13,
  status: 1,2,3,5 dowiedzione formalnie i/lub zwalidowane empirycznie;
  6-13 to działający kod, nie propozycja).
- **Status empiryczny:** jedyna gałąź z realną walidacją na
  rzeczywistych danych — permutacyjny test rezonansu M na
  Krakow_Centrum, wynik honestly inconclusive (p=1.0 z powodu zerowej
  mocy, nie potwierdzonego braku efektu), kontrola pozytywna
  potwierdziła sprawność metodyki (p≈0.0002).
- **Pliki źródłowe:** `Axioms_S_TIMDR_Signal.md`,
  `TIMDR-Math-Formalism/timdr_formalism/pipeline.py`,
  `TIMDR-Math-Formalism/docs/PROTOCOL.md`,
  `TIMDR-Math-Formalism/docs/REAL_DATA_VALIDATION.md`,
  `Resonance_M_Operator_Empiryczny.md`, `timdr-signal-framework` (skill,
  §1-§3 wersji zawężonej do GIA-TIMDR). Osobno, w tym samym repo:
  `timdr_formalism/{gs_matrix,theta_bifurcation,signal_class,signal_meta_bridge}.py`
  + `docs/SG_COUPLING_PHASE_DIAGRAM.md` + `docs/theory/Signal_Classes.md`
  — pipeline sygnałowy SG-Coupling/Θ_bif/klasy I-II-III (od 2026-09-12
  zamknięty w `MetaState`/faza systemu przez `signal_meta_bridge.py` —
  patrz sekcja "Gałąź META-DYNAMICS" niżej, siódma domena), ARCHITEKTONICZNIE
  ODRĘBNY od `pipeline.py`/`PROTOCOL.md` powyżej (ten pierwszy pyta "w
  jakim reżimie pracuje sygnał", ten drugi "czy hipoteza o nim jest
  matematycznie sensowna") — patrz sekcja "Warstwa meta" niżej po pełne
  rozróżnienie. Most `MC_{M/S↔G}` #1 (tłumienie trybu zerowego `Z0` vs
  koherencja topologiczna `G_i`, gałąź G) testowany na realnych danych
  2026-09-17 i **USTALONY (diagnostyka)** (silny na łożyskach, częściowy
  na sejsmice, brak na BTC — zakres wyniku bez zmian od pierwotnego
  testu, patrz "Słownik statusów mostów kandydujących" niżej w tym
  dokumencie) — pełny opis w sekcji "Gałąź G" wyżej i w
  `Axioms_S_TIMDR_Signal.md`.
- **Czym NIE jest:** rozszerzeniem gałęzi K (rezonans modalny to inny
  operator — wyrównanie częstotliwości/fazy, nie koincydencja progowa)
  ani gałęzi G (skręt sygnałowy to odwrócenie trendu w czasie, nie
  zmiana normalnej powierzchni).

---

## Gałąź G — geometryczna

- **Domena:** trójwymiarowa przestrzeń euklidesowa \(\mathbb{R}^3\) i
  klasa dopuszczalnych powierzchni \(S \subset \mathbb{R}^3\), lokalnie
  homeomorficznych z dyskiem, z polem normalnych \(n:S\to\mathbb{S}^2\)
  określonym p.w. (Aksjomat G1).
- **Obiekty podstawowe:** trójkąt \(\Delta=(A,B,C)\) jako minimalna
  jednostka asymetrii (Aksjomat G2), pole normalnych \(n(p)\), operator
  kształtu (Weingarten) \(S_p: T_pS \to T_pS\), \(S_p(v)=-D_vn(p)\)
  (Aksjomat G9a) z jego dyskretną aproksymacją różnicą skończoną
  (Aksjomat G9b).
- **Operatory:**
  - `skręt powierzchniowy` \(T_S(p) = \|n(p+\Delta p)-n(p)\|\), operator
    częściowy \(T_S: S\times\mathbb{R}^3 \rightharpoonup [0,2]\)
    (Aksjomaty G3, G8)
  - związek z krzywizną: \(T_S(p) = F(W_S)(p,\Delta p) =
    \|\Delta p\|\cdot\|S_p(\widehat{\Delta p})\| + O(\|\Delta p\|^2)\)
    (Aksjomaty G4, G9c) — domknięty analitycznie, nie numerycznie
  - `G-Rezonans` \(\mathcal{R}_G\): widmo rezonansowe
    \((\{\omega_k\},\{Q_k\},A(\omega))\) zamkniętej krzywej z \(N\geq3\)
    węzłami sprzężenia, jako odpowiedź układu \(N\) tłumionych
    oscylatorów harmonicznych (macierze \(M,K,\Gamma\) z lokalnej
    krzywizny/torsji) na pobudzenie lokalne (Aksjomat G5) — domknięty
    numerycznie DLA \(N=3\) (trójwęzeł), nie zwalidowany empirycznie
  - **`Λ_G` — dyspersja krzywizny (dodane 2026-09-10)**:
    \(\Lambda_G(S) = \sigma_H/(\sigma_H+|\bar H|+\epsilon)\), gdzie
    \(H(p)\) to krzywizna średnia z operatora kształtu (G9b) po
    wszystkich wierzchołkach z pełnym 1-ringiem. Zbudowane w
    odpowiedzi na propozycję traktowania Λ z META-DYNAMICS jako rodziny
    operatorów per gałąź — pierwotny pomysł (parametr porządku pola
    KIERUNKÓW głównych krzywizny, analogia nematyczna do
    `circular_dispersion`) ODRZUCONY: kierunki główne żyją w LOKALNYCH
    bazach stycznych różnych dla każdego wierzchołka, więc uśrednianie
    kątów między nimi wymagałoby transportu równoległego (osobny,
    niezrobiony projekt) — zamiast tego użyto już istniejącej,
    koordynatowo-niezależnej wielkości skalarnej \(H(p)\). 0 = krzywizna
    stała (sfera/płaszczyzna/walec), →1 = silnie niejednorodna.
    Zwalidowane na syntetykach: sfera/walec ≈0, płaszczyzna z losowym
    szumem wysokości wyraźnie wyższe (6/6 testów, `timdr_geometry/
    weingarten.py::mean_curvature_dispersion`,
    `tests/test_curvature_dispersion.py`).
  - **Widmo Laplasjanu Möbiusa (dodane 2026-09-17)**: skręt jako warunek
    identyfikacji brzegowej \(u(s+\pi,-t)=u(s,t)\) definiujący dziedzinę
    zwykłego Laplasjanu \(\Delta u=u_{ss}+u_{tt}\) na cylindrze; przy
    Dirichlecie na \(t=\pm1\) widmo \(\lambda_{k,n}=k^2+(n\pi/2)^2\)
    ograniczone do par \((k\text{ parzyste},n\text{ nieparzyste})\) lub
    \((k\text{ nieparzyste},n\text{ parzyste})\). Zwalidowane dwiema
    niezależnymi metodami (forma zamknięta + dyskretyzacja 2D z jawną
    projekcją symetrii, 0.05–1.8% błędu na pierwszych 6 wartościach
    własnych). Siódme znaczenie "skrętu" (`TIMDR_Twists.md` punkt 7).

  - **Most `MC_{K↔G}` — widmo Möbiusa jako reguła selekcji częstotliwości
    modalnej `ω1` (kandydat 2026-09-17, przetestowany na realnych danych
    tego samego dnia).** Operator `MC_{K↔G}(k,n)=T(k,n)·(ω_{k,n}/ω_ref)`,
    `T(k,n)∈{0,1}` = dopuszczalność pary na kratownicy Möbiusa powyżej,
    `ω_ref` kalibrowane z tła (mediana `ω1` na 30 oknach negatywnych,
    seedy 1000-1029, przed dotknięciem danych testowych). Pełny opis
    operatora: `Axioms_K_TIMDR.md` i `Axioms_G_TIMDR_Geometry.md`
    (dopiski "most G↔K").
    - **Wyniki testów (3 domeny, 60 komórek siatki, 2026-09-17):** łożyska
      CWRU 24/30, sejsmika Ridgecrest 12/20, BTC/USD 0/10 — surowo
      36/60 "przeszło" test Manna-Whitneya (pozytywna vs negatywna klasa,
      pipeline `run_controls`).
    - **Ograniczenie, znalezione przez diagnozę NIEZALEŻNĄ od danych:**
      geometria samej kratownicy `(k,n)` (zakres `K_RANGE=(-6..6)`,
      `N_RANGE=(1..7)`) ma ~79% bazowy wskaźnik "trafień w dopuszczalny
      punkt" dla znormalizowanej częstotliwości `x=ω1/ω_ref` blisko 1
      (tam, gdzie z definicji `ω_ref` ląduje typowa wartość testowa) —
      wynika to z gęstości modów wokół stanu podstawowego `ω=π/2`, NIE z
      sygnału. Surowy wynik 36/60 jest więc w dużej mierze artefaktem
      konstrukcji kratownicy, nie dowodem struktury Möbiusa w danych.
    - **Status: NIE ustalony — odrzucony w obecnej formie.** Kandydat
      pozostaje niediagnostyczny na tej konfiguracji; brak próby
      dostrojenia po zobaczeniu wyniku (złamałoby to dyscyplinę
      anty-numerologii). Pełny wynik: `docs/geometry/PREREG_MOBIUS_
      COHERENCE_BRIDGES.md` (pre-rejestracja), `docs/geometry/RESULT_
      MOBIUS_COHERENCE_BRIDGES_REAL_DATA.md` (wynik + diagnoza),
      `core/mobius_kg_bridge.py` + `core/real_mobius_kg_bridge.py` (kod).

  - **Most `MC_{M/S↔G}` #1 — tłumienie trybu zerowego (`Z0`, gałąź M/S)
    vs koherencja topologiczna (`G_i`, gałąź G) (kandydat 2026-09-17,
    przetestowany na realnych danych tego samego dnia).** `Z0=μ²·T/
    (Eac+ε)` (pełna definicja: `Axioms_S_TIMDR_Signal.md`, dopisek
    "most M/S↔G #1"); `G_i` = znormalizowana kombinacja
    `winding_number`/`crossing_number`/`phase_winding` (te same metryki
    co `G-complexity` wyżej w tej sekcji, punkt 19 skilla). Operator
    ciągły `MC=w1·(1-Z0)+w3·(G_i/Gref)` (`w1=w3=0,5`, `Gref=1,0`,
    stałe niekalibrowane), binarny `MC=1[Z0<θ0]·1[G_i>θG]` (`θ0`,`θG`
    kalibrowane z tła, mediana rozkładu). Pełny opis: `Axioms_G_TIMDR_
    Geometry.md` i `Axioms_S_TIMDR_Signal.md` (dopiski "most M/S↔G #1").
    - **Wyniki testów (3 domeny, 240 komórek siatki: 4 metryki × 2 okna
      × 5 poziomów szumu, 2026-09-17):** łożyska CWRU — `G_i` 30/30
      (pełna separacja, efekt zawsze "duży"), `MC_continuous` 30/30,
      `Z0` 21/30, `MC_binary` 23/30; sejsmika Ridgecrest — `G_i` 10/20
      (kierunek niespójny między stacjami CLC/RIO), `Z0` 12/20,
      `MC_continuous` 9/20, `MC_binary` 5/20; BTC/USD — 0/40 we
      WSZYSTKICH czterech metrykach. Razem 140/240. Wynik zgodny z
      przewidywaniem zapisanym w pre-rejestracji PRZED testem (łożyska
      silny, sejsmika częściowy, BTC brak) — `G_i` na łożyskach
      SILNIEJSZY niż oryginalny wynik winding/crossing/phase_winding z
      punktu 19 (123/150).
    - **Ograniczenia:** (1) `MC_continuous` zakłada `Z0∈[0,1]`, ale `Z0`
      jest z definicji nieograniczone (rzędu 20-39 na sejsmice) —
      domenowo zależne zniekształcenie formuły, odziedziczone z
      pierwotnej propozycji, nienaprawione po zobaczeniu wyniku; (2)
      `G_i` dziedziczy znaną, wcześniej udokumentowaną (punkt 19 skilla)
      słabość na NAIWNEJ konstrukcji syntetycznej (szum biały ma większą
      złożoność geometryczną embeddingu niż sygnał periodyczny) —
      zweryfikowane jako oczekiwany wynik negatywny w testach
      syntetycznych (`tests/test_zero_mode_topology_bridge.py`), NIE
      wpływa na wynik realny powyżej; (3) klasy pozytywna/negatywna we
      wszystkich 3 domenach ustalone NIEZALEŻNIE od metryki (etykiety
      CWRU, znacznik czasu mainshocku, podział std bloku BTC) — metryka
      NIGDY nie testowana jako selektor, tylko jako diagnostyka na już
      wybranym podziale (ten sam status co pozostałe metryki tej
      rodziny mostów, patrz punkt 19 skilla i lekcja G-Rezonansu,
      Aksjomat G5f).
    - **Status: USTALONY (diagnostyka)** (podniesiony z "częściowo
      ustalony" 2026-09-18, na wyraźną prośbę użytkownika — patrz
      "Słownik statusów mostów kandydujących" niżej w tym dokumencie po
      pełną definicję tieru i uzasadnienie różnicy względem pełnego
      "ustalony"). Kandydat spełnia wszystkie sześć kryteriów tieru: (1)
      pre-rejestracja `w1/w3/θ0/θG` PRZED danymi testowymi
      (`PREREG_MOBIUS_COHERENCE_BRIDGES.md`), (2) kontrole
      pozytywna+negatywna na syntetyce
      (`tests/test_zero_mode_topology_bridge.py`, 13 testów), (3) wynik
      na realnych danych zgodny z przewidywaniem sprzed testu, (4) test
      przenośności na 3 niezależnych domenach (łożyska/sejsmika/BTC),
      (5) jawnie spisane ograniczenia (patrz wyżej — dystorsja
      `MC_continuous`, dziedziczona słabość `G_i`), (6) jawna
      klasyfikacja diagnostyka-nie-selektor. **Realny, powtarzalny efekt
      diagnostyczny na 2 z 3 domen (silny na łożyskach, częściowy na
      sejsmice), zerowy na trzeciej (BTC) — ten zakres NIE znika wraz z
      podniesieniem statusu, jest jego integralną częścią.** Tier
      "USTALONY (diagnostyka)" jest świadomie węższy niż pełne
      "ustalony": NIE wymaga niezależnej replikacji (powtórzenia tego
      samego testu na świeżych danych) ani teoretycznego uzasadnienia
      analogicznego do transformaty Fouriera — oba te elementy wciąż
      brakują i są warunkiem ewentualnego dalszego podniesienia statusu.
      To pierwszy stabilny most 2-gałęziowy w rodzinie mostów
      Möbiusowych, spełniający ten tier. Pełny wynik: `docs/
      geometry/PREREG_MOBIUS_COHERENCE_BRIDGES.md`, `docs/geometry/
      RESULT_MOBIUS_COHERENCE_BRIDGES_REAL_DATA.md`, `core/zero_mode_
      topology_bridge.py` + `core/real_zero_mode_topology_bridge.py`.
- **Aksjomaty:** 10 — `Axioms_G_TIMDR_Geometry.md` (G1-G10; G1-G3
  mają wzory już używane gdzie indziej w repo, G4 nazywa związek z
  Weingartenem, G5 definiuje operator G-Rezonans (zaktualizowane —
  wcześniej jawnie stwierdzał brak), G6 rozdziela od M/K, G7 ustala
  status, G8-G9 domykają analitycznie związek skrętu z krzywizną, G10
  formalizuje parametr redukcji/rozwinięcia obwiedni trójkąta).
- **Status empiryczny:** koncepcyjna (Aksjomat G7) — \(W_S\) jest teraz
  zaimplementowana numerycznie i przetestowana (`TIMDR-Geometry-Formalism`,
  102/102 testów zweryfikowanych 2026-09-19, patrz G7c) na siatkach o znanej
  analitycznie krzywiźnie (płaszczyzna/sfera/walec); pierwszy test na
  REALNEJ (nie syntetycznej) geometrii — B4-Kitchen (dopisek w
  `Axioms_G_TIMDR_Geometry.md`) — dał werdykt SUPPORTED w trzeciej
  iteracji metodologicznej (v0.3, Brownie, rho=0.0708). **2026-09-19,
  ten sam dzień: druga, niezależna sesja (Eggs, ten sam uczestnik S13,
  inny przepis) powtórzyła SUPPORTED zamrożoną metodą bez żadnych zmian
  (rho=0.1249, p≈4e-5, silniejszy sygnał niż Brownie), tym razem bez
  zastrzeżenia "trzecia próba na tych samych danych" (zupełnie osobny
  zbiór).** Zaktualizowana klasyfikacja: **SUPPORTED wewnątrz-osobniczo
  (2/2), NIE ustalone międzyosobniczo** — CMU Kitchen Capture ma
  przekonwertowany mocap AMC/ASF wyłącznie dla Subject 13, więc
  prawdziwa replika międzyosobnicza pozostaje niewykonalna z tego zbioru
  bez samodzielnej konwersji surowego Vicon innego uczestnika. Brak
  walidacji empirycznej pozostaje w mocy dla \(\mathcal{R}_G\) (mimo że
  jest już zaimplementowany i przetestowany numerycznie dla \(N=3\) —
  patrz G5f); wymagania do pełnej teorii matematycznej wypisane wprost w
  G7c.
- **Pliki źródłowe:** `Axioms_G_TIMDR_Geometry.md`,
  `Resonance_M_Operator_Empiryczny.md` §6, `TIMDR_Twists.md` (definicja
  skrętu powierzchniowego wśród pięciu), główny `README.md` sekcje
  o modelu trójkąta / Möbius / tetroidzie, `core/geometric_resonance_operator.py`
  + `core/trefoil_resonance_model.py` + `TIMDR_GResonance_Operator.md`,
  `core/b4_kitchen_run*.py` + `docs/geometry/PREREG_B4_KITCHEN_v0.2/v0.3.md`
  + `docs/geometry/RESULT_B4_KITCHEN_v0.2/v0.3.md` (pierwszy realny test
  \(W_S\), patrz dopisek "B4-Kitchen" w `Axioms_G_TIMDR_Geometry.md`),
  `docs/geometry/B3_KITCHEN_PREREG_EGGS_v0.1.md` + `docs/geometry/
  b4_kitchen_manifest_eggs.json` + `docs/geometry/RESULT_B4_KITCHEN_EGGS_v0.1.md`
  + `core/b4_kitchen_run_eggs.py` (replika na innym przepisie tego samego
  uczestnika, SUPPORTED, patrz podsekcja "Replika Eggs" w dopisku
  "B4-Kitchen" w `Axioms_G_TIMDR_Geometry.md`)
  (operator G-Rezonans, G5), osobne repo `TIMDR-Geometry-Formalism`
  (`timdr_geometry/weingarten.py` — numeryczna implementacja G8-G9:
  dyskretny operator kształtu, testy na płaszczyźnie/sferze/walcu/
  zbieżności siatki; nieuruchomione w sesji, w której powstały; ten sam
  plik zawiera też `Λ_G`/`mean_curvature_dispersion`, dodane
  2026-09-10, 6/6 testów potwierdzonych w sandboxie),
  `docs/geometry/TIMDR_Mobius_Laplacian_Spectrum.md` + PDF źródłowy
  (widmo Laplasjanu Möbiusa, dodane 2026-09-17), `core/mobius_kg_bridge.py`
  + `core/real_mobius_kg_bridge.py` (most `MC_{K↔G}`, odrzucony),
  `core/zero_mode_topology_bridge.py` + `core/real_zero_mode_topology_
  bridge.py` (most `MC_{M/S↔G}` #1, USTALONY jako diagnostyka), `docs/geometry/
  PREREG_MOBIUS_COHERENCE_BRIDGES.md` + `docs/geometry/RESULT_MOBIUS_
  COHERENCE_BRIDGES_REAL_DATA.md` (pre-rejestracja i wynik obu mostów).
- **Czym NIE jest:** rozszerzeniem gałęzi M/S (obiekty G nie są
  elementami przestrzeni sygnałów \(x:T\to\mathbb{R}^d\) — Aksjomat
  G6a) ani gałęzi K — \(\mathcal{R}_G\) (G5) nie jest szczególnym
  przypadkiem rezonansu modalnego (inna domena: krzywa z węzłami
  mechanicznymi, nie moduły falowe na przestrzeni topologicznej,
  Aksjomat G6b).

---

## Gałąź K — modalna

- **Domena:** przestrzeń topologiczna \(T=(X,\tau)\) (Aksjomat 1);
  konfiguracje informacyjne \(I: T \to \mathcal{I}\) generujące
  modalności falowe.
- **Obiekty podstawowe:** modalności \(M = \mathcal{M}(I) =
  \{(f_i,\phi_i,A_i)\}\) — trójki częstotliwość/faza/amplituda
  (Aksjomat 3); superpozycja interferencyjna \(I(t) = \sum_i A_i
  \sin(2\pi f_i t + \phi_i)\) (Aksjomat 4); hierarchia warstw
  rezonansowych \(R_1 \subseteq R_2 \subseteq \dots \subseteq R_n\)
  (Aksjomat 8).
- **Operatory:**
  - `rezonans modalny` — wyrównanie parametrów modalnych:
    \(|f_i-f_j|<\varepsilon_f \land |\phi_i-\phi_j|<\varepsilon_\phi\)
    (Aksjomat 5)
  - `R = 𝓡(I(t))` — rezonans jako operator na sygnale interferencyjnym,
    tworzy stabilne struktury (Aksjomat 6)
  - `E = 𝓔(R,T)` — właściwości emergentne z konfiguracji rezonansowych
    (Aksjomat 7)
  - przejście między warstwami \(R_{k+1}=F(R_k)\), spójność całości
    \(\bigcap_k R_k \neq \varnothing\) (Aksjomaty 9-10)
  - **`Λ_K`, `τ_K` — dyspersja fazowa i jej tempo (dodane 2026-09-10)**:
    \(\Lambda_K(t) = 1-\lvert\text{mean}_i(e^{i\theta_i(t)})\rvert\),
    gdzie \(\theta_i(t)\) to faza chwilowa modalności \(i\) (Aksjomat 4).
    W przeciwieństwie do próby w gałęzi G (odrzuconej z powodu braku
    wspólnego układu odniesienia), TUTAJ wszystkie modalności dzielą
    JEDEN globalny okrąg fazowy — więc to jest DOSŁOWNIE ten sam obiekt
    matematyczny co `circular_dispersion` w Quantum-Lattice i
    `wind_direction_coherence` w Synoptyk-v3, nie tylko analogia.
    \(\tau_K(t,\Delta t) = \lvert\Lambda_K(t+\Delta t)-\Lambda_K(t)\rvert/\Delta t\).
    Nietrywialna dynamika: mimo że modalności są monochromatyczne
    (Aksjomat 3, stałe f/φ), \(\Lambda_K(t)\) OSCYLUJE w czasie dla
    układów wielu częstości (dudnienie) — zerowe TYLKO analitycznie, gdy
    wszystkie \(f_i\) są równe. Zwalidowane: 8/8 testów, w tym kontrola
    analityczna \(\tau_K\equiv0\) dla równych częstości
    (`timdr_modal/phase_sync.py::modal_phase_dispersion`,
    `modal_phase_tempo`, `tests/test_phase_dispersion.py`).
- **Aksjomaty:** 10 — `Axioms_K_TIMDR.md` (numeracja 1-10).
- **Status empiryczny (zaktualizowane 2026-09-19 — poprzedni wpis "brak
  realnej walidacji" był NIEAKTUALNY):** DWA realne testy istnieją w
  `TIMDR-Modal-Formalism`. (1) `real_data_validation.py` — sejsmometryczny,
  dwie stacje Ridgecrest 2019 jako modalności, permutacyjny p-value +
  kontrola pozytywna, wynik uczciwie niejednoznaczny z powodu bardzo małej
  próby (~36 okien). (2) `docs/PREREG_K_MARS_DAS_v0.1.md` +
  `docs/RESULT_K_MARS_DAS_v0.1.md` (2026-09-19) — PIERWSZY test na
  prawdziwym sygnale ŚWIATŁOWODOWYM: MARS/SeaFOAM DAS, 52 km podmorski
  kabel telekomunikacyjny, dwa kanały (skrajne końce ~14.8 km, reguła
  geometryczna zamrożona przed pobraniem) jako modalności. Kontrola
  pozytywna działa (p≈0.0005), test główny **NOT SUPPORTED** (p=0.365) —
  uczciwy wynik negatywny, jedna próba, jedna para kanałów, brak testu
  przenośności. **v0.2 (poprawka doboru kanałów, ten sam dzień)**: v0.1
  użył skrajnych końców kabla jednokierunkowego (~14,8 km), co wprowadzało
  niedopasowanie czasowe okien z powodu opóźnienia propagacji fali
  (zdiagnozowane przez użytkownika) — v0.2 użył bliskich kanałów (36,4 m,
  powyżej długości bazy pomiarowej, poniżej progu opóźnienia), wynik
  **NOT SUPPORTED jeszcze mocniej** (0/60 okien, p=1.0) — poprawka nie
  ujawniła ukrytego rezonansu, wzmacnia wniosek negatywny. (3)
  `docs/PREREG_K_GRID_FREQ_v0.1.md` + `docs/RESULT_K_GRID_FREQ_v0.1.md`
  (2026-09-19) — TRZECI test, na częstotliwości sieci elektroenergetycznej
  (Jumar i in., KIT, arXiv:2006.01771): Lizbona (PT) vs Stambuł (TR),
  ~3400 km, oba w tym samym obszarze synchronicznym Continental Europe —
  fizycznie NAJSILNIEJ umotywowany kandydat spośród wszystkich testów K
  dotąd, bo częstotliwość sieci AC jest z definicji aktywnie wyrównywana
  w całym obszarze synchronicznym. Okno 600 s (konwencja literatury
  oscylacji międzyobszarowych), 398 okien z najdłuższego ciągłego
  odcinka poprawnej jakości (66.4 h). Wynik: **INCONCLUSIVE** — NIE z
  powodu braku sygnału: 384/398 okien (96.5%) miało DOKŁADNIE równą
  częstotliwość szczytową PT/TR, ale kalibracja `eps_f` (metoda
  percentylowa) zdegenerowała się do `0.0` (bo siatka FFT przy 600 s ma
  tylko ~10-11 możliwych wartości), co przez ostrą nierówność w
  `is_resonant()` unieważniło nawet kontrolę pozytywną (kanał sparowany
  sam ze sobą). Sugestywne, ale nie przeszło przez bramkę kontrolną —
  zdiagnozowane i zgłoszone jawnie, nie ukryte ani nie naprawione w
  miejscu (wymaga nowej prerejestracji v0.2 per zasada anty-tuningu).
  **v0.2 (poprawka kalibracji, ten sam dzień)**: zero-padding FFT 16×
  (drobniejsza siatka częstotliwości), by usunąć masę punktową w
  rozkładzie `|Δf|`. Przewidywanie z prerejestracji v0.2 **sfałszowane**
  — odsetek dokładnych wiązań spadł tylko nieznacznie (96.5%→94.7%),
  kontrola pozytywna wciąż nie przechodzi, wciąż **INCONCLUSIVE**.
  Głębsza diagnoza: PT i TR trafiają w ten sam dominujący bin FFT w
  94.7% okien mimo ~50 kandydujących binów (losowo oczekiwane ~2%) —
  sugestywna silna zgodność widmowa, niezgłaszalna jako potwierdzenie,
  bo test mierzy ciągłą bliskość, nie dyskretną identyczność. Naprawa
  wymaga przeprojektowania samej statystyki (nie kolejnego parametru).
  **v0.3 (nowa statystyka — korelacja krzyżowa, decyzja użytkownika po
  przedstawieniu opcji, ten sam dzień)**: zamiast `(f,φ,A)`+`is_resonant()`,
  korelacja Pearsona zero-lag między odtrendowanymi oknami PT/TR.
  Wynik: `mean(r_w)=0.90` (mediana 0.91), z=78 względem null
  permutacyjnego, p=0.0005, kontrola pozytywna czysta —
  **SUPPORTED, pierwszy potwierdzony realny wynik gałęzi K w tym repo**.
  Kluczowe zastrzeżenie: domena (częstotliwość AC w obszarze
  synchronicznym) wybrana WŁAŚNIE dlatego, że fizyka energetyki a priori
  gwarantuje wyrównanie — wynik potwierdza, że formalizm K poprawnie
  wykrywa ZNANE zjawisko, gdy jest fizycznie zagwarantowane, nie
  odkrycie nowego rezonansu w otwartej hipotezie (Ridgecrest/MARS DAS
  pozostają bez zmian). Nie spełnia kryteriów "ustalony (diagnostyka)"
  (brak syntetycznej kontroli, jedna para lokalizacji, brak repliki).
  Gałąź K ma
  teraz TĘ SAMĄ kategorię statusu co M/S i G:
  częściowo zwalidowana empirycznie (realne dane: dwa honest negative,
  dwa honest inconclusive z nazwanym mechanizmem, i TERAZ jeden honest
  SUPPORTED z jawnie ograniczoną interpretacją) — pierwsza gałąź obok G
  (B4-Kitchen) z realnym wynikiem pozytywnym, choć wciąż słabiej niż
  M/S czy G pod względem liczby i różnorodności testów oraz replikacji.
- **Pliki źródłowe:** `Axioms_K_TIMDR.md`, `Operators_N_TIMDR.md`
  (operatory dla domeny modalnej, w tym skręt topologiczny τ),
  `TIMDR-Modal-Formalism/timdr_modal/phase_sync.py` (`Λ_K`/`τ_K`
  dodane 2026-09-10, `modal_phase_dispersion`/`modal_phase_tempo`, 8/8
  testów potwierdzonych w sandboxie, w tym kontrola analityczna),
  `TIMDR-Modal-Formalism/timdr_modal/real_data_validation.py` (Ridgecrest,
  sejsmometryczny), `TIMDR-Modal-Formalism/docs/PREREG_K_MARS_DAS_v0.1.md`
  + `RESULT_K_MARS_DAS_v0.1.md` (MARS/SeaFOAM, światłowodowy, NOT
  SUPPORTED), `docs/PREREG_K_MARS_DAS_v0.2.md` + `RESULT_K_MARS_DAS_v0.2.md`
  (bliskie kanały, NOT SUPPORTED mocniej), `docs/PREREG_K_GRID_FREQ_v0.1.md`
  + `RESULT_K_GRID_FREQ_v0.1.md` (sieć elektroenergetyczna PT-TR,
  INCONCLUSIVE, zdegenerowana kalibracja), `docs/PREREG_K_GRID_FREQ_v0.2.md`
  + `RESULT_K_GRID_FREQ_v0.2.md` (poprawka zero-padding, przewidywanie
  sfałszowane, wciąż INCONCLUSIVE), `docs/PREREG_K_GRID_FREQ_v0.3.md`
  + `RESULT_K_GRID_FREQ_v0.3.md` (nowa statystyka — korelacja krzyżowa,
  **SUPPORTED**, pierwszy potwierdzony realny wynik gałęzi K).
  Most `MC_{K↔G}` (widmo Laplasjanu Möbiusa jako reguła selekcji
  `ω1`) testowany na realnych danych 2026-09-17 i **odrzucony w
  obecnej formie** (artefakt geometrii kratownicy, nie sygnał) — pełny
  opis w sekcji "Gałąź G" wyżej i w `Axioms_K_TIMDR.md`.
- **Czym NIE jest:** rozszerzeniem gałęzi M/S (rezonans modalny to
  wyrównanie częstotliwości/fazy, nie koincydencja progowa amplitud w
  czasie — jawnie rozróżnione w Axioms_S Aksjomat 3) ani gałęzi G
  (moduły \((f,\phi,A)\) nie są punktami powierzchni ani polem
  normalnych).

---

## Gałąź META-DYNAMICS — agregatowa (Λ-τ-ρ-J)

**Dodane 2026-09-10** — ta gałąź istniała już od dawna jako działający
kod uruchomiony w sześciu niezależnych domenach, ale nigdy nie była
formalnie opisana obok M/S, G, K w tym dokumencie ani w
`TIMDR_Twists.md`/`GLOSSARY_EN_PL.md`. Dodana w odpowiedzi na
propozycję użytkownika, żeby traktować Λ/τ/ρ/J (i pochodne od nich
sygnały) jako **rodzinę operatorów agregatowych**, dokładnie tak jak
`TIMDR-Geometry-Formalism` potraktował krzywiznę: nie jedną wielkość,
tylko rodzinę operatorów, z których każdy działa w swojej domenie, ale
dzieli wspólną strukturę matematyczną (stan 4-wymiarowy + operator
ewolucji `M=dS/dt` + klasyfikacja fazy na podstawie `magnitude(M)`).

- **Domena:** dowolny system, dla którego można w każdym kroku czasowym
  policzyć CZTERY zagregowane liczby (nie surowy szereg 1D jak w M/S,
  nie punkt/siatkę 3D jak w G, nie moduły falowe jak w K) — jeden
  `MetaState(Λ,τ,ρ,J) ∈ ℝ⁴` per krok.
- **Obiekty podstawowe:**
  - `MetaState(Λ,τ,ρ,J)` — stan pola na poziomie meta (`core_meta/meta_state.py`,
    `TIMDR-META-DYNAMICS`): Λ = **struktura**, τ = **transformacja**, ρ =
    **anomalia**, J = **operator punktowy**. Tych czterech nazw NIE należy
    mylić z żadnym innym Λ/τ/ρ/J użytym gdzie indziej w tym ekosystemie —
    to jest niezależna, samodzielna definicja tej gałęzi (patrz
    rozgraniczenie τ poniżej).
  - Operator ewolucji `M = d/dt(Λ,τ,ρ,J)` (`core_meta/meta_operator_M.py`,
    klasa `MetaOperatorM`), `magnitude(M) = Σ|składowa|`,
    `classify_phase(M) ∈ {"stabilna","przejściowa","krytyczna"}` z
    progami 0.1/1.0 — jawnie oznaczonymi jako **arbitralne/nieskalibrowane**
    na żadnej konkretnej domenie (patrz status empiryczny niżej).
- **Operatory (rodzina konkretnych instancji, jedna per domena — wzorem
  rodziny operatorów krzywizny w Geometry Formalism):** każda z sześciu
  domen mapuje własny stan na `MetaState` przez własny `meta_adapter.py`,
  z WŁASNYMI, udokumentowanymi w danym repo definicjami Λ/τ/ρ/J —
  ta gałąź NIE narzuca jednego wzoru, tylko wspólny KSZTAŁT (4 liczby +
  operator ewolucji). Przykład w pełni udokumentowany (najświeższy,
  `TIMDR-Quantum-Lattice/meta_adapter.py`):
  - Λ = **dyspersja fazowa** = `1 - |mean(exp(i·faza))|` po całej
    siatce (0 = kolaps/porządek, ~1 = fazy losowe) — ten sam wzór, co
    już używany gdzie indziej w tym repo do diagnozowania kolapsu.
  - τ = **tempo zmiany defektu** = średnie `|D(t)-D(t-1)|` po całej
    siatce, znormalizowane globalnym progiem (mediana+k·MAD z okna
    kalibracyjnego).
  - ρ = **hotspoty** = frakcja komórek z `D > próg_anomalii`.
  - J = **kanał rezonansu** = frakcja komórek z `|R| > próg_rezonansu`
    — ŚWIADOMIE nieaddytywny z ρ (dodanie wprost, `Ω=D+|R|`, zostało
    przetestowane w innym miejscu tego repo i ODRZUCONE jako niszczące
    sygnał lokalizacji hotspotów; J wchodzi do wspólnego wyniku
    WYŁĄCZNIE przez `magnitude(M)` na pochodnych, nigdy przez sumę
    surowych poziomów).
  - Pozostałe pięć domen (chronologicznie): finansowa
    (`analizator-gieldowy-v3/meta_dynamics_module.py`), pogodowa
    (`Synoptyk-v3/membrane/meta_adapter.py`), sejsmiczna
    (`TIMDR-Earthquake-Core/meta_adapter.py`), wibracje łożysk
    (`TIMDR-Industrial-Predict/bearing_meta_adapter.py`), starzenie
    sieci energetycznej (`TIMDR-Grid-Monitor/meta_adapter.py`) — każda
    z własnym, jawnie udokumentowanym mapowaniem Λ/τ/ρ/J na wielkości
    fizyczne tej domeny, nieidentycznym ze wzorami Quantum-Lattice
    powyżej.
  - **Siódma domena (2026-09-12), pierwsza z tego repo/gałęzi M/S**:
    `TIMDR-Math-Formalism/timdr_formalism/signal_meta_bridge.py` —
    domyka łańcuch `sygnał → SG-Coupling → Θ_bif → klasa I/II/III →
    MetaState → faza systemu`, zlecony wprost przez użytkownika. W
    odróżnieniu od pozostałych sześciu domen (agregacja PO PRZESTRZENI,
    np. po komórkach siatki), tu nie ma przestrzeni — agregacja jest PO
    OKNIE CZASOWYM (partycja rozłączna). `ρ` = frakcja kroków w oknie
    sklasyfikowanych jako Klasa III (zależne od `β`), `J` = średnia
    względna wielkość `N(t)=S_down·S_up` znormalizowana do własnego
    maksimum w oknie (zależne od `N`, CELOWO inna wielkość źródłowa niż
    `ρ`, żeby korelacja między kanałami była wynikiem empirycznym, nie
    tautologią z konstrukcji). Wynik, ten sam wzorzec co w pozostałych
    sześciu domenach: **mechanizm działa** (mean(ρ) i mean(J) wyraźnie
    wyższe w trybie twardym niż miękkim, kierunek zgodny z intuicją),
    ale **próg "krytyczna" (`magnitude(M)≥1.0`) nie rozdziela reżimów**
    (identyczna liczba okien w obu trybach) — progi 0.1/1.0 pozostają
    nieskalibrowane na tej skali, dokładnie jak w Quantum-Lattice. Pełne
    liczby: `TIMDR-Math-Formalism/docs/theory/Signal_Classes.md`, sekcja
    "Integracja z MetaState".
  - Warstwa walidacji NIEZALEŻNA od pojedynczej domeny:
    `TIMDR-Math-Formalism/timdr_formalism/meta_validator.py` — pięć
    obszarów sprawdzeń (kształt/zakres, izolacja kanałów przez
    korelację Spearmana, diagnostyka progów fazy, porównanie reżimów
    Manna-Whitneya+Kołmogorowa-Smirnowa, stabilność fazy, spójność
    między przebiegami) działających na SUROWYCH liczbach `MetaSeriesData`,
    bez zależności od żadnej konkretnej domeny — analogicznie do tego,
    jak `pipeline.py` służy całej gałęzi M/S, nie jednemu repo.
- **Aksjomaty:** BRAK sformalizowanego zestawu aksjomatów (w
  odróżnieniu od M/S=13, G=10, K=10) — ta gałąź istnieje jako
  DZIAŁAJĄCY KOD w sześciu repo plus jeden uniwersalny walidator, nie
  jako spisany zestaw aksjomatów. To jest jawna, uczciwie nazwana luka,
  nie przeoczenie — analogicznie do tego, jak Aksjomat G7 jawnie
  nazywał brak implementacji numerycznej gałęzi G, zanim
  `TIMDR-Geometry-Formalism` ją dostarczył.
- **Status empiryczny:** mieszany, per domena, ZAWSZE z uczciwie
  zgłoszonym wynikiem negatywnym gdzie wystąpił. Przykład najpełniej
  udokumentowany (Quantum-Lattice): kontrola pozytywna (kolaps
  `helix_mode="original"`) wykazała statystycznie istotną różnicę
  `magnitude(M)` między aktywną a osiadłą fazą (Mann-Whitney,
  p=7.3e-136) — mechanizm DZIAŁA — ale progi `classify_phase()`
  (0.1/1.0, przeniesione bez zmian z oryginalnego szkicu) nigdy się nie
  odpaliły na tej skali danych (max zaobserwowane magnitude ~0.03) —
  **mechanizm działa, progi nie są skalibrowane** — to rozróżnienie
  jest odtąd formalnym wymogiem tej gałęzi, nie tylko zaleceniem.
  Druga, niezależna weryfikacja tego samego wyniku:
  `meta_validator.py` zastosowany do tych samych danych Quantum-Lattice
  potwierdził rozdzielenie faz i ujawnił nowe, uczciwie zaraportowane
  zastrzeżenie (korelacja Λ-τ podczas aktywnego kolapsu, prawdopodobnie
  wspólny trend monotoniczny, nie błąd zduplikowanego sygnału).
- **Pliki źródłowe:** `TIMDR-META-DYNAMICS/core_meta/meta_state.py`,
  `core_meta/meta_operator_M.py`, sześć `*meta_adapter.py`/
  `meta_dynamics_module.py` w domenowych repo wymienionych wyżej,
  `TIMDR-Math-Formalism/timdr_formalism/meta_validator.py` (i jego
  testy), `jbackk-lang.github.io/KATEGORIE.md` (zbiorcza tabela
  wszystkich integracji tej gałęzi).
- **Czym NIE jest:** rozszerzeniem żadnej z pozostałych trzech gałęzi —
  `MetaState` nie jest elementem przestrzeni sygnałów `x:T→ℝᵈ` (M/S),
  nie żyje na powierzchni/siatce 3D (G), nie jest modułem
  częstotliwość/faza/amplituda (K); to CZWARTY, niezależny kształt
  obiektu matematycznego (wektor 4D + operator ewolucji), współdzielący
  z pozostałymi gałęziami wyłącznie OGÓLNY protokół numerologii/
  formalizmu (§2 skilla), nie żaden konkretny wzór.
- **Domenowe instancje NIE są osobnymi gałęziami.** Jawna odpowiedź na
  propozycję "Quantum-Lattice jako pełnoprawna gałąź": sześć repo
  wymienionych wyżej dzielą JEDEN kształt obiektu matematycznego
  (`MetaState` + `MetaOperatorM`) i jeden protokół walidacji
  (`meta_validator.py`) — różnią się TYLKO tym, jak fizyczne wielkości
  danej domeny są zmapowane na Λ/τ/ρ/J, dokładnie tak jak
  Krakow_Centrum i inne miasta są różnymi INSTANCJAMI gałęzi M/S, nie
  osobnymi gałęziami. Nowa gałąź byłaby uzasadniona tylko wtedy, gdyby
  jakaś domena wymagała INNEGO kształtu obiektu matematycznego (jak G
  różni się od M/S kształtem domeny: powierzchnia 3D zamiast szeregu
  1D) — żadna z sześciu instancji tego nie robi.
- **Sygnał pokrewny, ale formalnie OSOBNY (nie część tej gałęzi):**
  zespolony parametr porządku `Z(t) = mean(exp(i·faza))` (parametr
  porządku Kuramoto), użyty w `TIMDR-Quantum-Lattice` (dynamika faz
  siatki) i w `Synoptyk-v3/membrane/spectrum.py`
  (`wind_direction_coherence`, spójność kierunku wiatru) — to NIE jest
  kanał Λ/τ/ρ/J (choć w Quantum-Lattice `Λ` jest z niego wyprowadzone
  przez `1-|Z|`, `Z` samo w sobie niesie WIĘCEJ informacji: `arg(Z)`,
  czyli średnią fazę/kierunek, którego żaden z czterech kanałów
  META-DYNAMICS nie przenosi). Tematycznie bliższy duchowi gałęzi K
  (synchronizacja faz wielu oscylatorów/kierunków), ale sformalizowany
  innym wzorem niż wyrównanie częstotliwość/faza z Aksjomatu K5 — nie
  utożsamiany z rezonansem modalnym. Nie ma jeszcze własnego wpisu
  aksjomatycznego ani w `Axioms_K_TIMDR.md`, ani nigdzie indziej — jawnie
  odnotowane tutaj jako otwarty punkt, żeby nie stał się kolejnym cichym
  kolizyjnym użyciem tego samego wzoru w trzeciej domenie.

**Runda 2 (2026-09-10, ten sam dzień): rodzina Λ (i częściowo τ)
rozszerzona na G i K.** Użytkownik zapytał "a gdyby" Λ/τ/ρ/J nie były
własnością jednej gałęzi, tylko RODZINĄ CZTERECH PYTAŃ (dyspersja/tempo/
gęstość/sprzężenie) realizowaną osobno w KAŻDEJ gałęzi TIMDR — dokładnie
tak, jak ta gałąź sama jest realizowana osobno w sześciu domenach.
Audyt przed obietnicą pokazał, że z 16 możliwych komórek (4 pytania ×
4 gałęzie) tylko ok. 6-7 miało już realny kod — reszta była czystą
analogią słowną. Użytkownik wybrał zbudowanie brakujących operatorów
(nie tylko nazwanie luki) dla dwóch najbardziej obiecujących komórek:
- **`Λ_G`** (dyspersja krzywizny średniej) w `TIMDR-Geometry-Formalism`
  — patrz sekcja "Gałąź G" wyżej.
- **`Λ_K`/`τ_K`** (dyspersja fazowa i jej tempo) w
  `TIMDR-Modal-Formalism` — patrz sekcja "Gałąź K" wyżej. Nie ODRZUCONE
  jak próba w G, bo modalności dzielą jeden globalny okrąg fazowy —
  formuła jest tu DOSŁOWNIE tym samym obiektem co `circular_dispersion`,
  nie tylko analogią.

Pozostałe komórki (ρ/J-podobne sygnały w G/K, cała kolumna TRM,
dyspersja/tempo w M/S poza istniejącym skrętem sygnałowym) pozostają
NIEZBUDOWANE — jawnie nienazwane jako "zrobione", żeby nie sugerować
kompletności, której nie ma.

---

## Warstwa meta: TIMDR-Math-Formalism jako meta-detektor hipotez (nie piąta gałąź)

**Dodane 2026-09-12**, w odpowiedzi na pytanie użytkownika "gdzie
wstawiłeś klasy sygnałów I/II/III?" i wyjaśnienie, że mieszają się tu
dwa różne poziomy. `TIMDR-Math-Formalism` NIE jest piątą gałęzią obok
M/S, G, K, META-DYNAMICS — samo repo mówi to wprost we własnym
`docs/PROTOCOL.md`: "nie jest detektorem sygnału czasowego — jest
detektorem **matematycznej sensowności**". Odpowiada na inne pytanie
niż którakolwiek z czterech gałęzi: nie "jaki kształt ma ten obiekt
matematyczny" (pytanie gałęzi), tylko "czy ta struktura / ten wzór /
ten »rezonans« to w ogóle realna matematyka, czy tylko ładnie
wyglądający pattern bez dowodu (numerologia)". To WARSTWA PRZEKROJOWA
(meta-poziom): sześciokrokowy protokół (pre-rejestracja, kontrola +/-,
Mann-Whitney, effect size, korekta Bonferroniego, uczciwy wynik
negatywny) nie zależy od tego, czy testowana hipoteza dotyczy sygnału
1D (M/S), powierzchni 3D (G), modułów falowych (K) czy `MetaState` 4D
(META-DYNAMICS) — stosuje się do hipotez z KAŻDEJ gałęzi naraz.

To samo repo zawiera DRUGĄ, architektonicznie odrębną rzecz, łatwą do
pomylenia z powyższym, bo mieszka w tych samych plikach: pipeline
SG-Coupling + operator bifurkacji Θ_bif + **klasy sygnału I/II/III**
(`timdr_formalism/{gs_matrix,theta_bifurcation,signal_class}.py`,
`docs/SG_COUPLING_PHASE_DIAGRAM.md`, `docs/theory/Signal_Classes.md`).
To NIE jest część meta-detektora — to zastosowana implementacja gałęzi
M/S (sygnał + próg `Q` + reakcja `β`), rozszerzona o `MetaState` z
META-DYNAMICS jako dodatkowy kanał diagnostyczny (`N(t)` w
`Signal_Classes.md`). Odpowiada na pytanie "w jakim reżimie aktualnie
pracuje TEN KONKRETNY sygnał" (klasa I: zachowawczy, II: modulujący,
III: anomalia strukturalna) — zupełnie inny poziom niż "czy hipoteza o
tym sygnale jest matematycznie sensowna". Oba mechanizmy żyją w jednym
repo z powodów praktycznych/historycznych (rozwijane w tej samej
sesji), NIE dlatego, że są tym samym mechanizmem:

| | Meta-detektor hipotez | Pipeline sygnałowy (M/S) |
|---|---|---|
| Pytanie | "czy to w ogóle jest prawdziwa matematyka?" | "w jakim reżimie pracuje ten sygnał?" |
| Wejście | hipoteza (opis struktury + twierdzenie) | szereg czasowy sygnału `x(t)` |
| Pliki | `pipeline.py`, `calibration.py`, `meta_validator.py`, `chronosignal.py`, `docs/PROTOCOL.md`, `docs/REAL_DATA_VALIDATION.md` | `gs_matrix.py`, `theta_bifurcation.py`, `signal_class.py`, `docs/SG_COUPLING_PHASE_DIAGRAM.md`, `docs/theory/Signal_Classes.md` |
| Wynik | werdykt: efekt istotny / nie / niejednoznaczny | klasa I, II lub III w danym kroku czasowym |

Dokumentacja obu powinna być czytana i aktualizowana OSOBNO — nie
wolno traktować werdyktu jednego mechanizmu jako potwierdzenia albo
zaprzeczenia drugiego.

---

## Tabela porównawcza (jedna strona, cały ekosystem)

| | **M/S — sygnałowa** | **G — geometryczna** | **K — modalna** | **META-DYNAMICS — agregatowa** |
|---|---|---|---|---|
| Domena | \(x:T\to\mathbb{R}^d\) (szereg czasowy) | \(S\subset\mathbb{R}^3\) (powierzchnia/siatka) LUB krzywa \(C\subset\mathbb{R}^3\) z węzłami (G5) | \(T=(X,\tau)\), moduły \((f,\phi,A)\) | dowolny system, per krok jeden \(MetaState(\Lambda,\tau,\rho,J)\in\mathbb{R}^4\) |
| "Rezonans" | koincydencja progowa \(\geq K\) parametrów naraz | widmo \((\omega_k,Q_k,A(\omega))\) układu N oscylatorów na węzłach krzywej (Aksjomat G5) — zaimplementowane i przetestowane dla N=3, nie zwalidowane empirycznie | wyrównanie częstotliwość/faza | kanał J — frakcja komórek/elementów z \(\lvert R\rvert\) ponad próg, NIEaddytywny z ρ |
| "Skręt" | odwrócenie trendu (regresja) | zmiana normalnej \(T_S\), związana z krzywizną (G8-G9) | *(nieużywane w tej gałęzi)* | τ = tempo zmiany defektu/anomalii w czasie (transformacja) — INNY obiekt niż τ topologiczne G ani τ TRM, mimo wspólnego symbolu |
| "Anomalia" | \(\mathbb{1}[\lvert x_i-\mu_i\rvert>2\sigma_i]\) | *(nieużywane w tej gałęzi)* | *(nieużywane w tej gałęzi)* | ρ — frakcja komórek/elementów ponad próg anomalii (mediana+k·MAD) |
| Liczba aksjomatów | 13 | 10 | 10 | 0 (działający kod w 6 domenach + 1 uniwersalny walidator, brak spisanych aksjomatów — jawna luka) |
| Status | częściowo zwalidowana empirycznie (realne dane, honest negative/inconclusive) | koncepcyjna, związek skrętu z krzywizną domknięty analitycznie, operator G-Rezonans domknięty numerycznie (N=3); B4-Kitchen: SUPPORTED wewnątrz-osobniczo (2/2 przepisów S13), NIE ustalone międzyosobniczo | częściowo zwalidowana empirycznie: Ridgecrest sejsmometryczny (niejednoznaczny, mała próba); MARS DAS światłowodowy v0.1+v0.2 (NOT SUPPORTED, uczciwy negatyw, spójny po poprawce); sieć elektroenergetyczna PT-TR: v0.1+v0.2 INCONCLUSIVE (degeneracja kalibracji), v0.3 **SUPPORTED** (korelacja krzyżowa, z=78, p=0.0005) — pierwszy potwierdzony realny wynik K, interpretacja ograniczona (domena z gwarantowaną a priori fizyką) | mechanizm potwierdzony (Mann-Whitney, p=7.3e-136 w Quantum-Lattice), progi klasyfikacji fazy nieskalibrowane w żadnej z 6 domen |
| Plik źródłowy | `Axioms_S_TIMDR_Signal.md` | `Axioms_G_TIMDR_Geometry.md` | `Axioms_K_TIMDR.md` | `TIMDR-META-DYNAMICS/core_meta/meta_state.py` + `meta_operator_M.py` |

**Pozostałe puste komórki są zamierzone**, nie przeoczeniem: brak
użycia "skrętu"/"anomalii" w K jest jawnym stwierdzeniem o zakresie tej
gałęzi, nie luką do wypełnienia. Komórka "Rezonans" dla gałęzi G była
wcześniej pusta (Aksjomat G5 jawnie stwierdzał brak operatora) — od
tej aktualizacji jest wypełniona operatorem G-Rezonans, patrz
`TIMDR_GResonance_Operator.md` po pełny opis i uczciwy stan walidacji.
Kolumna META-DYNAMICS dodana 2026-09-10 — patrz sekcja "Gałąź
META-DYNAMICS" powyżej po pełne uzasadnienie i sześć domenowych
instancji.

## Słownik statusów mostów kandydujących (dopisane 2026-09-18, na
wyraźną prośbę użytkownika)

Trzy dotąd używane etykiety (NIE ustalony / częściowo ustalony /
ustalony) nie miały formalnej granicy między sobą — tylko przykłady per
most. Ten dopisek precyzuje to, bez cichej zmiany jakiegokolwiek
wcześniej przyznanego statusu poza jawnie wymienionym niżej:

- **NIE ustalony** — kandydat bez przejścia testu na realnych danych,
  albo z wynikiem odrzuconym po niezależnej diagnozie (np. `MC_{K↔G}`,
  artefakt geometrii kratownicy).
- **częściowo ustalony** — częściowy/niespójny wynik na realnych
  danych, bez jeszcze udokumentowanej metodologicznej kompletności
  procesu (patrz niżej).
- **kontrola nie przeszła, dane nietknięte** — NOWY tier (dodany
  2026-09-21): kandydat, którego konstrukcja NIE przeszła nawet etapu
  kontroli syntetycznej (pozytywnej/negatywnej/ryzyka) zdefiniowanej w
  PREREG PRZED uruchomieniem — sesja zatrzymana zgodnie z
  pre-rejestrowanym protokołem, realne dane NIE zostały dotknięte tą
  konkretną konstrukcją. Odróżnia się od "NIE ustalony" tym, że tam test
  na realnych danych faktycznie się odbył i nie przeszedł, a tutaj do
  realnych danych nigdy nie doszło. Przykład: `chrono_centrifugal_ratio`
  v0.3 (`docs/geometry/RESULT_CHRONO_CONE_MS_BRIDGE_v0.3.md`) — Kontrola
  #0 (fałszywy sygnał z czystego szumu) nie przeszła na 5/5 rozmiarów
  okna.
- **eksploracyjny, nie promowany** — NOWY tier (dodany 2026-09-21):
  metryka lub obserwacja jawnie NIE pre-rejestrowana jako główna,
  klasyfikująca metryka (albo test z jawnym PREREG-owym zastrzeżeniem o
  zbyt małej liczbie punktów/mocy), pokazująca obiecujący lub częściowo
  spójny wzorzec, ale świadomie NIE podnoszona do statusu formalnie
  potwierdzonego wyniku — pozostaje kandydatem do OSOBNEJ, przyszłej
  pre-rejestracji. Przykłady: `chrono_pendulum_net_turn` (metryka
  sekundarna, `docs/geometry/RESULT_CHRONO_CONE_MS_BRIDGE_v0.2.md` §4:
  4/5 kotwic stabilnych) i `chrono_trumpet_spectrum` v0.1
  (`docs/geometry/RESULT_CHRONO_TRUMPET_SPECTRUM_v0.1.md`: wzorzec
  obecny, ale znak niespójny między indeksami widma/plikami, N=2-3 zbyt
  małe do weryfikacji).
- **USTALONY (diagnostyka)** — NOWY, węższy tier (wprowadzony tym
  dopiskiem, 2026-09-18): kandydat spełniający WSZYSTKIE z sześciu: (1)
  pre-rejestracja progów/wag PRZED dotknięciem danych testowych, (2)
  kontrola pozytywna i negatywna na danych syntetycznych, (3) przebieg
  na realnych danych z wynikiem zgodnym z przewidywaniem sprzed testu,
  (4) test przenośności międzydomenowej (≥3 niezależne domeny), (5)
  jawnie spisane ograniczenia, (6) jawna klasyfikacja
  diagnostyka-nie-selektor. **NIE wymaga**: niezależnej replikacji
  (powtórzenia TEGO SAMEGO testu na świeżych danych/w osobnej sesji) ani
  teoretycznego uzasadnienia analogicznego do mostu Fouriera
  (`Δt·Δf=1/(4π)`) — to są dodatkowe wymogi pełnego "ustalony" niżej,
  świadomie NIE spełnione przez ten tier. Status jest ZAWSZE domenowo
  zawężony do wyniku faktycznie zmierzonego — np. "silny na łożyskach,
  częściowy na sejsmice, ZERO na BTC" pozostaje częścią etykiety, nie
  znika po jej nadaniu; etykieta mówi o **metodologicznej kompletności
  procesu walidacji**, NIE o uniwersalnej mocy metryki.
- **ustalony** (pełny, bez kwalifikatora) — jak wyżej PLUS niezależna
  replikacja i teoretyczne uzasadnienie. Dotąd żaden kandydat
  cross-branch w tym dokumencie nie osiągnął tego poziomu; jedyny
  precedens bliski temu poziomowi to sam most Fouriera M/S↔K
  (matematyczna tożsamość + 10/10 testów), z jawnie ograniczonym
  zakresem (`Axioms_K_TIMDR.md`).

Ten dopisek NIE zmienia statusu `MC_{K↔G}` (pozostaje NIE
ustalony/odrzucony — diagnoza geometryczna to kwestia jakości wyniku,
nie tieru). Zmienia WYŁĄCZNIE `MC_{M/S↔G}` #1, z częściowo ustalony na
**USTALONY (diagnostyka)** — uzasadnienie per kryterium w sekcji "Gałąź
G" wyżej (podsekcja mostu), pełne zmiany też w `Axioms_G_TIMDR_Geometry.md`
i `Axioms_S_TIMDR_Signal.md`.

**Mosty kandydujące między gałęziami, testowane na realnych danych**
(nie mieszczą się w tabeli per-gałąź powyżej, bo z definicji łączą
dwie): `MC_{K↔G}` (widmo Möbiusa ↔ `ω1`, 2026-09-17) — **status: NIE
ustalony, odrzucony w obecnej formie** (36/60, artefakt geometrii
kratownicy); `MC_{M/S↔G}` #1 (`Z0` ↔ `G_i`, 2026-09-17) — **status:
USTALONY (diagnostyka)** (140/240, silny na łożyskach, częściowy na
sejsmice, brak na BTC — zakres wyniku bez zmian, zmienia się wyłącznie
etykieta metodologicznej kompletności, patrz słownik statusów wyżej);
`MC_{M/S↔K}` #2 (`Z0` ↔ `ω1`, 2026-09-19) — **status: częściowo
ustalony** (`MC_continuous` 43/60, `MC_binary` 38/60 — silny na
łożyskach, sejsmika kierunek niespójny między stacjami, BTC słaby/
częściowo przeciwny kierunek; NIE osiąga tieru "USTALONY (diagnostyka)"
bo brakuje kontroli syntetycznej dla samej kombinacji `Z0`/`ω1`; jawnie
pre-rejestrowane zastrzeżenie: obie składowe już osobno wykazują ten
sam wzorzec domenowy w innych mostach, więc wynik NIE jest niezależnym
dowodem koincydencji `Z0`↔`ω1` — pełny opis:
`docs/geometry/PREREG_MS_K_BRIDGE_2.md` i
`docs/geometry/RESULT_MS_K_BRIDGE_2.md`, dopiski w
`Axioms_K_TIMDR.md`/`Axioms_S_TIMDR_Signal.md`). Pierwsze dwa
szczegółowo opisane w sekcji "Gałąź G" wyżej; jedyny wcześniej
sankcjonowany most (Fourier M/S↔K) pozostaje odrębny — patrz sekcja
"Gałąź M/S" i `TIMDR_Chronoprocess.md` §5.

**Siedem dalszych kandydatów, seria 2026-09-21** (rodzina konstrukcji
opartych na Chronoprocesie, pliki w `docs/geometry/`, kod w
`core/chrono_*`): `chrono_cone_bridge` v0.1
(`PREREG_CHRONO_CONE_MS_BRIDGE_v0.1.md`/`RESULT_..._v0.1.md`) —
**status: NIE ustalony, odrzucony** (kontrole syntetyczne czyste, ale
znak efektu na realnych danych niestabilny między rozmiarami okna,
56%/44% na 55 komórkach realnych; konstrukcja z pojedynczego sygnału,
"trywialna rodzina jednoelementowa", zamiast prawdziwej rodziny
Chronoprocesu); `chrono_pendulum_ratio` v0.2
(`PREREG_..._v0.2.md`/`RESULT_..._v0.2.md`) — metryka prymarna
**status: NIE ustalony** (liczby identyczne z v0.1, niestabilność bez
zmian), metryka sekundarna `chrono_pendulum_net_turn` **status:
eksploracyjny, nie promowany** (4/5 kotwic ustabilizowało znak, w tym
wszystkie 3 wcześniej niestabilne, ale metryka nie była
pre-rejestrowana jako klasyfikująca); `chrono_centrifugal_ratio` v0.3
(`PREREG_..._v0.3.md`/`RESULT_..._v0.3.md`) — **status: kontrola nie
przeszła, dane nietknięte** (Kontrola #0, ryzyko fałszywego sygnału z
czystego szumu, NIE przeszła na 5/5 rozmiarów okna; sesja zatrzymana
przed dotknięciem realnych danych); `chrono_membrane_bridge` v0.1
(`PREREG_CHRONO_MEMBRANE_BEARING_v0.1.md`/`RESULT_..._v0.1.md`) —
**status: NIE ustalony, odrzucony (kierunek przeciwny do
przewidywania)** (pierwsza konstrukcja tej serii z PRAWDZIWĄ rodziną
Chronoprocesu `{γ_s}` — wiele jednoczesnych kanałów DE/FE/BA łożysk
CWRU — silny, stabilny efekt, p~1e-7–1e-10, znak identyczny na 6/6
komórek, ale `fault<normal`, przeciwnie do pre-rejestrowanej hipotezy);
`chrono_membrane_bridge` v0.2 (`PREREG_..._v0.2.md`/`RESULT_..._v0.2.md`)
— **status: częściowo ustalony** (odwrócony kierunek, SUPPORTED 6/6 na
czasowo odosobnionej drugiej połowie tych samych trzech nagrań, znak
stabilny, ale NIE niezależna replikacja — te same pliki, ten sam
fizyczny przebieg podzielony na pół); `chrono_membrane_bridge`,
niezależne potwierdzenie
(`RESULT_CHRONO_MEMBRANE_BEARING_INDEPENDENT_CONFIRMATION.md`) —
**status: częściowo ustalony** (kierunek `normal>fault` replikuje się
na prawdziwie nowych danych — inne archiwum, RPM 1730/1750, typy
B/IR/OR@3/OR@6, rozmiary 7/14/21 mils — znak dodatni na wszystkich
oknach połączonego testu i 5/6 plików fault formalnie SUPPORTED, ale
tylko 2/3 okien połączonego testu przechodzi ścisły, zamrożony próg
istotności, okno=256: p=0.068, ściągane w dół przez jeden plik, kulka
14 mils przy 1730 RPM); `chrono_trumpet_spectrum` v0.1
(`PREREG_CHRONO_TRUMPET_SPECTRUM_v0.1.md`/`RESULT_..._v0.1.md`) —
**status: eksploracyjny, nie promowany** (krzywizna Weingartena na
widmie macierzy korelacji zwiniętym w "trąbkę"; 5/8 testowanych kolumn
widma odchyla się od losowości w teście serii, ale kierunek niespójny
między indeksami widma i plikami, `N=2-3` punktów na obwodzie, jawnie
za mało do weryfikacji).

**Kluczowa lekcja meta tej serii**: konstrukcje 1-3
(`chrono_cone`/`chrono_pendulum`/`chrono_centrifugal`) próbowały
zbudować obiekt gałęzi G z JEDNEGO sygnału — "trywialnej rodziny
jednoelementowej" zamiast prawdziwej rodziny Chronoprocesu
`Γ:T×I→ℝ³` (`TIMDR_Chronoprocess.md`) — i wszystkie trzy dały ten sam
objaw: niestabilny albo (przy próbie wzmocnienia w v0.3) wprost
fałszywy sygnał. Konstrukcja 4 (`chrono_membrane_bridge`) użyła
PRAWDZIWEJ rodziny (wiele jednoczesnych kanałów) i od razu dała
stabilny, silny efekt (choć w kierunku przeciwnym do pierwotnej
hipotezy) — odtwarzając w praktyce dokładnie warunek z definicji
Chronoprocesu (G czyta rodzinę `{γ_s}`, nie pojedynczą trajektorię).
Teoria była właściwa od początku; wcześniejsze implementacje jej po
prostu nie spełniały.

---

Powiązane: [`Axioms_S_TIMDR_Signal.md`](./Axioms_S_TIMDR_Signal.md),
[`Axioms_G_TIMDR_Geometry.md`](./Axioms_G_TIMDR_Geometry.md),
[`Axioms_K_TIMDR.md`](./Axioms_K_TIMDR.md), [`TIMDR_Twists.md`](./TIMDR_Twists.md)
(rozwinięcie wiersza "Skręt" powyżej na sześć znaczeń z pełnymi
definicjami, w tym τ META-DYNAMICS z tej strony), [`Resonance_M_Operator_Empiryczny.md`](./Resonance_M_Operator_Empiryczny.md),
[`../GLOSSARY_EN_PL.md`](../GLOSSARY_EN_PL.md) (krótkie, dwujęzyczne
wpisy — ten dokument jest ich strukturalnym rozwinięciem na poziomie
całych gałęzi, nie pojedynczych słów), `TRM_biology.md` (τ TRM — osobny,
NIErozstrzygnięty związek ze skrętem topologicznym gałęzi G, patrz
`timdr-signal-framework` §13).
