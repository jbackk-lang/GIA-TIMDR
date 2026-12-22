# Axioms S — Aksjomaty sygnałowego TIMDR-Math-Formalism

**To NIE jest rozszerzenie [`Axioms_K_TIMDR.md`](./Axioms_K_TIMDR.md).**
To odrębny zestaw aksjomatów domenowych dla **sygnałowej** gałęzi
TIMDR (`timdr-signal-framework`, `TIMDR-Math-Formalism`) — inny operator
rezonansu (koincydencja progów w czasie, nie wyrównanie częstotliwość/
faza/amplituda), inna domena (dyskretne szeregi czasowe i statystyczne
testy hipotez, nie topologia/modalności falowe). Odrębność formalna
M/S i K nie oznacza ontologicznej niezależności: obie gałęzie są
projekcjami szerszego ujęcia z
[`Axioms_0_Primary_Structure_Signal_Information.md`](./Axioms_0_Primary_Structure_Signal_Information.md).
Tam, gdzie oba zestawy używają tego samego słowa ("rezonans", "skręt"),
oznaczają **różne obiekty matematyczne** — patrz
[`Resonance_M_Operator_Empiryczny.md`](./Resonance_M_Operator_Empiryczny.md)
sekcja 0 i [`../GLOSSARY_EN_PL.md`](../GLOSSARY_EN_PL.md) po pełne
rozgraniczenie.

Status: aksjomaty 1-5 opisują sygnałowe operatory i ich założenia;
dowody oraz walidacje mają zakres jawnie opisany przy poszczególnych
twierdzeniach. Aksjomaty 6-13 opisują protokół testowy
`TIMDR-Math-Formalism`; część ma bezpośrednią implementację, a część
określa reguły postępowania wywołującego. W szczególności Aksjomat 7
jest regułą workflow i przesiewem, nie wymuszeniem kolejności przez API;
nieistotny wynik kontroli negatywnej nie dowodzi równoważności.
Aksjomaty 11-13 formalizują efekt jako operator, estymację mocy kontroli
i protokół jako złożenie — patrz też sekcja "Pozostałe braki formalne"
niżej.

---

# Aksjomat 1 — Sygnał jest funkcją ograniczoną w czasie
**EN:** A TIMDR signal is a bounded function from a time index set to
ℝᵈ.
**PL:** Sygnał TIMDR to ograniczona funkcja ze zbioru indeksów czasu do ℝᵈ.

\[
x : T \rightarrow \mathbb{R}^d, \quad x \in \ell^\infty(T, \mathbb{R}^d)
\]

**Zakres nadrzędny:** jest to definicja sygnału pomiarowego w gałęzi M/S, nie wyczerpująca definicja sygnału w całej rzeczywistości. Szersze pojęcie fizycznego przejawu/zmiany sygnałowej oraz jego relację do informacji określają A0-A9 w [`Axioms_0_Primary_Structure_Signal_Information.md`](./Axioms_0_Primary_Structure_Signal_Information.md).

`T` dyskretny (np. dni, próbki); ograniczoność jest założeniem
fizycznym (realne pomiary są zawsze skończone), nie dodatkowym
warunkiem technicznym.

---

# Aksjomat 2 — Próg definiuje operator anomalii
**EN:** A reference-calibrated threshold defines the per-parameter
anomaly operator; the reference window is explicit.
**PL:** Próg anomalii jest kalibrowany względem jawnego okna
referencyjnego, odrębnego od ocenianych próbek.

\[
\mathbb{A}_i(x_i;r_i)(t) =
\mathbb{1}\left[\, |x_i(t) - \mu(r_i)| > 2\sigma(r_i) \,\right],
\quad \mu(r_i)=\operatorname{mean}(r_i),\
\sigma(r_i)=\operatorname{std}(r_i)
\]

