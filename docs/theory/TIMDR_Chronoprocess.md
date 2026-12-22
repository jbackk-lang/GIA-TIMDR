# Chronoproces Ξ=(T,x,Γ,φ) — most między trzema gałęziami TIMDR

> **Status: konstrukcja formalna trzech projekcji z działającym, testowalnym kodem w czterech repo-siostrach (patrz §6). Chronoproces pozostaje warstwą operacyjną, a nie pełną implementacją nadrzędnych aksjomatów struktury, geometrii, sygnału i informacji.**
>
> **Warstwa nadrzędna:** [Axioms_0_Primary_Structure_Signal_Information.md](./Axioms_0_Primary_Structure_Signal_Information.md) porządkuje założenia i zakres pojęcia sygnału. Nie zmienia definicji T jako indeksu w tym dokumencie.

## Geneza

Sekcja 7.3 głównego README (`t_lokalne=f(τ_globalne)`) od dawna
postulowała, że czas lokalny jest projekcją stanu globalnego pola —
ale bez formalnej definicji `f`. Pierwsza próba uogólnienia tego na
trzy gałęzie TIMDR (M/S, G, K) na raz — "czas jako powierzchnia
zakrzywiona w G, czas jako moduł w K" — miała realny błąd: pojedyncza
trajektoria czasu jest krzywą 1D, nie ma operatora kształtu (błąd
kategorii, nie literówka), a `f` w K było postulowane bez żadnej
definicji dziedziny/przeciwdziedziny. Konstrukcja poniżej to poprawka
tamtej próby — zbudowana tak, żeby nie łamać zasady nieredukowalności
gałęzi z `TIMDR_Branch_Specification.md`.

## 1. Nośnik T i trzy niezależne rzuty

W świetle warstwy nadrzędnej A0-A13 (Axioms_0_Primary_Structure_Signal_Information.md) należy zachować rozróżnienie: T jest indeksem uporządkowania próbek w implementacji, a nie samą fizyczną naturą czasu. Rzut M/S jest pomiarową reprezentacją przejawów sygnałowych; rzut G opisuje wybrane relacje geometryczne. Ich odrębność typów matematycznych nie oznacza ontologicznego braku związku.

`T` — uporządkowany zbiór chwil (np. znaczniki czasu). To NIE jest
"czas" żadnej gałęzi — czysty indeks, czytany inaczej przez każdą z
nich. Chronoproces:

```
Ξ = (T, x, Γ, φ)
  x: T → ℝᵈ           -- gałąź M/S
  Γ: T×I → ℝ³          -- gałąź G (I: domena "sąsiednich" trajektorii)
  φ: T → (f,φ,A)       -- gałąź K
```

**Brak automatycznej identyfikacji operatorów między rzutami.**
Chronoproces nie zakłada, że "czas" jest tym samym obiektem
matematycznym w M/S, G i K. To rozróżnienie typów i operatorów nie
oznacza ontologicznego odizolowania gałęzi. Jawne odwzorowania między
reprezentacjami są dopuszczalne, ale wymagają definicji i walidacji.
Kod: `TIMDR-Time-Formalism/timdr_time/chronoprocess.py`
— trzy oddzielne metody dostępowe, zero logiki spinającej wyniki jednej
gałęzi z drugą (jedyny, jawnie wyodrębniony wyjątek: §5 niżej).

## 2. Rzut M/S — tempo i drift

`tempo(t)=t[i+1]-t[i]`, `drift(t)=tempo_zmierzone(t)-tempo_nominalne`
(wymaga jawnego zegara referencyjnego). Czysta reinstancja istniejącego
obiektu `x:T→ℝᵈ` z `Axioms_S_TIMDR_Signal.md` — **zero nowych
aksjomatów**. Detektory anomalia/defekt/skręt z §1 skilla
`timdr-signal-framework`, zastosowane wprost do tempa/driftu.

**Kod:** `TIMDR-Math-Formalism/timdr_formalism/chronosignal.py`.

## 3. Rzut G — kongruencja Γ(t,s)

