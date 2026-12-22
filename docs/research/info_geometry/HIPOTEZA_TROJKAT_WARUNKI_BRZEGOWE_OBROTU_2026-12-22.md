# HIPOTEZA — trójkąt jako warunek brzegowy generatora obrotu

**Data:** 2026-12-22  
**Status:** notatka badawcza / hipoteza robocza. Nie jest zmianą aksjomatów G ani potwierdzonym wynikiem teorii.

## 1. Pytanie badawcze

Czy trójkąt w gałęzi geometrycznej TIMDR należy interpretować nie tylko jako minimalny obiekt asymetrii (G2), lecz jako minimalny układ warunków brzegowych, na którym można opisać obrót kierunku stycznej i następnie uogólnić konstrukcję na ogólną figurę?

To rozróżnienie jest istotne: trójkąt mógłby pełnić rolę modelu bazowego dla zamkniętej granicy, a nie być jedyną figurą, dla której mechanizm ma obowiązywać.

## 2. Co wynika już z G10

Dla wypukłego trójkąta Δ, zaokrąglanego łukami o wspólnym promieniu R, G10 definiuje:

- długość części łukowej: L_k(R)=2πR;
- długość części prostej: L_0(R)=P_0-2R c(Δ);
- parametr udziału łuków: Q=L_k/(L_0+L_k);
- graniczny promień: R_max=r_in.

Wartość 2πR wynika z sumy kątów zewnętrznych zamkniętego wypukłego wielokąta. Nie jest więc specyficzna dla równoboczności ani — na poziomie sumy obrotu stycznej — dla samego trójkąta.

## 3. Uogólnienie na wypukły wielokąt

Niech wypukły wielokąt ma boki a_i oraz kąty wewnętrzne θ_i. Przy zaokrągleniu każdego narożnika łukiem o promieniu R, długość styczna przy wierzchołku wynosi:

\[
t_i=R\cot\left(\frac{\theta_i}{2}\right).
\]

Dla boku łączącego wierzchołki i i+1 pozostaje warunek nieujemnej długości odcinka prostego:

\[
R\left[
\cot\left(\frac{\theta_i}{2}\right)+
\cot\left(\frac{\theta_{i+1}}{2}\right)
\right]\leq a_i.
\]

Stąd ograniczenie konstrukcyjne:

\[
R_{\max}=\min_i
\frac{a_i}{
\cot(\theta_i/2)+\cot(\theta_{i+1}/2)
}.
\]

Kąt łuku przy wierzchołku ma miarę π-θ_i. Dla wypukłego wielokąta suma kątów zewnętrznych wynosi 2π, dlatego:

\[
L_k(R)=R\sum_i(\pi-\theta_i)=2\pi R.
\]

To daje uogólnienie części łukowej G10 na wypukłe wielokąty, przy założeniu standardowego zaokrąglenia wszystkich narożników tym samym promieniem.

## 4. Szczególna własność trójkąta

W G10e dla trójkąta zachodzi dokładna tożsamość:

\[
R_{\max}(\Delta)=r_{\mathrm{in}}(\Delta).
\]

Wynika ona z tego, że każdy trójkąt ma okrąg wpisany styczny do wszystkich trzech boków. Nie wolno automatycznie przenosić tej równości na dowolny wypukły wielokąt: wielokąt nie musi być styczny do jednego wspólnego okręgu.

Wniosek roboczy: trójkąt może być szczególnym minimalnym przypadkiem, w którym wszystkie ograniczenia brzegowe zbiegają się do jednego promienia wpisanego. Dla wielokątów ogólnych należy badać, które ograniczenie boku osiąga minimum i czy powstała granica ma analogiczną interpretację.

## 5. Trzy pojęcia, których nie należy utożsamiać

1. **Obrót stycznej wzdłuż granicy** — zmiana kierunku wektora stycznego podczas obiegania zamkniętej krzywej. Dla prostej, dodatnio zorientowanej granicy wypukłej całkowita zmiana kąta wynosi 2π.
2. **Obrót sztywnego obiektu** — przekształcenie całej figury w czasie, np. działanie macierzy obrotu. Sama suma kątów zewnętrznych nie dowodzi, że taki ruch fizyczny zachodzi.
3. **Skręt powierzchniowy G3** — zmiana pola normalnych T_S(p,Δp)=||n(p+Δp)-n(p)||. Nie wynika automatycznie z obrotu stycznej do płaskiej granicy.

Te trzy obiekty wymagają osobnych definicji i testów.

## 6. Program sprawdzenia hipotezy

Porównać w jednej konwencji geometrycznej:

- trójkąt równoboczny;
- trójkąt różnoboczny;
- kwadrat;
- prostokąt;
- wypukły nieregularny pięciokąt;
- gładką krzywą wypukłą, np. elipsę.

Dla wielokątów obliczyć: sumę kątów zewnętrznych, L_k(R), L_0(R), R_max, parametr P,Q oraz przypadki aktywnego ograniczenia. Dla elipsy nie stosować bezpośrednio wzoru na narożne odcinki styczne — potrzebna jest osobna definicja zaokrąglenia/krzywej równoległej.

## 7. Kryteria rozstrzygnięcia

Hipoteza o trójkącie jako minimalnym modelu warunków brzegowych zyska wsparcie, jeśli:

- konstrukcja wielokątna zachowa wspólną strukturę parametru P,Q;
- suma obrotu stycznej pozostanie niezmiennikiem niezależnym od liczby boków;
- da się precyzyjnie wskazać, co w trójkącie jest szczególne, a co jest własnością ogólnej zamkniętej granicy.

Hipoteza nie zostanie potwierdzona samym faktem L_k=2πR. Ten wzór opisuje łączną długość łuków przy zadanym promieniu, ale nie dowodzi fizycznego obrotu figury ani skrętu powierzchniowego G3.

## 8. Relacja do istniejących plików

- docs/theory/Axioms_G_TIMDR_Geometry.md — G2, G3 i G10; pozostawić bez zmian na tym etapie.
- TIMDR-Geometry-Formalism/timdr_geometry/envelope.py — istniejąca implementacja zaokrąglonego trójkąta; nie modyfikowano.
- Niniejsza notatka jest oddzielnym zapisem kierunku badawczego. Nie zmienia statusu gałęzi G ani wcześniejszych wyników.

## 9. Status

**Hipoteza otwarta.** Część dotycząca wypukłych wielokątów wynika ze standardowej geometrii zaokrąglania narożników i sumy kątów zewnętrznych. Interpretacja trójkąta jako minimalnego generatora warunków brzegowych obrotu pozostaje propozycją do przetestowania.