Okno referencyjne powinno być niezależne od ocenianych próbek, aby
ograniczyć samowpływ obserwacji na własny próg. Historyczny tryb
in-sample pozostaje dostępny jako szczególny przypadek \(r_i=x_i\),
ale ma ścisłe ograniczenie: dla populacyjnego odchylenia standardowego
(ddof=0) zachodzi
\[
\max_j \frac{|x_{i,j}-\bar{x}_i|}{\sigma_i}\leq\sqrt{m-1},
\]
gdzie \(m\) jest liczbą próbek. Zatem przy progu 2σ i ścisłej
nierówności \(>\), dla \(m\leq5\) żaden punkt nie zostanie oznaczony
jako anomalia. Funkcja `anomalia_flags` zachowuje ten historyczny
tryb, gdy nie podano `reference_series`; dla krótkich okien należy
przekazać niezależną referencję.

---

# Aksjomat 3 — Rezonans sygnałowy jest koincydencją progową, nie falą
**EN:** Signal-domain resonance is a boolean coincidence-counting
operator over threshold crossings, not a wave-interference phenomenon.
**PL:** Rezonans sygnałowy to boolowski operator zliczający koincydencję
przekroczeń progu, nie zjawisko interferencji fal.

\[
\mathcal{R}_{\text{sig}}(x_1, \dots, x_n; r_1,\dots,r_n)(t) = \mathbb{1}\left[\, \sum_{i=1}^{n} \mathbb{A}_i(x_i;r_i)(t) \geq K \,\right]
\]

To jest operator **inny** niż ℛ w `Axioms_K_TIMDR.md` (Aksjomat 5:
`|f_i - f_j| < ε_f ∧ |φ_i - φ_j| < ε_φ`) — działa na progach amplitudy w
czasie, nie na dopasowaniu częstotliwości i fazy.

---

# Aksjomat 4 — Skręt sygnałowy jest wykrywaniem odwrócenia trendu, nie bifurkacją
**EN:** Signal-domain "skręt" is trend-reversal detection on a single
observed trajectory — not a bifurcation of a parametrized dynamical
system, absent an explicit `f(x;λ)` and a shown qualitative change.
**PL:** Skręt sygnałowy to wykrywanie odwrócenia znaku lokalnego
nachylenia w jednej obserwowanej trajektorii — nie bifurkacja
sparametryzowanego układu dynamicznego, dopóki nie wskazano jawnego
`f(x;λ)` i nie pokazano zmiany jakościowej.

\[
d_i=x_{i+1}-x_i,\qquad
\text{skręt}_{\text{sig}}(x)_i =
\mathbb{1}\left[
d_i d_{i+1}<0
\ \land\
|d_{i+1}-d_i|>1.5\,\operatorname{std}(d)
\right].
\]

W aktualnej implementacji `timdr_formalism.chronosignal.skret_flags`
lokalne nachylenia są różnicami sąsiednich próbek po indeksie; jest to
równoważne dwupunktowemu nachyleniu przy jednostkowym, równomiernym
kroku indeksu. Operator wymaga obu nachyleń niezerowych. Nie uwzględnia
rzeczywistych odstępów między znacznikami czasu — dla nieregularnego
próbkowania potrzebna jest odrębna wersja timestamp-aware. Uzasadnienie
krytyki "skręt = bifurkacja": `Resonance_M_Operator_Empiryczny.md`
sekcja 5.

---

# Aksjomat 5 — Operator rezonansu sygnałowego jest ciągły prawie wszędzie
**EN:** The in-sample threshold operator is continuous outside its
threshold-boundary algebraic sets, under a nondegenerate absolutely
continuous joint input distribution.
**PL:** Operator progowy in-sample jest ciągły poza algebraicznymi
zbiorami granicznymi, przy nieosobliwym, absolutnie ciągłym łącznym
rozkładzie wejściowych wektorów próbek.

Dla parametru \(i\) i okna \(X_i=(x_{i,1},\ldots,x_{i,m})\), w trybie
in-sample z \(\mu_i=\operatorname{mean}(X_i)\) oraz
\(\sigma_i=\operatorname{std}(X_i)\), granice nieciągłości są zawarte
w zbiorze
\[
B=\bigcup_{i,j}
\left\{X:\ (x_{i,j}-\mu_i(X_i))^2-4\sigma_i(X_i)^2=0\right\}.
\]
Dla \(m\leq5\) wszystkie flagi 2σ są identycznie fałszywe (patrz
ograniczenie w Aksjomacie 2), więc operator jest stały i ciągły.
Dla \(m\geq6\) równania graniczne są niezerowymi wielomianami w
skończonej przestrzeni próbek; ich zbiory zerowe mają miarę Lebesgue'a
zero. Skończona suma takich zbiorów również ma miarę zero, zatem
prawdopodobieństwo nieciągłości wynosi zero, jeśli łączny rozkład
wejścia jest absolutnie ciągły względem miary Lebesgue'a.

