# DRUGI ETAP SYNTEZY — warunki poprawnego wnioskowania po transformacji

Data: 2026-12-22  
Status: analiza formalna istniejących notatek i skryptów repozytorium; nowa hipoteza porządkująca, bez zmiany aksjomatów TIMDR i bez twierdzenia o empirycznym potwierdzeniu.

## 1. Co sprawdzono

Porównano wcześniejszą syntezę paradoksów z istniejącymi materiałami w `docs/research/info_geometry/`, w szczególności:

- `CHRONOPROCES_CZAS_JAKO_INFORMACJA.md`;
- `HIPOTEZA_CZAS_OBIEKTU_INFORMACJA.md`;
- `GENERATOR_KANAL_ODBIORNIK.md`;
- `AUDYT_TESTU_WIELOGALEZIOWEGO.md`;
- `relational_information_intervention.py`;
- `relational_causal_homometry.py`;
- `relational_sequence_test.py`;
- `relations_independent_probe.py`;
- `phase_triplets_comparison.py`;
- `spectral_phase_stft_test.py`.

To ważne: repozytorium ma już testy syntetyczne dotyczące kolejności zdarzeń, relacji czasowych, fazy, pamięci procesu i identyfikowalności źródła. Nie należy budować równoległego, dublującego programu pod hasłem „paradoksy”. Należy sprawdzić, czy paradoksy dają lepszą zasadę interpretacji tych testów.

## 2. Korekta wspólnego mianownika

Samo „niedopasowanie opisu do obiektu” jest za szerokie. Precyzyjniejszy kandydat brzmi:

**Granica poprawnego wnioskowania: własność lub wniosek wolno przenieść przez operację tylko wtedy, gdy dziedzina, definicje i warunki zachowania tej własności pozostają spełnione.**

To nie jest jedna przyczyna wszystkich paradoksów. To wspólny poziom kontroli poprawności rozumowania.

Rozdzielamy trzy sytuacje:

1. **Redukcja reprezentacji** — obserwacja `π(X)` pomija część rozróżnień. Dwa różne stany mogą mieć ten sam opis.
2. **Zmiana operacji lub kolejności** — agregacja, granica, permutacja albo transformacja nie musi zachowywać wyniku wcześniejszego opisu.
3. **Naruszenie dziedziny/definicji** — użyta własność, miara albo reguła tworzenia obiektów nie jest dopuszczona dla rozważanych elementów.

Formalnie, jeżeli `π : X → Z` jest reprezentacją, a `T : X → X` operacją, to pytamy, czy istnieje poprawnie określona `T̄ : Z → Z`, taka że:

```text
π(T(x)) = T̄(π(x))
```

Warunek ten jest mocny: jeśli dwa obiekty mają ten sam opis `π(x₁)=π(x₂)`, to po transformacji muszą nadal mieć ten sam opis `π(T(x₁))=π(T(x₂))`. W przeciwnym razie transformacja nie jest jednoznacznie odtwarzalna z samej reprezentacji Z.

Nie zawsze jednak problemem jest brak takiego `T̄`. W Banachu–Tarskim i Russellu ważniejsze jest to, czy w ogóle wolno użyć danej miary lub reguły definicji. Dlatego warunek komutacji trzeba uzupełnić kontrolą dziedziny i legalności operacji.

## 3. Macierz sześciu paradoksów