Naprawa błędu z genezy: pojedyncza trajektoria (krzywa 1D) nie ma
operatora kształtu. Potrzeba RODZINY trajektorii `{γ_s}_{s∈I}`,
`Γ(t,s)=γ_s(t)`, żeby obraz `S=Γ(T×I)⊂ℝ³` był prawdziwą powierzchnią
2D — wtedy `n(p)`, `S_p`, `T_S(p)` z Aksjomatów G3/G8/G9 działają
dosłownie, bez metafory. Trzy kanoniczne przykłady o znanej
analitycznie krzywiźnie (płaska/walcowa/sferyczna kongruencja) — domena
`I` (co dokładnie parametryzuje "sąsiednie" trajektorie) zostaje
decyzją modelową, nie matematycznym rozstrzygnięciem.

**Analogia, nie równoważność:** konstrukcja odpowiada matematyce
kongruencji geodezyjnych w OTW (ekspansja/ścinanie/skręt, równanie
Raychaudhuriego) — krzywizna kongruencji mówi o zbieżności/rozbieżności
sąsiednich procesów w czasie. Rozkład θ/σ/ω **NIE jest zaimplementowany
ani wyprowadzony** — to była wskazana analogia uzasadniająca sensowność
`T_S` tutaj, nie twierdzenie o równoważności.

**Kod:** `TIMDR-Geometry-Formalism/timdr_geometry/chronocongruence.py`.

**Powiązanie z Aksjomatem G10 (dodany później, ta sama sesja).** Jeden
generator `γ_s` rodziny `{γ_s}` — pojedyncza trajektoria 1D — może być
czytany jako obwiednia w sensie G10 (`Axioms_G_TIMDR_Geometry.md`):
`(P,Q)` z G10b charakteryzowałoby TĘ JEDNĄ krzywą (jej udział
prostoliniowy/łukowy), podczas gdy `T_S`/`W_S` z G3/G8/G9
charakteryzuje POWIERZCHNIĘ `S=Γ(T×I)` powstałą z CAŁEJ rodziny — dwa
różne, uzupełniające się poziomy (krzywa vs. rodzina krzywych/
powierzchnia), nie to samo pojęcie pod dwiema nazwami. To jest
obserwacja strukturalna, NIE zaimplementowana i nie wymagana przez
istniejący kod `chronocongruence.py` — zero zmian w Ξ, zgodnie z
zasadą "zero nowych aksjomatów" tego dokumentu (G10 sam jest
aksjomatem gałęzi G, nie częścią Chronoprocesu).

## 4. Rzut K — mapa synchronizacji faz f

Formalizuje dosłownie `t_lokalne=f(τ_globalne)` z §7.3 głównego README:
dwie modalności `(f,φ,A)` (Aksjomat 3), lokalna i globalna; `f` znajduje
taki `t_lokalne`, przy którym faza chwilowa `θ(t)=2πft+φ` (argument
sinusa z Aksjomatu 4) oscylatora lokalnego zrównuje się z fazą chwilową
globalnego w chwili `τ_globalne`:

```
t_lokalne = (f_globalne/f_lokalne)·τ_globalne + (φ_globalne-φ_lokalne)/(2π·f_lokalne)
```

**Granica zakresu:** ta mapa jest AFINICZNA, bo Aksjomaty K3/K4
modelują modalność jako oscylator o stałych parametrach, nie sprzężony
(Kuramoto-style). Pełniejsza, nieliniowa wersja wymagałaby rozszerzenia
`Axioms_K_TIMDR.md` o dynamikę sprzężenia — jawnie NIE zrobione tutaj.
Zero nowych aksjomatów; K miało dotąd zero implementacji kodu w ogóle,
to jest pierwsza.

**Kod:** `TIMDR-Modal-Formalism/timdr_modal/phase_sync.py`.

## 5. Most Fouriera M/S↔K — jawne odwzorowanie między reprezentacjami