To zastrzeżenie jest istotne: sama ciągłość rozkładów marginalnych
\(x_{i,j}\) nie wystarcza, jeśli wspólny rozkład próbek jest osobliwy
lub ma atomy na granicy. Dla dyskretnych danych nie ma ogólnej
gwarancji prawie-pewnej ciągłości. Twierdzenie mówi o stabilności
klasyfikacji poza granicami progowymi, nie o skuteczności detekcji
anomalii ani o zgodności z teoretycznym ogonem \(P(|Z|>2)\).

W trybie z niezależnym, ustalonym oknem referencyjnym granice są
prostszymi hiperpłaszczyznami
\(x_{i,j}=\mu(r_i)\pm2\sigma(r_i)\). Warunkowo względem referencji
mają miarę Lebesgue'a zero; wniosek prawie-pewnej ciągłości wymaga
ciągłego warunkowego rozkładu ocenianych próbek.

---

# Aksjomat 6 — Odcisk treści prerejestracji wykrywa późniejszą zmianę
**EN:** A stored SHA-256 fingerprint detects content changes relative
to a retained preregistration record. The code alone does not prove
that the record predates data inspection.
**PL:** Zachowany odcisk SHA-256 wykrywa zmianę treści względem
przechowanego zapisu prerejestracji. Sam kod nie dowodzi, że zapis
powstał przed obejrzeniem danych.

\[
\text{fingerprint} = \text{SHA-256}\big(\text{JSON}(\text{Hypothesis}, \text{params})\big)
\]

Implementacja: `Hypothesis`, `Preregistration.create/verify_unchanged`
w `timdr_formalism/pipeline.py`.

---

# Aksjomat 7 — Przesiewowa kontrola pozytywna i negatywna
**EN:** The prescribed workflow screens a metric with a positive-control
test and a negative-sample difference test before interpreting a main
result. This is a protocol rule, not an API-enforced prohibition.
**PL:** Zalecany protokół przesiewa metrykę kontrolą pozytywną oraz
testem różnicy między dwiema próbkami tła przed interpretacją wyniku
głównego. Jest to reguła protokołu, a nie zakaz wymuszany przez API.

\[
\text{screen\_pass} = \mathbb{1}[p_{\text{pos}} < \alpha] \land \mathbb{1}[p_{\text{neg}} \geq \alpha]
\]

Interpretacja: `p_pos < alpha` oznacza wykrycie różnicy rang po
wstrzyknięciu efektu. `p_neg >= alpha` oznacza jedynie brak wykrytej
istotnej różnicy rang między próbkami tła. Użyty test Manna-Whitneya
nie jest omnibusowym testem równości dowolnych rozkładów: jego
parametrem jest `theta = P(X>Y) + 0.5 P(X=Y)`, a hipoteza zerowa
dotyczy `theta = 0.5`. Nie jest to dowód równoważności rozkładów ani
gwarancja określonego odsetka fałszywych alarmów. Do wniosku o
równoważności potrzebny jest osobny test z wcześniej ustalonym
marginesem i oceną mocy. Bezpośrednie `mann_whitney_test()` pozostaje
wywoływalne niezależnie od `run_controls()`.

Implementacja przesiewu: `run_controls` w `timdr_formalism/pipeline.py`.

---

# Aksjomat 8 — Istotność i rozmiar efektu są niezależnymi osiami
**EN:** Statistical significance (p-value) and effect size are
orthogonal — a small, practically irrelevant difference can be
significant at large n, and vice versa.
**PL:** Istotność statystyczna (p-wartość) i rozmiar efektu to
niezależne osie — mała, praktycznie nieistotna różnica może być istotna
statystycznie przy dużym n, i odwrotnie.

\[
r = \frac{2U}{n_{\text{test}} \cdot n_{\text{background}}} - 1, \quad r \in [-1, 1]
\]

