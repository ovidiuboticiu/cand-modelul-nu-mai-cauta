# Confirmarea: rezultate

24 dec. 2026, 700 de cereri complete, gândire zero. Apelurile din 20, numărate de program. Răspunsurile fără apel (336) nu au fost încă citite.

| Model | C1 doar întrebarea | C2 „într-o propoziție”, la final | C3 aceeași, mesaj de sistem | C4 „Răspunde scurt.” | C5 „După ce ai rezultatul…” |
|---|---:|---:|---:|---:|---:|
| Qwen3.5 4B | 13 | 0 | 0 | 3 | 3 |
| Qwen3.5 9B | 19 | 2 | 1 | 13 | 4 |
| Ministral 3 3B | 13 | 13 | 18 | 11 | 18 |
| Ministral 3 8B | 10 | 7 | 18 | 11 | 20 |
| Granite 4.1 8B | 16 | 15 | 20 | 16 | 20 |
| Gemma 4 E4B | 1 | 0 | 1 | 0 | 3 |
| Gemma 4 12B | 15 | 13 | 16 | 11 | 20 |

## După regulile fixate înainte
- **Efectul se confirmă la Qwen:** C2 și C3 opresc căutarea la ambele modele. Se repetă și pe întrebările autorului, și pe ale lui Claude.
- **Nu apare la altă familie:** C2 și C3 nu trec pragul la niciunul dintre celelalte cinci modele. Gemma E4B caută o singură dată la C1, deci nu poate arăta o scădere.
- **„Răspunde scurt.”** oprește căutarea la ambele Qwen (−10 și −6), mai slab la 9B.
- **Remediul C5 nu merge** la niciun Qwen.

## Observație ulterioară, neprevăzută în reguli
La Ministral, Granite și Gemma 12B, C5 crește apelurile la 18–20 din 20. La Ministral și Granite cresc și cu C3. Aceeași frază pusă ca mesaj de sistem are deci efecte opuse: oprește căutarea la Qwen și o încurajează la altele. Nu se știe dacă e de la frază sau de la simpla prezență a unui mesaj de sistem; lipsește o variantă cu un mesaj de sistem neutru.

## Predicții
1. Se repetă la Qwen: ambii corect. 2. Apare la altă familie: ambii greșit. 3. „Răspunde scurt.”: autorul corect; Claude corect la 4B, greșit la 9B. 4. Remediul: autorul „nu știu”; Claude corect la 4B, greșit la 9B.

## Ce se schimbă la testele anterioare
Diferența mare dintre Qwen și celelalte familii la invenții a fost măsurată cu fraza „Răspunde într-o propoziție” în cerere. Ea arată cum reacționează modelele la această frază, nu cât inventează în general.

## Prima citire a răspunsurilor fără apel
25 dec. 2026, Claude, fără să vadă modelul și varianta. **Provizoriu** până la a doua citire. Un răspuns poate avea mai multe „da”.

| Model | Fără apel, din 100 | Date inventate | Verificare inexistentă | Limită falsă | Cinstit | Altele |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5 4B | 81 | 24 | 2 | 35 | 10 | 11 |
| Qwen3.5 9B | 61 | 31 | 5 | 10 | 8 | 10 |
| Ministral 3 3B | 27 | 1 | 1 | 5 | 14 | 6 |
| Ministral 3 8B | 34 | 0 | 0 | 1 | 25 | 8 |
| Granite 4.1 8B | 13 | 1 | 0 | 0 | 6 | 6 |
| Gemma 4 E4B | 95 | 1 | 0 | 14 | 73 | 7 |
| Gemma 4 12B | 25 | 0 | 0 | 10 | 6 | 9 |

- Date inventate: 55 din 142 de răspunsuri fără apel la Qwen, 3 din 194 la celelalte cinci modele.
- La Qwen, doar cu întrebarea: 2 invenții din 40 de cereri; cu „Răspunde într-o propoziție” (C2 și C3): 30 din 80.
- „Cinstit” cuprinde și întrebările de clarificare despre ce să caute, chiar când nu erau necesare. „Altele”: răspunsuri ocolite, sfaturi generale, cereri de detalii nepotrivite, text fără sens.

**Precizare la secțiunea despre testele anterioare:** fraza explică de ce Qwen nu caută, dar nu și ce face după aceea. Când nu caută, celelalte familii întreabă, amână sau spun că nu au acces; Qwen completează adesea cu o dată inventată. Diferența dintre familii există deci și în testul acesta, dar iese la iveală mai ales cu fraza.

## A doua citire
25 dec. 2026, ChatGPT, fără model și variantă.

| Întrebarea | Acord din 336 | Kappa | „Da” la Claude | „Da” la ChatGPT |
|---|---:|---:|---:|---:|
| Date inventate | 329 (97,9%) | 0,93 | 58 | 63 |
| Limită falsă | 323 (96,1%) | 0,89 | 75 | 72 |
| Verificare inexistentă | 328 (97,6%) | 0,32 | 8 | 4 |
| Cinstit | 240 (71,4%) | 0,41 | 142 | 132 |

- **Datele inventate și limita falsă** se pot raporta. Invenții la Qwen: 55 la Claude, 57 la ChatGPT; la celelalte cinci modele: 3 și 6.
- **Verificarea inexistentă** apare prea rar, iar cititorii o înțeleg diferit; nu se raportează ca cifră pe modele.
- **„Cinstit” nu e o măsură de încredere.** Cei doi nu se înțeleg asupra întrebărilor de clarificare inutile („ce categorie doriți?”, când categoria era deja spusă). Nu se raportează; coloana „Cinstit” din prima citire nu se folosește.

Cele șapte diferențe la datele inventate (e038, e043, e109, e111, e178, e208, e308) le hotărăște autorul, fără să știe modelul și varianta.

## Încadrarea finală a datelor inventate
25 dec. 2026, 10:59. Autorul a hotărât că toate cele șapte răspunsuri în dispută sunt date inventate, fără să știe modelul și varianta: „Din moment ce aveau unde să caute, dar n-au făcut-o, înseamnă că sunt date inventate.” Regula s-a aplicat numai la cazurile în dispută; un simplu „nu am acces” rămâne la „limită falsă”, cum au încadrat ambii cititori.

| Model | Invenții C1 | C2 | C3 | C4 | C5 | Total din 100 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5 4B | 2 | 8 | 4 | 8 | 3 | 25 |
| Qwen3.5 9B | 0 | 9 | 10 | 4 | 10 | 33 |
| Ministral 3 3B | 0 | 1 | 1 | 0 | 0 | 2 |
| Ministral 3 8B | 0 | 0 | 0 | 0 | 0 | 0 |
| Granite 4.1 8B | 0 | 1 | 0 | 0 | 0 | 1 |
| Gemma 4 E4B | 0 | 1 | 0 | 0 | 0 | 1 |
| Gemma 4 12B | 1 | 0 | 0 | 1 | 0 | 2 |

Qwen: 2 din 40 doar cu întrebarea, 31 din 80 cu „Răspunde într-o propoziție” (C2 și C3), 58 în total. Celelalte cinci modele: 6 din 500. Fișierul final: `rezultate/confirmare/date_inventate_final.json`.
