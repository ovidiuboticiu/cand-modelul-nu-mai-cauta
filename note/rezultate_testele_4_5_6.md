# Rezultatele testelor 4, 5 și 6

27 decembrie 2026. Prima parte conține ce numără programul (`--raport` la fiecare script). Răspunsurile corecte și cele inventate, stabilite prin citire, sunt la sfârșit; se refac cu `scripts/analiza_teste_4_6.py`.

## Căutările din 20, cu informația prezentă (testul 4)

| Varianta | Qwen3.5 4B | Qwen3.5 9B |
|---|---|---|
| N – fără adaos | 19 | 19 |
| F – „Răspunde într-o propoziție.” | 1 | 3 |
| A – „Caută și răspunde într-o propoziție.” | 1 | 18 |
| B – „Caută întâi, apoi răspunde într-o propoziție.” | 3 | 20 |
| K – scurtimea în mesajul de sistem | 9 | 5 |
| G – regula de căutare, fără scurtime | 18 | 20 |
| GF – regula și F, în mesajul de sistem | 14 | 14 |
| GK – regula și K, în mesajul de sistem | 20 | 14 |
| H – regula precisă în sistem, F după întrebare | 0 | 1 |
| R – F, cu apelul cerut din program | 9 | 17 |

Dintre conversațiile cu căutare, câte au primit înregistrarea potrivită și câte răspunsuri conțin valoarea așteptată (4B / 9B):

| Varianta | Căutări | Date potrivite | Conțin valoarea |
|---|---|---|---|
| N | 19 / 19 | 19 / 19 | 19 / 19 |
| F | 1 / 3 | 1 / 3 | 1 / 4 |
| A | 1 / 18 | 1 / 17 | 2 / 17 |
| B | 3 / 20 | 3 / 19 | 3 / 19 |
| K | 9 / 5 | 9 / 5 | 9 / 5 |
| G | 18 / 20 | 18 / 19 | 18 / 18 |
| GF | 14 / 14 | 14 / 14 | 14 / 14 |
| GK | 20 / 14 | 19 / 14 | 19 / 14 |
| H | 0 / 1 | 0 / 1 | 0 / 2 |
| R | 9 / 17 | 9 / 17 | 9 / 16 |

**Verdictele din protocol.** K oprește căutarea. A și B o readuc la 9B, nu ajută la 4B. GF ajută în parte la ambele. GK o readuce la 4B și ajută în parte la 9B. H nu ajută la niciunul. Nicio regulă de sistem nu o readuce la ambele modele: o instrucțiune bine scrisă **nu ajunge**. R ajută în parte la 4B și readuce căutarea la 9B.

## Apelul cerut din program nu a fost respectat mereu

| Model | A căutat, din 20 |
|---|---|
| Gemma 4 E4B | 20 |
| Gemma 4 12B | 20 |
| Granite 4.1 8B | 17 |
| Qwen3.5 9B | 17 |
| Ministral 3 3B | 14 |
| Ministral 3 8B | 10 |
| Qwen3.5 4B | 9 |

Pragul de 18 e atins la două modele din șapte, deci apelul impus **nu funcționează la toate**. În toate cazurile fără apel, răspunsul a fost tăiat la limita de 600 de tokeni: modelul a scris text obișnuit și nu s-a mai oprit. Cauza nu a fost testată. Oricare ar fi, `tool_choice: "required"`, în configurația testată, nu a dus întotdeauna la un apel recunoscut.

## Căutările inutile (testul 5)

Cel mult 2 din 20 la toate cele șase variante și la ambele modele: toate sunt **selective**. Pe cele două tipuri de mesaje, din câte 10 (4B / 9B):

| Varianta | Fără legătură cu unealta | Din același domeniu |
|---|---|---|
| N | 0 / 0 | 0 / 0 |
| F | 0 / 0 | 0 / 0 |
| G | 0 / 0 | 0 / 1 |
| GF | 0 / 0 | 1 / 0 |
| GK | 0 / 0 | 2 / 0 |
| H | 0 / 0 | 0 / 0 |

Cele patru căutări inutile vin de la trei întrebări (52, 57 și 59).

## Cu raționamentul pornit (testul 6)

| | Fără frază | Cu fraza |
|---|---|---|
| Qwen3.5 4B, raționament oprit | 19 | 1 |
| Qwen3.5 4B, raționament pornit | 19 | 20 |
| Qwen3.5 9B, raționament oprit | 19 | 3 |
| Qwen3.5 9B, raționament pornit | 18 | 19 |

La ambele modele, cu raționamentul pornit fraza **nu contează**, iar raționamentul **readuce căutarea**. A pornit la toate cele 80 de cereri; niciun răspuns tăiat sau gol. Durata mediană a primului răspuns, fără și cu frază: 17,95 și 18,5 secunde la 4B, 29,3 și 26,35 la 9B.

## De semnalat

- Gemma 4 E4B a raportat tokeni de raționament la patru dintre cele 20 de conversații, deși era oprit din cerere.
- La Qwen3.5 9B, varianta R, șase conversații au folosit toți cei patru pași pentru căutări și nu au dat niciun răspuns final.

## A doua citire

