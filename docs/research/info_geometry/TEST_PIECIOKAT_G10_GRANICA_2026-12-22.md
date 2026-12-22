# TEST NUMERYCZNY — nieregularny wypukły pięciokąt dla uogólnienia G10

Data: 2026-12-22
Status: rachunek numeryczny na jawnych współrzędnych; test kontrolny, nie walidacja empiryczna.

## Figura testowa

Wierzchołki w kolejności obiegu:
A=(0,0), B=(4,0), C=(4,2), D=(2,3), E=(0,2).

Wielokąt jest wypukły. Długości boków:
AB=4, BC=2, CD=sqrt(5), DE=sqrt(5), EA=2.
Obwód P0=8+2*sqrt(5), około 12.47213595.

Kąty wewnętrzne:
90°, 90°, około 116.565°, około 126.870°, około 116.565°.

## Obliczenia wspólnego promienia

Dla każdego boku liczymy:
R_i = a_i / [cot(theta_i/2)+cot(theta_(i+1)/2)].

Otrzymane ograniczenia w kolejności boków AB, BC, CD, DE, EA:
2.000000; 1.236068; 2.000000; 2.000000; 1.236068.

Zatem R_max = 1.23606798. Minimum osiągają dwa boki (BC i EA), a nie wszystkie pięć.

Suma cotangensów połówek kątów:
c_5 = 3.73606798.

Na granicy:
L0(R_max)=P0-2*R_max*c_5 = 3.23606798 > 0,
Lk(R_max)=2*pi*R_max = 7.76644415.

Wynik:
P(R_max)=0.29412083,
Q(R_max)=0.70587917.

## Wniosek

Nieregularny pięciokąt potwierdza kontrprzykład prostokąta: maksymalny dopuszczalny promień wspólny nie musi zerować wszystkich odcinków prostych. W tej figurze tylko dwa ograniczenia są aktywne, a trzy pozostałe odcinki zachowują łączną dodatnią długość.

To wzmacnia rozróżnienie:
- dla trójkąta wszystkie trzy ograniczenia są równe r_in;
- dla wielokąta ogólnego R_max jest minimum z ograniczeń i może mieć tylko część aktywną;
- Q=1 na granicy nie jest ogólną własnością wypukłych wielokątów.

Nie zmieniano kodu ani aksjomatów. Obliczenie wykonano bezpośrednio ze wzorów geometrycznych; nie uruchamiano jeszcze numerycznej konstrukcji polilinii dla pięciokąta.