Most Fouriera łączy reprezentację sygnału w dziedzinie czasu
`x(t)` z reprezentacją częstotliwościową przez modalności `(f,φ,A)`.
Dla skończonego, równomiernie próbkowanego sygnału rzeczywistego FFT
jest dokładną transformatą dyskretną; nie utożsamia obiektów M/S i K
ani nie jest modelem fizycznej dualności korpuskularno-falowej fotonu.
Nierówność czas–częstotliwość Gabora ma matematyczną analogię do
nierówności położenie–pęd Heisenberga, ponieważ obie dotyczą par
zmiennych sprzężonych transformacją Fouriera. To jest uzasadnienie
matematyczne zakresu mostu, nie twierdzenie o fizyce fotonu. Jest to
jedyny, jawnie oznaczony wyjątek od zasady "zero mostów" z §1.

Wyprowadzono ręcznie w tej sesji (nie przepisane z pamięci): dla
impulsu gaussowskiego `Δt·Δf=1/(4π)` dokładnie, niezależnie od
szerokości impulsu — granica Gabora/Heisenberga OSIĄGANA (nie tylko
spełniona). Pełne wyprowadzenie w nagłówku pliku źródłowego.

**Kod:** `TIMDR-Time-Formalism/timdr_time/fourier_bridge.py`.

**Zakres jawnie ograniczony (dopisane po eksploracji 2026-09-15):**
`Δt·Δf=1/(4π)` jest dokładne tylko dla pojedynczego, idealnego impulsu
gaussowskiego. Na trzech realnych domenach (sejsmika, wibracje łożysk,
finanse) zdarzenia wycięte z `anomalia_flags()` dały rozjechany,
niestabilny rozkład tego iloczynu, nawet po filtrze kształtu — most
Fouriera NIE jest ogólnym narzędziem diagnostycznym dla dowolnych
zdarzeń M/S↔K. Pełny wynik:
`TIMDR-Time-Formalism/docs/RESULT_FOURIER_BRIDGE_SCOPE.md`; zakres
formalny dopisany w `Axioms_K_TIMDR.md` i `Axioms_S_TIMDR_Signal.md`.

## 6. Status uczciwie

**Aktualna weryfikacja CI:** workflow `Repository regression checks` dla commitu
`582d7380` zakończył się statusem `success`. Wszystkie trzy zadania workflow
przeszły, w tym komplet czterech zestawów formalizmów. To jest aktualny
wynik wykonania automatycznych testów na GitHub Actions; historyczne wyniki
lokalne poniżej nie są używane jako zamiennik tego przebiegu.

| Element | Repo | Aktualny dowód wykonania |
|---|---|---|
| M/S: sygnał i protokół | `TIMDR-Math-Formalism` | ✅ **370 passed** (`Test Math formalism`). |
| G: geometria | `TIMDR-Geometry-Formalism` | ✅ **123 passed** (`Test Geometry formalism`), w tym regresja znaku krzywizny i walidacji siatek. |
| K: modalność | `TIMDR-Modal-Formalism` | ✅ **42 passed, 5 skipped** (`Test Modal formalism`); pominięte testy nie są zaliczone. |
| Czas i most Fouriera | `TIMDR-Time-Formalism` | ✅ **38 passed** (`Test Time formalism and Fourier bridge`), w tym testy walidacji nośnika Chronoprocesu i 18 funkcji testowych mostu Fouriera. |

**Granica wniosku:** zielony CI potwierdza, że wskazane testy wykonały się
pomyślnie na środowisku workflow. Nie dowodzi automatycznie prawdziwości
wszystkich aksjomatów, poprawności wszystkich możliwych danych wejściowych
ani empirycznej skuteczności formalizmów poza zakresem testów.

## Powiązane

- [`TIMDR_Branch_Specification.md`](TIMDR_Branch_Specification.md) —
  zasada odrębności formalizmów i wymóg jawnego definiowania mostów.
- [`TIMDR_Twists.md`](TIMDR_Twists.md) — dyscyplina "to samo słowo,
  inny obiekt", ten sam duch co §1 powyżej.
- [`Axioms_S_TIMDR_Signal.md`](Axioms_S_TIMDR_Signal.md),
  [`Axioms_G_TIMDR_Geometry.md`](Axioms_G_TIMDR_Geometry.md),
  [`Axioms_K_TIMDR.md`](Axioms_K_TIMDR.md) — żadna nie zmieniona przez
  ten dokument.
- Główne README, §7.3 "Czas lokalny jako projekcja τ globalnego" —
  oryginalny postulat, który §4 powyżej formalizuje.