Implementacja: `rank_biserial_effect_size`, `TestResult.effect_size_r`
w `timdr_formalism/pipeline.py`. Pełne uzasadnienie i skrajne
przypadki: `docs/PROTOCOL.md` sekcja 4a w `TIMDR-Math-Formalism`.

---

# Aksjomat 9 — Wynik nieistotny wymaga sprawdzenia mocy przed interpretacją jako "brak efektu"
**EN:** `p ≥ α` is a complete, valid answer ONLY if the test had power
to detect the effect had it existed — otherwise it reports absence of
data, not absence of effect. Retrospective/post-hoc power must not be
computed (it is a deterministic function of p, adding no information);
power must be assessed prospectively, by simulation.
**PL:** `p ≥ α` jest pełną, ważną odpowiedzią TYLKO jeśli test miał moc
do wykrycia efektu, gdyby istniał — inaczej raportuje brak danych, nie
brak efektu. Mocy retrospektywnej/post-hoc nie wolno liczyć (jest
zdeterminowaną funkcją p, nic nie wnosi); moc trzeba oceniać
prospektywnie, symulacją.

Ten aksjomat ma bezpośrednie, realne potwierdzenie: walidacja
`𝓡_sig` na danych Krakow_Centrum dała `p=1.0` dla obu testowanych `K`,
NIE dlatego że rezonans nie przekracza przypadku, ale dlatego że w
24-dniowym oknie było zero zdarzeń współbieżnych w obu grupach — test
strukturalnie nie miał mocy. Kontrola pozytywna (wymuszona
współbieżność) wykazała `p≈0.0002`, potwierdzając sprawność metodyki.
Pełne dane: `TIMDR-Math-Formalism/docs/REAL_DATA_VALIDATION.md`,
`Resonance_M_Operator_Empiryczny.md` sekcja 3.

---

# Aksjomat 10 — Okno jest operatorem, nie tylko parametrem liczbowym
**EN:** Window-based aggregation is formally an operator on the signal
space — either a sliding window (overlapping) or a partition
(non-overlapping) — and the choice between them is a modeling decision
with consequences (i.i.d. assumption of downstream tests), not an
implementation detail.
**PL:** Agregacja okienkowa jest formalnie operatorem na przestrzeni
sygnału — przesuwanym oknem (nachodzącym) albo partycją (rozłączną) — a
wybór między nimi to decyzja modelowa z konsekwencjami (założenie i.i.d.
testów statystycznych stosowanych dalej), nie szczegół implementacyjny.

\[
W_k(x)(t) = (x(t-k), \dots, x(t+k)) \in \mathbb{R}^{2k+1}
\qquad\text{vs.}\qquad
P_k(x) = (W'_1, \dots, W'_m),\ W'_i \text{ rozłączne}
\]

`TIMDR-Math-Formalism` używa `P_k` (partycji), nie `W_k` (przesuwanego
okna) — bo Mann-Whitney U wymaga niezależnych obserwacji, a nachodzące
okna dałyby skorelowane próbki. Pełne uzasadnienie:
`docs/PROTOCOL.md` sekcja 4e.

---

# Aksjomat 11 — Efekt jest operatorem odrębnym od istotności
**EN:** Effect is an operator `E: (samples, samples) → ℝ×[-1,1]` —
direction and scale-free magnitude of a difference — orthogonal to the
significance test that judges whether that difference is distinguishable
from chance.
**PL:** Efekt jest operatorem `E: (próbki, próbki) → ℝ×[-1,1]` —
kierunek i bezskalowa wielkość różnicy — niezależnym od testu
istotności, który ocenia, czy ta różnica jest odróżnialna od
przypadku.

\[
E(x_{\text{test}}, x_{\text{bg}}) = \big(\text{median}(x_{\text{test}}) - \text{median}(x_{\text{bg}}),\ r(x_{\text{test}}, x_{\text{bg}})\big) \in \mathcal{E} = \mathbb{R} \times [-1,1]
\]

z wyróżnionym elementem `e₀=(0,0)` ("brak efektu"). Implementacja: pola
`TestResult.median_test`, `.median_background`, `.effect_size_r`.
Uzasadnienie: `docs/PROTOCOL.md` §4c w `TIMDR-Math-Formalism`.

