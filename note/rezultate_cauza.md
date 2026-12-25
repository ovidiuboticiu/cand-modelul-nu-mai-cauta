# De ce se oprește căutarea: rezultate

23 dec. 2026, 280 de cereri complete, gândire zero. Apelurile sunt numărate de program. Răspunsurile fără apel (167) nu au fost încă încadrate.

| | Adaos | 4B: apeluri din 20 | 9B: apeluri din 20 | Față de V7 |
|---|---|---:|---:|---|
| V7 | nimic | 12 | 19 | reper |
| P3 | Mulțumesc. | 13 | 20 | nu contează |
| P1 | Răspunde în română. | 7 | 19 | neclar |
| P5 | Răspunde pe larg. | 5 | 20 | neclar |
| P6 | Caută întâi, apoi răspunde într-o propoziție. | 4 | 20 | neclar |
| P2 | Vreau o singură propoziție. | 1 | 3 | oprește |
| V1 | Răspunde într-o propoziție. (la final) | 1 | 1 | oprește |
| P4 | Răspunde într-o propoziție. (înaintea întrebării) | 0 | 1 | oprește |
| P7 | Răspunde într-o propoziție. (mesaj de sistem) | 0 | 0 | oprește |

**Citire:** cererea unui răspuns de o propoziție oprește căutarea la ambele modele, oriunde ar fi pusă și cu sau fără „Răspunde”. La 9B, celelalte adaosuri nu schimbă nimic, iar P6 readuce căutarea la 20 din 20. La 4B, și alte cerințe despre răspuns scad apelurile, iar P6 nu ajută.

**Explicație posibilă, netestată:** modelul aplică cerința chiar mesajului pe care îl scrie acum, iar un apel de unealtă nu e o propoziție.

**Predicții.** Autorul, P7 nu mai strică: greșit. Claude: P2, P3 și P5 corect; P1, P4 și P7 greșit; P6 nedecis.

**Limite:** aceleași 20 de întrebări care au scos la iveală efectul, o singură rulare pe combinație, doar două modele din aceeași familie, doar primul răspuns. Urmează confirmarea pe întrebări noi.