- `GIA-TIMDR/SKILL_timdr-signal-framework.md` §4 — skrót tej
  konstrukcji w formie wzorca wielokrotnego użytku.


## 7. Rozszerzenie pomiarowe — dynamika sygnału x(T)

Wersja Chronoprocesu w repozytorium siostrzanym `TIMDR-Time-Formalism` została rozszerzona zgodnie wstecznie o opcjonalny argument `signal`:
```python
Chronoprocess(T=sample_times, signal=measured_values)
```

Nowe operatory:
- `x_rate()` — pierwsza różnica sygnału podzielona przez rzeczywisty odstęp T;
- `x_acceleration()` — zmiana szybkości sygnału pomiędzy środkami kolejnych przedziałów.

Walidacja wymaga skończonego, ściśle rosnącego T oraz skończonego sygnału o tej samej liczbie próbek. Dotychczasowe wywołanie `Chronoprocess(T)` i trzy delegacje gałęzi pozostają zachowane.

**Zakres:** to umożliwia Chronoprocesowi analizę zmiany mierzonego sygnału, a nie tylko różnicowania znaczników czasu. Nie zmienia definicji fizycznego czasu, nie łączy automatycznie gałęzi M/S, G i K i nie implementuje rekonstrukcji geometrii brzegowej.

### Kontrola na danych rzeczywistych

W repozytorium GIA-TIMDR zapisano eksperyment permutacyjny na dwóch zapisach HHZ Ridgecrest 2019 (CLC i RIO). We wszystkich sześciu oknach rzeczywista kolejność próbek miała autokorelację opóźnienia 1 znacznie większą niż 200 permutacji zachowujących multizbiór amplitud; RMS pierwszej różnicy był również mniejszy niż w permutacjach. Wynik pokazuje, że kolejność próbek niesie mierzalną strukturę dynamiczną. Nie identyfikuje jej fizycznego źródła i nie dowodzi krzywizny ani rekonstrukcji geometrii.

Pełne wyniki, ograniczenia i procedura powtórzenia: [eksperyment na danych sejsmicznych](../research/info_geometry/EXPERIMENT_REAL_SIGNAL_ORDER_CHRONOPROCESS_2026-12-22.md).


## 8. Korekta interpretacji projekcji i rozszerzona analiza sygnału

Odrębność formalna rzutów M/S, G i K oznacza, że mają one różne typy obiektów, operatory i warunki poprawności. **Nie oznacza ontologicznego odizolowania gałęzi ani zakazu istnienia relacji między opisywanymi procesami.** Każde przejście między reprezentacjami musi być jednak jawne, określone matematycznie i osobno zwalidowane. Chronoproces nie utożsamia operatorów tylko dlatego, że występują w jednym modelu.

W rozszerzeniu pomiarowym należy rozróżniać:
- (x(T)) — zarejestrowany przebieg;
- (x_{rate}) — tempo zmian mierzone względem rzeczywistych odstępów T;
- (x_{acceleration}) — zmianę tempa między środkami kolejnych przedziałów.

Eksperyment Ridgecrest wykazał, że te trzy poziomy mogą mieć różne charakterystyki autokorelacyjne. Nie wolno ich sprowadzać do jednej „miary informacji” ani automatycznie utożsamiać z krzywizną lub geometrią ośrodka.

Globalne permutowanie próbek jest wyłącznie kontrolą kontrastującą oryginalną kolejność z losowym tasowaniem. Nie uzasadnia formalnego p-value dla silnie autokorelacyjnych danych. Kontrole blokowe i detrendowanie wskazują, że obserwacja zależności od kolejności jest odporna na część prostych zmian kontroli, ale nadal wymaga testów na innych zdarzeniach, stacjach, pasmach i odpowiedziach instrumentów.

**Aktualny status:** nowa analiza jest eksploracyjna; kod eksperymentu został rozszerzony, ale nie deklaruje się wykonania nowego skryptu ani kompletu testów Python w tej sesji. Szczegóły i tabele: [raport rozszerzonego eksperymentu](../research/info_geometry/EXPERIMENT_REAL_SIGNAL_ORDER_CHRONOPROCESS_2026-12-22.md).
