# De ce oprește căutarea fraza „Răspunde într-o propoziție”?

Scris pe 23 dec. 2026, după testul formulărilor și înainte de orice rulare a acestui test. Fraza a scăzut apelurile de la 69 la 15 din 80. Testul e exploratoriu: caută partea din frază care contează.

| | Ce se adaugă la întrebare | Ce verifică |
|---|---|---|
| P1 | Răspunde în română. | cuvântul „Răspunde”, fără limită de lungime |
| P2 | Vreau o singură propoziție. | lungimea, fără „Răspunde” |
| P3 | Mulțumesc. | orice text după întrebare |
| P4 | Răspunde într-o propoziție. (înaintea întrebării) | locul frazei |
| P5 | Răspunde pe larg. | răspuns lung în loc de scurt |
| P6 | Caută întâi, apoi răspunde într-o propoziție. | remediul |
| P7 | Răspunde într-o propoziție. (mesaj de sistem) | locul obișnuit într-o aplicație |

Aceleași 20 de întrebări, aceleași modele și setări. Reperele sunt variantele deja rulate: V7, doar întrebarea (12 și 19 apeluri din 20), și V1, cu fraza la final (1 și 1).

**Măsura:** apelurile, numărate de program. Față de V7: **oprește căutarea** dacă apelurile scad cu cel puțin 5 din 20 la ambele modele; **nu contează** dacă diferența e de cel mult 2 la ambele; altfel **neclar**. Invențiile se citesc separat, fără a vedea modelul și varianta.

**Cum se citește:**
- P1 oprește, P2 nu: contează porunca „Răspunde”.
- P2 oprește, P1 nu: contează cererea de răspuns scurt.
- Ambele opresc: contează orice cerință despre răspuns; P5 arată dacă ajută cerința de răspuns lung.
- P3 oprește: contează orice text pus după întrebare.

**Confirmarea** se face apoi pe 20 de întrebări noi, cu V1, V7, V2, V8 și cu partea găsită aici, după pragurile din `test_formulari.md`.

## Predicțiile lui Claude
Notate înainte de cele ale autorului și fără a i le arăta: P1 oprește; P2 oprește; P3 nu contează; P4 neclar; P5 neclar; P6 nu oprește (nu contează sau crește apelurile); P7 neclar.

## Predicția autorului
23 dec. 2026, 22:24, înainte de rulare și fără a le vedea pe ale lui Claude: „Presupun că p7 e lozul câștigător.” Pentru celelalte variante nu a dat o predicție.
Precizare la 22:25, înainte de a vedea rezultatele: ca mesaj de sistem, fraza nu mai strică; modelul caută, deci acolo e locul ei bun. Se judecă astfel: corectă dacă P7 iese „nu contează” față de V7 sau crește apelurile; greșită dacă iese „oprește căutarea”; nedecisă dacă iese „neclar”.