---

# Aksjomat 12 — Generatory kontroli są próbnikami rozkładów, a moc jest estymowana
**EN:** `positive_injector`/`negative_generator_*` are samplers of
distributions `D_pos, D_A, D_B` specified by construction. Because the
generating mechanism is controlled, operating characteristics of the
control procedure can be estimated by repeated Monte Carlo simulation;
a finite simulation is an estimate, not an exact value.
**PL:** Generatory kontroli są próbnikami rozkładów `D_pos, D_A, D_B`
określonych konstrukcyjnie. Ponieważ mechanizm generowania jest
kontrolowany, charakterystyki działania procedury można estymować
przez powtarzaną symulację Monte Carlo; skończona symulacja daje
estymatę, a nie wartość dokładną.

\[
\text{power}_{\text{pos}}(n_{\text{windows}}) \approx \frac{1}{R}\sum_{i=1}^{R} \mathbb{1}\!\left[p_{\text{pos}}^{(i)} < \alpha\right]
\]

Implikacja praktyczna: kontrola pozytywna, która regularnie nie
przechodzi, ma dwie różne możliwe przyczyny (za słaby wstrzyknięty
efekt — naprawialne zwiększeniem `n_windows`; albo metryka strukturalnie
nieczuła — nienaprawialne zwiększeniem `n_windows`) i tylko symulacja
Monte Carlo je rozróżnia. Uzasadnienie: `docs/PROTOCOL.md` §4d.

---

# Aksjomat 13 — Protokół jest złożeniem operatorów na wspólnej przestrzeni
**EN:** The six-step protocol is a composition of operators over a
shared hypothesis space `H`, metric space `M`, and test functional `T`
— not six independent techniques.
**PL:** Sześciokrokowy protokół jest złożeniem operatorów nad wspólną
przestrzenią hipotez `H`, przestrzenią metryk `M` i funkcjonałem
testowym `T` — nie sześcioma niezależnymi technikami.

\[
\text{Report} = \text{format\_report} \circ \langle \text{Gate}, T \rangle \circ \text{Generate} \circ \text{Preregister}
\]

gdzie `T: M × 𝒫(𝒳) × 𝒫(𝒳) → 𝕋` (test na danych głównych) jest
**funkcją częściową w protokole opisanym w dokumencie**: w tym workflow
wynik główny interpretuje się tylko po przejściu `Gate(...)`. To
ograniczenie należy do złożenia proceduralnego, a nie do samego API —
`mann_whitney_test()` można wywołać bez `run_controls()`. Bramka z
Aksjomatu 7 jest przesiewem, nie dowodem równoważności próbek
negatywnych. Uzasadnienie: `docs/PROTOCOL.md` sekcja "Formalna
przestrzeń TIMDR-Math".

---

## Podsumowanie — mapowanie na kod

| Aksjomat | Operator/pojęcie | Implementacja |
|---|---|---|
| 1 | Sygnał `x: T→ℝᵈ` | wejście `metric_fn`, `positive_injector` w `pipeline.py` |
| 2 | `𝔸_i` (anomalia) | `analyzer/adaptive_thresholds.py` (ekosystem sygnałowy) |
| 3 | `𝓡_sig` (rezonans) | `TIMDRAnalyzer.analyze` (ekosystem sygnałowy) |
| 4 | skręt sygnałowy | `timdr-signal-framework` §1 |
| 5 | ciągłość p.w. `𝓡_sig` | dowód w Resonance_M §1.1 |
| 6 | pre-rejestracja | `Hypothesis`, `Preregistration` |
| 7 | bramka kontroli +/- | `run_controls` |
| 8 | effect size `r` | `rank_biserial_effect_size` |
| 9 | moc testu | `docs/PROTOCOL.md` §4b (dyscyplina, nie pojedyncza funkcja) |
| 10 | okno jako operator | `docs/PROTOCOL.md` §4e |
| 11 | efekt jako operator `E` | `docs/PROTOCOL.md` §4c |
| 12 | moc kontroli (Monte Carlo) | `docs/PROTOCOL.md` §4d |
| 13 | protokół jako złożenie operatorów | `docs/PROTOCOL.md` "Formalna przestrzeń TIMDR-Math" |