| Przypadek | Operacja centralna | Co pozostaje niezmienione / co jest ograniczone | Gdzie powstaje pułapka |
|---|---|---|---|
| Hotel Hilberta | bijektywne przesunięcie indeksów pokoi | liczność zbioru przeliczalnego; bijekcja zachowuje liczbę elementów w sensie mocy | intuicja skończonego „pełnego hotelu” przeniesiona na nieskończony zbiór; nie ma utraty informacji w samej bijekcji |
| Banach–Tarski | rozkład na skończenie wiele części i izometrie | izometrie zachowują zwykłą miarę na zbiorach mierzalnych; użyte części nie są mierzalne w sensie Lebesgue’a | przeniesienie addytywności zwykłej objętości na części, dla których ta miara nie jest zdefiniowana |
| Zenon | nieskończony podział drogi/czasu i przejście graniczne | granica sum częściowych może być skończona | utożsamienie „nieskończenie wiele etapów” z „nieskończonym czasem/dystansem”; pominięcie zbieżności |
| Simpson | agregacja grup z różnymi wagami | zależności warunkowe mogą być stabilne, lecz średnia globalna zależy od udziałów grup | porównanie średnich po zmianie wag i struktury grup tak, jakby warunki były te same |
| Russell | samoodniesienie w regule tworzenia zbioru | poprawna teoria zbiorów ogranicza schematy tworzenia zbiorów | zastosowanie nieograniczonej zasady „zbierz wszystkie obiekty spełniające predykat” do predykatu odnoszącego się do własnej przynależności |
| Trójkąt | nieustalone w tej syntezie | brak podstaw do wskazania niezmiennika | bez wiernej definicji konstrukcji nie wolno dopisywać mu mechanizmu |

### Wniosek z macierzy

Nie ma jednego niezmiennika matematycznego wspólnego dla wszystkich sześciu. Wspólna jest dyscyplina: przed przeniesieniem wniosku trzeba wskazać operację, dziedzinę i dokładnie tę własność, która ma być zachowana.

To mocniejszy i bezpieczniejszy kierunek niż twierdzenie, że wszystkie paradoksy są przypadkami utraty informacji.

## 4. Najważniejszy most do istniejących badań sygnałowych

Najbliższy sygnałom jest Simpson, ale nie dlatego, że sygnał jest „paradoksalny”. Chodzi o to, że wynik globalny może zależeć od sposobu grupowania i wag.

Drugi mocny most to reprezentacja relacyjna: opis oparty wyłącznie na MIN–MAX może nie odróżniać przebiegów, których różni porządek zdarzeń, odstępy albo faza.

W repozytorium są już konstrukcje, które badają te przypadki:

- `relational_information_intervention.py`: stałe lokalne trójki MIN/MAX/czas, ale dwa różne uporządkowane wzorce odstępów; jawny model pamięci zależnej od kolejności zdarzeń;
- `relational_causal_homometry.py`: wzorce o zgodnych wielozbiorach odległości par, lecz różnym układzie relacji; test obserwacyjny i interwencyjny;
- `relational_sequence_test.py`: porównanie globalnej trójki z cechami relacyjnymi i pełnym przebiegiem;
- `relations_independent_probe.py`: zestawienie relacji zdarzeń, surowego przebiegu i niezależnych sond stanu;
- `phase_triplets_comparison.py` oraz `spectral_phase_stft_test.py`: porównanie cech czasowych, relacji, fazy i reprezentacji widmowych.

**Status dowodowy:** odczytano kod tych skryptów, ale sama obecność skryptu nie jest wynikiem eksperymentu. W tej notatce nie podaję dokładności ani R², bo nie uruchamiano ich ponownie i nie weryfikowano środowiska/wyjść. Są to eksperymenty syntetyczne; nawet ich pozytywny wynik nie zastępuje walidacji na rzeczywistych sygnałach.

## 5. Nowy protokół: test komutacji i test agregacji

### A. Test reprezentacji i operacji

Dla każdej reprezentacji `π` oraz transformacji `T` przygotować pary:

- `x₁ ≠ x₂`, ale `π(x₁)=π(x₂)`;
- zastosować tę samą transformację `T`;
- sprawdzić, czy `π(T(x₁))=π(T(x₂))`.

Jeśli nie, reprezentacja nie wystarcza do przewidzenia wyniku tej transformacji. To daje konkretny, falsyfikowalny test utraty rozróżnialności.

