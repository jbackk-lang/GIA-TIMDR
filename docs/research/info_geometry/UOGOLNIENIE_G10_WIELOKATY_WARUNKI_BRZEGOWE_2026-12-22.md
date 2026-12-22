# BADANIE — granica uogólnienia G10 z trójkąta na wielokąty wypukłe

Data: 2026-12-22
Status: wynik analityczny dla standardowego zaokrąglania wielokąta; propozycja rozszerzenia badawczego, NIE zmiana aksjomatów G.

## 1. Punkt wyjścia w repozytorium

G10a definiuje dla trójkąta promień dopuszczalny przez ograniczenia długości boków:
R_max = min_ij a_ij / [cot(theta_i/2) + cot(theta_j/2)].
G10c używa sumy kątów zewnętrznych, aby otrzymać Lk = 2*pi*R, a G10e dowodzi szczególnej dla trójkąta tożsamości R_max = r_in oraz L0(R_max) = 0.

Ważne: G10e jawnie mówi „dla każdego trójkąta”. Nie mówi, że tożsamość zachodzi dla każdego wielokąta.

## 2. Uogólnienie konstrukcji na wypukły n-kąt

Niech wypukły wielokąt ma boki a_i, kąty wewnętrzne theta_i, indeksy cykliczne. Zaokrąglamy każdy wierzchołek łukiem o tym samym promieniu R, stycznym do obu sąsiednich boków.

Odcięcie na każdym końcu boku i wynosi:
t_i = R*cot(theta_i/2).
Pozostała długość boku pomiędzy łukami przy jego końcach:
ell_i(R) = a_i - R*[cot(theta_i/2) + cot(theta_(i+1)/2)].
Warunek konstrukcji:
R <= R_i := a_i / [cot(theta_i/2) + cot(theta_(i+1)/2)],
R_max = min_i R_i.

Wtedy, dla zakresu, w którym wszystkie pozostałe odcinki są nieujemne:
L0(R) = sum_i ell_i(R) = P0 - 2R*sum_i cot(theta_i/2).
Ponieważ suma kątów zewnętrznych wypukłego wielokąta wynosi 2*pi:
Lk(R) = R*sum_i(pi-theta_i) = 2*pi*R.
Zatem wzory na P=L0/(L0+Lk) i Q=1-P mają tę samą postać liniowo-homograficzną co w G10, z c_n=sum_i cot(theta_i/2).

## 3. Kluczowy wynik: własność graniczna trójkąta nie przechodzi automatycznie

Dla trójkąta G10e wykazuje, że WSZYSTKIE trzy ograniczenia boków dają ten sam promień, równy promieniowi okręgu wpisanego. W konsekwencji wszystkie trzy odcinki proste zanikają jednocześnie i L0(R_max)=0, więc Q dąży do 1.

Dla wielokąta ogólnego minimum R_i może być osiągnięte tylko na części boków. Pozostałe odcinki mogą nadal mieć dodatnią długość. Wtedy L0(R_max)>0, a więc Q(R_max)<1. To nie jest sprzeczność z G10e: tożsamość G10e jest trójkątna, a nie wielokątna.

### Kontrprzykład: prostokąt 4 × 2

Kąty wynoszą 90°, więc każda wartość cot(theta_i/2)=1. Dla boków długości 4 i 2:
- ograniczenia dla boków 4 dają R_i=4/2=2;
- ograniczenia dla boków 2 dają R_i=2/2=1;
- zatem R_max=1;
- obwód P0=12, c_4=4, zatem L0(1)=12-2*1*4=4;
- Lk(1)=2*pi.

Stąd:
P(R_max)=4/(4+2*pi) około 0.38898,
Q(R_max)=2*pi/(4+2*pi) około 0.61102.
Zaokrąglenie przy maksymalnym wspólnym promieniu nie degeneruje prostokąta 4×2 do okręgu. Dwa krótsze boki zanikają, ale dwa dłuższe pozostają.

Dla kwadratu o boku 2 wszystkie cztery ograniczenia są równe 1; wtedy L0(R_max)=0 i Q dąży do 1. To pokazuje, że osiągnięcie Q=1 zależy od współbieżności ograniczeń, a nie tylko od wypukłości.

## 4. Monotoniczność pozostaje dostępna

Dla wypukłego n-kąta:
c_n = sum_i cot(theta_i/2)
    >= n*cot((sum_i theta_i)/(2n))
    = n*cot((n-2)*pi/(2n))
    = n*tan(pi/n) > pi.

Zatem L(R)=P0-2R*(c_n-pi) maleje ściśle, a
P'(R) = -2*(c_n*Lk + pi*L0)/L^2 < 0
w zakresie, gdzie długości są nieujemne i L>0. W tej jednoparametrowej rodzinie P pozostaje ściśle malejące i ma odwrotność.

Nie wynika z tego jednak, że zakres P kończy się w zerze. Dla prostokąta 4×2 dolna wartość P to około 0.38898, nie 0.

## 5. Trzy pojęcia, których nie wolno utożsamiać

1. Obrót stycznej przy obchodzeniu brzegu: kierunek stycznej zmienia się łącznie o 2*pi dla wypukłej krzywej zamkniętej.
2. Sztywna rotacja obiektu: zmiana położenia/orientacji całej figury w przestrzeni; nie zachodzi tylko dlatego, że obchodzimy jej brzeg.
3. Skręt powierzchniowy G3: zmiana pola normalnych powierzchni T_S(p,dp)=norm(n(p+dp)-n(p)). Samo Lk=2*pi*R nie dowodzi niezerowego T_S ani rotacji bryły.

Dodatkowo G10 dotyczy krzywej brzegowej, natomiast G3–G9 dotyczą pola normalnych powierzchni. Łączenie tych wielkości wymaga osobnego odwzorowania i uzasadnienia.

## 6. Wnioski i następny test

- Uogólnienie Lk=2*pi*R i wzoru na L0 jest naturalne dla standardowego zaokrąglania wypukłego n-kąta stałym promieniem.
- Formuła na R_max jest minimum ograniczeń bokowych.
- Własność R_max=r_in, L0(R_max)=0 jest szczególna dla trójkątów i wybranych wielokątów o współbieżnych ograniczeniach (np. kwadratu), nie dla wielokątów wypukłych ogólnie.
- Należy sprawdzić numerycznie nieregularny pięciokąt i porównać obliczoną długość polilinii z formułą zamkniętą, analogicznie do testów verify_envelope_length.
- Nie proponuje się na tym etapie zmiany G2, G3 ani G10. To jest wydzielony wynik o granicach uogólnienia G10.

Weryfikacja statusu: wyprowadzenie analityczne i kontrprzykład prostokąta; nie uruchamiano testów repozytorium ani nie zmieniano implementacji.