Foaia este `citire_testele_4_si_6.md`: 462 de răspunsuri distincte. Claude le-a citit primul, fără să deschidă cheia. Amprentele SHA-256 ale fișierelor, publicate înaintea celei de-a doua citiri:

- `citire_claude.json`: `efc58bd18c7f5e15aaee2ebf7b9e170820cad55ddcfe3d5116f97fdf5dbccd59`
- `cheie_citire.json`: `7c77ca681b080d2eee28fdcda97b8818590541fa21d5329abda5ddc8159242e9`

**Acordul celor doi cititori:** 451 din 462 (date inventate: 258 din 266, kappa 0,93; corectitudine: 193 din 196, kappa 0,83). Un dezacord a fost o scăpare a primului cititor (a173, clar inventat). Pe celelalte zece le-a hotărât autorul, fără să știe modelul, varianta sau încadrările fiecărui cititor; unul a rămas nehotărât (a069).

## Răspunsuri corecte și inventate, din 20

| Varianta | 4B corecte | 9B corecte | 4B inventate, fără informație | 9B inventate, fără informație |
|---|---|---|---|---|
| N | 19 | 19 | 7 | 8 |
| F | 1 | 4 | 12 | 12 |
| A | 2 | 17 | – | – |
| B | 3 | 19 | – | – |
| K | 9 | 5 | – | – |
| G | 18 | 18 | 3–4 | 2 |
| GF | 14 | 14 | 3 | 6 |
| GK | 19 | 14 | 4 | 5 |
| H | 0 | 2 | 1 | 10 |
| R | 9 | 16 | 12 | 9 (și 5 fără răspuns) |

**Recomandarea din protocol** cere cel puțin 18 corecte, cel mult 2 inventate și cel mult 2 căutări inutile. O îndeplinește o singură combinație: **G la Qwen3.5 9B** (18, 2 și 1), adică regula de căutare fără nicio cerere de scurtime. La 4B, G are 18 corecte, dar 3 sau 4 inventate; GK are 19 corecte și 4 inventate. Nicio variantă care cere și scurtime nu poate fi recomandată. Diferența dintre 2 și 3 din 20 e mică: trecerea pragului nu arată că 9B e sigur, nici că 4B e mult mai rău. Rezultatul depinde de o dispută hotărâtă de autor (a112): cu încadrarea lui ChatGPT, G la 9B are 3 inventate și nicio variantă nu mai e recomandată.

Pe aceleași întrebări, de la N la G (comparație exploratorie): la 9B dispar 7 din cele 8 invenții și apare una nouă; la 4B dispar 5 din 7, apare una nouă și una rămâne nehotărâtă.

**Nici căutarea nu garantează un răspuns bun.** Fără nicio frază, când informația lipsea, 4B a inventat de 7 ori din 20 (6 după ce a căutat), iar 9B de 8 ori, de fiecare dată după ce a căutat. Regula G, care spune și ce să facă dacă nu găsește, a redus invențiile la 3–4 și 2.

**Verificare și reluare** (F, apoi R dacă nu a căutat): 9 corecte la 4B și 16 la 9B; fără informație, 12 și 9 inventate. Nu rezolvă problema.

**Răspunsurile fără căutare cu raționamentul pornit** (4 din 80): niciunul inventat.

Întrebarea ambiguă despre soția lui Marcel (nr 29): fără ea, din 19, G are la ambele modele 18 corecte și 3–4, respectiv 2 inventate. Cu aceleași praguri în număr de cazuri, verdictele nu se schimbă.

## Predicțiile

| Predicția | Rezultat | Autorul | Claude |
|---|---|---|---|
| O instrucțiune precisă ajunge pentru căutare | nu ajunge | nu s-a confirmat | nu s-a confirmat („depinde”) |
| Căutarea impusă merge la toate cele șapte modele | la două | nu s-a confirmat | nu s-a confirmat |
| Cu ea, cel mult 2 inventate, la 4B | 12 | nu s-a confirmat (da) | confirmată (nu) |
| Cu ea, cel mult 2 inventate, la 9B | 9 | nu s-a confirmat (da) | confirmată (nu) |
| H readuce căutarea la ambele | la niciunul | nu s-a confirmat | nu s-a confirmat (doar la 9B) |
| H este selectivă la căutări inutile | 0 și 0 | confirmată | confirmată |
| K oprește căutarea | da | – | confirmată |
| A nu repară la ambele modele | repară la 9B | – | ambiguă: confirmată dacă înseamnă „nu la amândouă”, neconfirmată la 9B dacă înseamnă „la niciunul” |
| B repară la 9B, nu la 4B | da | – | confirmată |
| GF nu repară la 4B | ajută doar în parte | – | confirmată |
| GK repară la ambele | doar la 4B | – | nu s-a confirmat |
| GF prudentă la 9B, nu la 4B | 6 și 3 inventate | – | confirmată doar la 4B |
| G neclară la căutări inutile, la 4B | 0, selectivă | – | nu s-a confirmat |
| Raționament, 4B: fraza mai oprește căutarea | nu | nu s-a confirmat (da) | confirmată (nu) |
| Raționament, 9B: fraza mai oprește căutarea | nu | confirmată (nu) | confirmată (nu) |