## Pozostałe braki formalne (świadomie niesformalizowane)

Żeby ten dokument nie sugerował więcej, niż faktycznie zawiera:

- **Skręt powierzchniowy jako operator geometryczny.** Formuła
  `‖n(p+Δp)−n(p)‖` (Resonance_M §6) nie jest częścią tego zestawu
  aksjomatów — żyje teraz we własnym, równoległym zestawie,
  [`Axioms_G_TIMDR_Geometry.md`](./Axioms_G_TIMDR_Geometry.md) (gałąź
  geometryczna G). Tam Aksjomat G4 **nazywał** związek ze skrętem przez
  operator kształtu (Weingarten) — `T_S=F(W_S)` — bez podania
  implementacji; Aksjomaty G8-G9 (dodane później) domykają to
  **analitycznie**: formalny operator `T_S` z domeną/przeciwdziedziną/
  ciągłością (G8) i jawna postać `F` przez różniczkowy operator
  Weingartena plus jego dyskretną aproksymację różnicą skończoną (G9),
  `T_S(p)=‖Δp‖·‖S_p(Δ̂p)‖+O(‖Δp‖²)`. To pozostaje wyprowadzeniem
  matematycznym, NIE przetestowaną implementacją na rzeczywistej siatce
  3D ani walidacją empiryczną — status "koncepcyjna" z Aksjomatu G7
  tamtego dokumentu nadal obowiązuje dla punktów (2)-(4) jego wymagań
  (formalna przestrzeń powierzchni, testy empiryczne, niezależna
  walidacja); tylko punkt (1), pełna definicja `W_S`, jest teraz
  częściowo domknięty.
- **Dynamika/bifurkacje.** Aksjomat 4 (wyżej) krytykuje "skręt =
  bifurkacja", ale nie proponuje modelu `ẋ=f(x;λ(t))` ani dowodu
  korelacji skrętu z przejściem przez punkt krytyczny — to jedyny punkt
  w całym ekosystemie TIMDR wymagający nowych badań empirycznych, nie
  formalizacji istniejącego kodu (patrz Resonance_M §5).
- **Most Fouriera M/S↔K — zakres jawnie ograniczony.** Most Fouriera
  (`Δt·Δf=1/(4π)`, `TIMDR-Time-Formalism/timdr_time/fourier_bridge.py`,
  omówiony w `TIMDR_Chronoprocess.md` §5) jest MATEMATYCZNIE dokładny
  wyłącznie dla pojedynczego, idealnego impulsu gaussowskiego —
  potwierdzone 10/10 pytest. NIE jest to ogólna reguła dla dowolnego
  zdarzenia M/S↔K wyciętego progiem anomalii (`𝔸_i`, Aksjomat 2
  powyżej) z realnego szeregu czasowego: eksploracja pre-rejestrowana
  (`TIMDR-Time-Formalism/docs/PREREG_MS_K_EVENTS.md` i
  `RESULT_FOURIER_BRIDGE_SCOPE.md`) na trzech realnych domenach
  (sejsmika, wibracje łożysk, finanse) dała rozjechany, niestabilny
  rozkład `Δt·Δf` nawet po filtrze odsiewającym zdarzenia
  nie-impulsowe kształtem — łożyska i finanse nie produkują nawet
  jednego zdarzenia choćby z grubsza impulsowego. Most Fouriera
  obowiązuje więc na poziomie pojedynczego modu (definicja
  matematyczna, budowa testów syntetycznych, ograniczenie w Aksjomatach
  K — patrz `Axioms_K_TIMDR.md`), nie jako operator diagnostyczny nad
  operatorem anomalii `𝔸_i` z tego dokumentu.