Kandydaci:
- `π₁(x)`: MIN–MAX;
- `π₂(x)`: MIN–MAX plus czasy ekstremów;
- `π₃(x)`: uporządkowane odstępy między zdarzeniami;
- `π₄(x)`: moduł widma;
- `π₅(x)`: moduł i faza / reprezentacja zespolona;
- `π₆(x)`: pełny przebieg.

Transformacje:
- permutacja kolejności próbek;
- odwrócenie czasu;
- lokalne przesunięcie zdarzeń;
- zmiana tempa zegara;
- filtracja i zmiana odbiornika;
- agregacja okien/grup.

Nie należy oczekiwać, że każda reprezentacja zachowa się dobrze dla każdej transformacji. Wynikiem ma być macierz zakresu stosowalności, a nie pojedynczy ranking „najlepszej informacji”.

### B. Test Simpsona dla sygnałów

1. Z góry zdefiniować grupy (np. zakresy amplitudy, klasy tła, typy kanału lub przedziały SNR).
2. W każdej grupie obliczyć osobno relację cechy do celu.
3. Zmienić wyłącznie proporcje grup, bez zmiany rozkładów wewnątrz grup.
4. Sprawdzić, czy trend globalny odwraca się mimo stabilnych trendów warunkowych.
5. Raportować jednocześnie wyniki grupowe, wagi grup i wynik globalny.

To odróżnia rzeczywistą zmianę sygnału od zmiany mieszanki obserwacji. Nie wolno używać etykiety celu do tworzenia grup, jeśli prowadziłoby to do przecieku.

### C. Kontrola identyfikowalności

Każdy wynik musi rozdzielać:
- zmianę źródła;
- zmianę kanału;
- zmianę odbiornika;
- zmianę zegara/próbkowania;
- zmianę reprezentacji;
- brak możliwości rozstrzygnięcia.

Wynika to z istniejącego audytu G/H/R: różne przyczyny mogą dawać tę samą obserwację. Jeżeli nie ma pomiaru referencyjnego lub wystarczających założeń, poprawną odpowiedzią może być UNKNOWN, a nie przypisanie zmiany źródłu.

## 6. Hipotezy do rozstrzygnięcia

**H1 — niewystarczalność reprezentacji:** dla części zadań istnieją pary przebiegów o identycznym MIN–MAX, lecz różnym wyniku po transformacji lub różnej przyszłości procesu.

**H2 — wartość relacji:** dodanie jawnych relacji czasowych poprawia predykcję na niezależnych sesjach względem MIN–MAX, a poprawa znika po zniszczeniu kolejności relacji.

**H3 — efekt mieszania:** w części zadań wynik globalny zmienia się po zmianie proporcji grup, mimo niezmienionych zależności wewnątrz grup.

**H4 — granica identyfikowalności:** część zmian widocznych w odbiorniku nie daje się przypisać źródłu bez dodatkowej referencji.

Każda hipoteza może zostać obalona. Wynik zerowy jest informacyjny: oznacza, że w danym zadaniu dodatkowa relacja nie wnosi użytecznej informacji.

## 7. Decyzja i kolejność dalszej pracy

1. Nie rozwijać teraz geometrii trójkąta jako wyjaśnienia sygnałów.
2. Najpierw uruchomić i zweryfikować istniejące testy relacyjne oraz fazowe w zamrożonym środowisku; zapisać dokładne wersje bibliotek, ziarna, wyniki i podział danych.
3. Dodać kontrolowany test agregacji Simpsona, bo to najważniejszy brakujący odpowiednik jednego z pięciu znanych mechanizmów.
4. Dopiero po audycie wyników porównać, czy wszystkie trzy rodziny testów (relacje, agregacja, identyfikowalność) można opisać wspólnym warunkiem poprawnego przenoszenia wniosków.
5. Paradoks Russella i Banacha–Tarskiego traktować jako kontrolę negatywną dla zbyt łatwego przenoszenia intuicji „informacyjnych” na każdy paradoks.

Nie zmieniono kodu, wag, aksjomatów ani formalizmu TIMDR.
