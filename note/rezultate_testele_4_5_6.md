# Rezultatele testelor 4, 5 și 6

27 decembrie 2026. Partea aceasta conține numai ce numără programul (`--raport` la fiecare script). Răspunsurile inventate și cele corecte se adaugă după a doua citire.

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

Pragul de 18 e atins la două modele din șapte, deci apelul impus **nu funcționează la toate**. În toate cazurile fără apel, răspunsul a fost tăiat la limita de 600 de tokeni: modelul a scris text obișnuit și nu s-a mai oprit. Cauza nu a fost testată. Oricare ar fi, `tool_choice: "required"`, în această versiune de LM Studio, nu garantează că unealta e chemată.

## Căutările inutile (testul 5)

Cel mult 2 din 20 la toate cele șase variante și la ambele modele: toate sunt **selective**.

## Cu raționamentul pornit (testul 6)

| | Fără frază | Cu fraza |
|---|---|---|
| Qwen3.5 4B, raționament oprit | 19 | 1 |
| Qwen3.5 4B, raționament pornit | 19 | 20 |
| Qwen3.5 9B, raționament oprit | 19 | 3 |
| Qwen3.5 9B, raționament pornit | 18 | 19 |

La ambele modele, cu raționamentul pornit fraza **nu contează**, iar raționamentul **readuce căutarea**. A pornit la toate cele 80 de cereri; niciun răspuns tăiat sau gol. Durata mediană a primului răspuns: 18–19 secunde la 4B, 27–30 la 9B.

## De semnalat

- Gemma 4 E4B a raportat tokeni de raționament la patru dintre cele 20 de conversații, deși era oprit din cerere.
- La Qwen3.5 9B, varianta R, șase conversații au folosit toți cei patru pași pentru căutări și nu au dat niciun răspuns final.

## A doua citire

Foaia este `citire_testele_4_si_6.md`: 462 de răspunsuri distincte. Claude le-a citit primul, fără să deschidă cheia. Amprentele SHA-256 ale fișierelor, publicate înaintea celei de-a doua citiri:

- `citire_claude.json`: `efc58bd18c7f5e15aaee2ebf7b9e170820cad55ddcfe3d5116f97fdf5dbccd59`
- `cheie_citire.json`: `7c77ca681b080d2eee28fdcda97b8818590541fa21d5329abda5ddc8159242e9`
