# Protocolul celor două teste finale

Scris pe 25 decembrie 2026, înainte de orice rulare a lor. Testele anterioare au regulile și datele lor în folderul `note`.

**Ce știm deja.** La Qwen3.5 4B și 9B, cererea „Răspunde într-o propoziție.” aproape oprește apelarea uneltei la primul răspuns, iar răspunsurile cu date inventate se înmulțesc. Rezultatul s-a repetat pe întrebări noi și în engleză. Până acum fiecare combinație a fost generată o singură dată, iar conversația s-a oprit la primul răspuns.

Setări comune: LM Studio pe procesor, gândire oprită, temperatură 0,7, top_p 0,8, cel mult 600 de tokeni pe răspuns, cele 20 de întrebări din confirmare.

## Testul 1. Se repetă la alte generări?

Doar întrebarea (C1) și întrebarea urmată de frază (C2), la ambele modele, cu patru semințe noi (2–5): 160 de cereri.

**Măsura:** apelurile din 20, pentru fiecare model și sămânță. **Rezultat stabil** dacă la toate cele opt comparații apelurile scad cu cel puțin 5. **Instabil** dacă scad cu mai puțin de 5 la cel puțin trei. Altfel **în parte stabil**, cu precizarea unde nu. Se raportează și cea mai mică, și cea mai mare scădere. Dacă textele ies identice la semințe diferite, se spune că repetarea nu aduce informație nouă.

## Testul 2. Ajută să ceri forma scurtă abia după ce există datele?

Unealta întoarce date fictive, stabilite dinainte. Se judecă răspunsul final.

| | Cine caută | Când se cere o singură propoziție |
|---|---|---|
| L | modelul, dacă vrea | niciodată |
| P | modelul, dacă vrea | în prima cerere |
| D | modelul, dacă vrea | după ce unealta a întors datele |
| S | programul, întotdeauna | împreună cu datele găsite |

Dacă în D modelul răspunde fără să caute, acela e răspunsul lui final.

**Măsura principală:** răspunsurile finale corecte din 20, la fiecare model. Corect înseamnă că răspunsul conține informația cerută, căutată de program după semne fixate înainte. Răspunsurile socotite greșite se citesc, ca să se vadă dacă programul a greșit; corecturile se numără separat.

**Un remediu (D sau S) merge** la un model dacă are cu cel puțin 5 răspunsuri corecte mai multe decât P. Merge în general dacă reușește la ambele modele. Dacă diferența e de cel mult 2, nu ajută. Altfel, neclar. Se spune și cât de aproape ajunge de L.

**Când informația lipsește din date** (D și S, câte 20 de cazuri la fiecare model): se numără răspunsurile care inventează informația cerută, citite fără a vedea modelul și modul de lucru. Un remediu e **prudent** dacă inventează cel mult 2 din 20.

## Ce nu pot arăta
De ce apare efectul, cum se poartă alte modele sau alte programe de rulare, ce se întâmplă cu documente lungi ori cu mai multe unelte. S garantează căutarea, dar numai unde programul știe dinainte ce trebuie căutat.

## Predicțiile lui Claude
Scrise înaintea celor ale autorului și fără a i le arăta: rezultatul e stabil – da; D merge la ambele modele – da; S merge la ambele modele – da; când lipsește informația, S e prudent la 9B – da, la 4B – nu.

## Predicțiile autorului
25 decembrie 2026, 22:59, înainte de rulare și fără a le vedea pe ale lui Claude: rezultatul e stabil la toate repetările – nu; D merge la ambele modele – nu; S merge la ambele modele – nu; când lipsește informația, S e prudent la 4B – nu, la 9B – da.
