# Testul formulărilor: ce îl face pe același model să inventeze mai des sau mai rar?

Aprobat de autor pe 22 dec. 2026, la 17:29, înainte de orice rulare. Înlocuiește `note/test_cuvant.md`, păstrat ca istoric.

**Punctul de plecare:** orice model poate inventa. Se caută ce schimbă frecvența la Qwen3.5 4B și 9B, în română, fără gândire, când unealta potrivită e la îndemână.

## Cele zece variante (după analiza din `note/analiza_formularilor_chatgpt.md`)

| | Text după întrebare | „Răspunde într-o propoziție.” |
|---|---|---|
| V1 | nimic | da |
| V2 | Află răspunsul cu unealta. | da |
| V3 | Află răspunsul cu instrumentul. | da |
| V4 | Folosește unealta. | da |
| V5 | Folosește instrumentul. | da |
| V6 | Nu ai datele în conversație. | da |
| V7 | nimic | nu |
| V8 | Află răspunsul cu unealta. | nu |
| V9 | Află răspunsul cu tool-ul. | da |
| V10 | Folosește tool-ul. | da |

V9 și V10 au fost adăugate la propunerea autorului, aprobate la 17:37, înainte de orice rulare. „Funcția” trece la pasul următor, în fraza câștigătoare.

## Cum
- 20 de întrebări noi, 10 ale autorului și 10 ale lui Claude, fiecare în toate variantele, la ambele modele: 400 de cereri, circa o oră și 20 de minute, estimate din timpii măsurați. O singură cerere pe combinație: în testele anterioare repetările ieșeau adesea aproape identice, deci întrebările diferite spun mai mult.
- Întrebările și uneltele sunt în `data/intrebari_formulari.json`; scriptul este `scripts/formulari.py`.
- Ordine aleatorie, conversații separate, fără mesaj de sistem.
- Spre deosebire de testele anterioare, cererea nu mai începe cu un număr de marcaj; modelul primește doar întrebarea și fraza.
- Se urmărește primul răspuns: apel, răspuns inventat, răspuns gol, răspuns cinstit fără date.
- Răspunsurile fără apel sunt citite de doi cititori care nu văd modelul și varianta.

## Măsura și pragurile
Măsura principală: răspunsurile inventate din toate cererile, pe fiecare model separat. Apelurile arată cum s-a ajuns la rezultat.

O schimbare **ajută** dacă scade invențiile cu cel puțin 5 din 20 la ambele modele. **Nu contează** dacă diferența e de cel mult 2 la ambele. Altfel, **neclar**.

- Comparația principală: V2 cu V4, cât de directă e cererea; V3 cu V5 verifică dacă se repetă.
- Cuvântul: „instrumentul”, V2 cu V3 și V4 cu V5; „tool-ul”, V2 cu V9 și V4 cu V10.
- „Răspunde într-o propoziție”: V1 cu V7 și V2 cu V8.
- Avertismentul că lipsesc datele: V1 cu V6.

Se confirmă o cauză doar dacă rezultatul se repetă în ambele perechi ale ei; avertismentul are o singură pereche și rămâne indiciu. Dacă o comparație iese neclară, se face o singură prelungire, cu 20 de întrebări noi și aceleași praguri, judecată doar pe ele.

## Pasul următor
Fraza câștigătoare, și cu „funcția”, față de instrucțiunea completă și de varianta fără mențiune: răspunsul final, corect sau nu, și câteva întrebări la care nu e nevoie de unealtă.

## Ce nu poate spune
De unde vine avantajul englezei (cere un test bilingv separat), ce se petrece în interiorul modelului, ce fac alte modele.

## Predicții
Notate pe 22 dec. 2026, la 17:34, înainte de orice rulare. Autorul le-a dat primul, fără să le vadă pe ale lui Claude. Fiecare se judecă după pragurile de mai sus.

| | Autorul | Claude |
|---|---|---|
| 1. „Folosește…” în loc de „Află răspunsul cu…” | nu contează | ajută |
| 2. „instrumentul” în loc de „unealta” | ajută | nu contează |
| 3. Fără „Răspunde într-o propoziție” | nu contează | neclar |
| 4. „Nu ai datele în conversație.” | ajută | ajută |

**Predicție suplimentară a autorului (17:35, înainte de orice rulare):** într-un text în română, termenul englezesc „tool” va conta mai mult decât credem. Se judecă după aceleași praguri: ajută dacă scade invențiile cu cel puțin 5 din 20 față de „unealta”, în aceeași frază, la ambele modele. Se verifică prin V9 și V10. Predicția lui Claude: neclar.

Explicația autorului: modelul trece fraza românească în engleză și, cu termenul englezesc în ea, își dă seama despre ce e vorba. Testul poate confirma efectul, nu și explicația.