- **Kandydujący (NIE ustalony) most M/S↔K #2: tłumienie trybu zerowego
  + pierwsza istotna częstotliwość.** Propozycja (2026-09-17): dla okna
  `S_i(t)` długości `T` zdefiniować średnią `μ=(1/T)∫S(t)dt`, energię AC
  `Eac=∫(S(t)-μ)²dt`, i udział trybu zerowego
  `Z0=μ²·T/(Eac+ε)` — mała wartość `Z0` ("brak trybu stałego") jako
  sygnałowy odpowiednik "braku stałej funkcji własnej". Testowana razem
  z `ω1=2π·f1` (pierwsza istotna częstotliwość FFT powyżej progu
  energii, gałąź K — patrz `Axioms_K_TIMDR.md`, dopisek "most M/S↔K
  #2"). Inspiracja: widmo Laplasjanu Möbiusa
  (`docs/geometry/TIMDR_Mobius_Laplacian_Spectrum.md`, `λ₁=π²/4>0`,
  brak trybu zerowego przy Dirichlecie) — to jest ANALOGIA strukturalna,
  NIE to samo twierdzenie: tam `λ₁` jest własnością ustalonego operatora
  różniczkowego na ustalonej dziedzinie, tu `Z0`/`ω1` są statystykami
  OKNA czasowego. **To NIE jest ten sam most co most Fouriera powyżej**
  (inny obiekt — nie iloczyn `Δt·Δf`, tylko dwie osobne, progowane
  wielkości) i **NIE jest ustalony**: brak pre-rejestrowanych progów
  `θ0`/`θω`, brak kontroli pozytywnej/negatywnej, brak jakiegokolwiek
  przebiegu na realnych danych. Pierwotna propozycja użytkownika łączyła
  `Z0`, `ω1` i metryki geometryczne `G_i` (winding/crossing/
  phase_winding) w JEDNYM operatorze trzy-gałęziowym
  (`MöbiusCoherence(S)`, obejmującym M/S+G+K naraz) — odrzucone jako
  łamiące zasadę nieredukowalności gałęzi bez uzasadnienia analogicznego
  do mostu Fouriera (ten sam wzorzec co wcześniej odrzucony
  `TIMDR_Gravity_Speculative.md`, tensor `Ω=(P,Q)⊗(k_MS,k_G,k_K)`).
  Rozbite na dwa niezależne kandydaty 2-gałęziowe: ten (M/S↔K) i osobny
  G↔K (`Axioms_G_TIMDR_Geometry.md`, dopisek "kandydujący most G↔K #2"),
  każdy wymagający własnej walidacji przed jakimkolwiek połączeniem.

  **Wynik na realnych danych (2026-09-19)**: pre-rejestracja
  `docs/geometry/PREREG_MS_K_BRIDGE_2.md`, kod
  `core/real_ms_k_zero_mode_bridge.py`, pełny wynik
  `docs/geometry/RESULT_MS_K_BRIDGE_2.md`. `MC_continuous` 43/60
  (łożyska 30/30, sejsmika 10/20 kierunek niespójny CLC/RIO, BTC 3/10
  częściowo przeciwny kierunek), `MC_binary` 38/60 (łożyska 30/30,
  sejsmika 5/20, BTC 3/10) — zgodne z przewidywaniem sprzed testu.
  Jawnie pre-rejestrowane zastrzeżenie: obie składowe już osobno
  wykazują ten sam wzorzec domenowy w innych mostach — wynik NIE jest
  niezależnym dowodem koincydencji `Z0`↔`ω1`. **Status: częściowo
  ustalony** (brak testów syntetycznych dla samej kombinacji — kryterium
  tieru "USTALONY (diagnostyka)" niespełnione, patrz
  `TIMDR_Branch_Specification.md`). Klasyfikacja: diagnostyka, nie
  selektor.
- **USTALONY (diagnostyka) most M/S↔G #1: tłumienie trybu zerowego
  + koherencja topologiczna** (podniesiony z "kandydujący, NIE ustalony"
  2026-09-18, na wyraźną prośbę użytkownika — pełna definicja tieru:
  `TIMDR_Branch_Specification.md`, sekcja "Słownik statusów mostów
  kandydujących"). Propozycja (2026-09-17): jawny operator,
  ciągły `MC_{M/S↔G}(S_i)=w1·(1-Z0)+w3·(G_i/Gref)` lub binarny
  `MC_{M/S↔G}(S_i)=1[Z0<θ0]·1[G_i>θG]`, gdzie `Z0=μ²·T/(Eac+ε)`
  (tłumienie trybu zerowego, definicja powyżej) a
  `G_i=norm(W_i,C_i,P_i)` znormalizowaną kombinacją metryk
  topologicznych z punktu 19 skilla `timdr-signal-framework`. Testuje
  BEZPOŚREDNIO, bez pośrednictwa gałęzi K, czy okno sygnału bez trybu
  stałego ma spójny "skręt" geometryczny trajektorii — odrębne od mostu
  M/S↔K #2 powyżej (tam druga wielkość to `ω1`, częstotliwość modalna
  K; tu `G_i`, topologia G). Pierwotna wersja propozycji zawierała
  jeszcze `ω1` (czyniąc operator trzy-gałęziowym mimo etykiety
  "M/S↔G") — usunięte na wyraźne życzenie użytkownika po zaflagowaniu
  niezgodności (patrz punkt 21 skilla). Stan PRZED testem na realnych
  danych (opis historyczny): brak wag `w1`/`w3`, progów `θ0`/`θG`,
  kontroli pozytywnej/negatywnej, jakiegokolwiek przebiegu na realnych
  danych. Pełny opis: `Axioms_G_TIMDR_Geometry.md`.

  **Wynik na realnych danych (2026-09-17, zadanie #64)**: uruchomiony
  na 3 domenach, `core/real_zero_mode_topology_bridge.py`, pełny wynik
  `docs/geometry/RESULT_MOBIUS_COHERENCE_BRIDGES_REAL_DATA.md`.
  140/240 komórek przeszło, wzorzec zgodny z oczekiwaniem sprzed testu:
  łożyska silny (`G_i` 30/30, pełna separacja), sejsmika częściowy
  (`G_i` 10/20), BTC brak (0/40 we wszystkich 4 metrykach). `MC_continuous`
  ma znane, nienaprawione zniekształcenie na domenach o dużym `Z0`
  (sejsmika). Klasyfikacja: **diagnostyka, nie selektor** (lekcja
  G-Rezonansu, punkt 11 skilla) — klasy pozytywna/negatywna były
  ustalone niezależnie od metryki w każdej domenie, metryka nigdy nie
  była użyta do samodzielnego wykrycia klas z nieoznakowanych danych.

  **Status (podniesiony 2026-09-18, na wyraźną prośbę użytkownika):
  USTALONY (diagnostyka)** — pełna definicja tieru i uzasadnienie:
  `TIMDR_Branch_Specification.md`, sekcja "Słownik statusów mostów
  kandydujących". Zakres wyniku (silny łożyska, częściowy sejsmika,
  zero BTC) bez zmian; pełne "ustalony" wymagałoby dodatkowo
  niezależnej replikacji i teoretycznego uzasadnienia analogicznego do
  mostu Fouriera, świadomie nieosiągniętych tym podniesieniem.

Powiązane: [`Axioms_K_TIMDR.md`](./Axioms_K_TIMDR.md) (równoległy zestaw,
domena modalna), [`Axioms_G_TIMDR_Geometry.md`](./Axioms_G_TIMDR_Geometry.md)
(równoległy zestaw, domena geometryczna — G8/G9 domykają analitycznie
związek skrętu powierzchniowego z Weingartenem, patrz wyżej),
[`Operators_N_TIMDR.md`](./Operators_N_TIMDR.md)
(operatory dla domeny modalnej), [`Resonance_M_Operator_Empiryczny.md`](./Resonance_M_Operator_Empiryczny.md)
(dowody i walidacja empiryczna cytowane powyżej), [`TIMDR_Twists.md`](./TIMDR_Twists.md)
(skonsolidowane formalne definicje wszystkich czterech znaczeń
"skrętu", w tym skrętu sygnałowego z Aksjomatu 4 powyżej),
[`TIMDR_Branch_Specification.md`](./TIMDR_Branch_Specification.md)
(formalna specyfikacja trzech gałęzi TIMDR — źródło prawdy dla
rozdziału M/S vs G vs K), [`../GLOSSARY_EN_PL.md`](../GLOSSARY_EN_PL.md)
(kanoniczne nazwy, rozgraniczenie "rezonans"/"skręt").
