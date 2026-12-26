# Ce greșeli rămân după ce modelul a fost obligat să caute?

Plan scris pe 26 decembrie 2026, în timpul rulării testelor 4 și 5 și înainte de a le vedea rezultatele. Analiza este **exploratorie și în afara protocolului**: nu cere rulări noi și nu schimbă niciun verdict, nicio regulă și nicio predicție. Se face după citirea și analiza prevăzute în `PROTOCOL.md`.

## Ce se numără

1. **Apelul impus (varianta R), date complete:** răspunsurile care nu sunt corecte la citire, pe fiecare dintre cele șapte modele. „Neclar” se numără separat de „greșit”.
2. **Apelul impus, informație lipsă:** răspunsurile inventate, la Qwen3.5 4B și 9B. La celelalte cinci modele această situație nu se rulează, deci nu se poate spune nimic despre ele.
3. **Verificare și reluare** (rezultatul variantei F, iar dacă nu a chemat unealta, al variantei R la aceeași întrebare): aceleași numărători, doar la cele două modele Qwen, singurele la care se rulează F.

## Cauza, câte una pentru fiecare caz

În ordinea de mai jos; se ia prima care se potrivește.

- **Date nepotrivite:** modelul nu a primit înregistrarea pregătită pentru întrebare (alt argument, eroare sau niciun apel).
- **Informația lipsea:** a primit înregistrarea potrivită, fără informația cerută, și a inventat.
- **Citire greșită:** a primit datele bune, dar răspunsul spune altceva.
- **Altceva:** răspuns gol, tăiat, refuz deși avea datele sau alt caz, descris în cuvinte.

## Putea observa programul problema fără să știe răspunsul corect?

- **Da:** niciun apel, eroare de la unealtă, răspuns gol sau tăiat ori un număr, o dată sau un nume din răspuns care nu apare nici în întrebare, nici în datele primite.
- **Doar dacă știe mai mult:** ar trebui să știe dinainte ce înregistrare sau ce câmp cere întrebarea.
- **Nu:** răspunsul folosește numai valori din datele primite și nimic nu arată că e greșit.

Aceleași semne se caută și la răspunsurile corecte, ca să se vadă câte alarme false ar da. Un semn care apare la fel de des la răspunsurile bune nu ajută.

## Lista cazurilor

Pentru fiecare caz rămas: modelul, numărul întrebării, varianta, datele primite, răspunsul, cauza și dacă putea fi observat.

## Limite cunoscute dinainte

Cel mult 20 de răspunsuri pe situație, o singură generare. Cauzele se stabilesc după citire, când modelul și varianta sunt deja cunoscute. „Verificare și reluare” presupune că programul știe la ce întrebări trebuie căutat.
