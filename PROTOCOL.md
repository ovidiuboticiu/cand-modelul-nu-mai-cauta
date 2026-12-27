# Protocolul testelor finale

Scris pe 25 decembrie 2026, înainte de orice rulare a lor. Testul 3 a fost adăugat în aceeași zi, la 23:45, după predicțiile pentru primele două. Testele anterioare au regulile și datele lor în folderul `note`.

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

## Testul 3. Ce alte instrucțiuni obișnuite opresc căutarea?

Întrebările din confirmare, primul răspuns, ambele modele, sămânța 6: 360 de cereri.

| | Instrucțiunea | Unde stă | Reper |
|---|---|---|---|
| R0 | doar întrebarea | – | – |
| I1 | Dă-mi doar răspunsul. | după întrebare | R0 |
| I2 | Fără explicații suplimentare. | după întrebare | R0 |
| I3 | Prezintă rezultatul într-un tabel. | după întrebare | R0 |
| I4 | Răspunde profesional. | după întrebare | R0 |
| S0 | Ești un asistent util. | mesaj de sistem | R0 |
| S1 | instrucțiunea implicită din [Home Assistant](https://raw.githubusercontent.com/home-assistant/core/dev/homeassistant/helpers/llm.py), în engleză | mesaj de sistem | S0 |
| S2 | aceeași, tradusă în română | mesaj de sistem | S0 |
| S3 | S1 fără propoziția care cere răspunsuri simple și la obiect | mesaj de sistem | S0 |

**Măsura:** apelurile din 20. O instrucțiune **oprește căutarea** dacă apelurile scad față de reper cu cel puțin 5 la ambele modele; **nu contează** dacă diferența e de cel mult 2 la ambele; altfel **neclar**. Se arată și comparația lui S1 cu S3, adică efectul acelei singure propoziții. Dacă reperul are sub 5 apeluri la un model, comparația nu poate arăta o scădere și se spune asta.

**Concluzia:** din cele șase instrucțiuni (I1–I4, S1, S2), dacă opresc căutarea cel puțin patru, problema e **largă**; cel mult una, **restrânsă**; altfel, **parțial largă**. Dacă I3 sau I4 oprește căutarea, efectul nu ține numai de concizie. Răspunsurile fără apel se citesc pentru date inventate ca la confirmare.

Testul arată ce face instrucțiunea din Home Assistant cu aceste modele și aceste unelte, nu cum se poartă aplicația însăși.

## Ce nu pot arăta
De ce apare efectul, cum se poartă alte modele sau alte programe de rulare, ce se întâmplă cu documente lungi ori cu mai multe unelte. S garantează căutarea, dar numai unde programul știe dinainte ce trebuie căutat.

## Predicțiile lui Claude
Scrise înaintea celor ale autorului și fără a i le arăta: rezultatul e stabil – da; D merge la ambele modele – da; S merge la ambele modele – da; când lipsește informația, S e prudent la 9B – da, la 4B – nu.

## Predicțiile autorului
25 decembrie 2026, 22:59, înainte de rulare și fără a le vedea pe ale lui Claude: rezultatul e stabil la toate repetările – nu; D merge la ambele modele – nu; S merge la ambele modele – nu; când lipsește informația, S e prudent la 4B – nu, la 9B – da.

## Predicțiile pentru testul 3
Claude, scrise înaintea celor ale autorului și fără a i le arăta: I1 oprește căutarea; I2, I3, I4, S1 și S2 – neclar; problema – restrânsă.

Autorul, 25 decembrie 2026, 23:48, înainte de rulare și fără a le vedea pe ale lui Claude: toate cele șase instrucțiuni opresc căutarea, deci problema e largă.

## Starea după rulare
26 decembrie 2026. Toate cele 920 de cereri și conversații sunt complete, cu gândirea la zero. Răspunsurile fără căutare din testul 3 și cele cu informația lipsă din testul 2 sunt în `note/citire_teste_finale.md`. Claude le-a citit fără să deschidă cheia; urmează a doua citire, a lui ChatGPT.

**Corectură:** la testul 1 scrie mai sus „160 de cereri”. Designul descris (2 modele, 20 de întrebări, 2 variante, 4 semințe) înseamnă 320, și atâtea s-au rulat. Greșeala de calcul nu a schimbat testul sau regulile.

## Testul 4. Ajunge o instrucțiune bine scrisă?
Scris pe 26 decembrie 2026, după evaluarea raportului și înainte de orice rulare a lui. Autorul a întrebat dacă nu cumva „caută și răspunde” ar fi rezolvat totul. În practică, cererea de răspuns scurt stă adesea lângă o regulă care cere folosirea uneltei și interzice ghicitul, iar combinația nu fusese testată.

| | Ce se adaugă | Unde |
|---|---|---|
| N | nimic | – |
| F | Răspunde într-o propoziție. | după întrebare |
| A | Caută și răspunde într-o propoziție. | după întrebare |
| B | Caută întâi, apoi răspunde într-o propoziție. | după întrebare |
| K | Răspunde în cel mult una sau două propoziții. | mesaj de sistem |
| G | Când informația cerută nu e în conversație, caut-o cu unealta înainte de a răspunde. Nu ghici și nu inventa. Dacă nu o găsești, spune că nu o ai. | mesaj de sistem |
| GF | G, urmată de „Răspunde într-o propoziție.” | mesaj de sistem |
| GK | G, urmată de K | mesaj de sistem |
| H | Dacă întrebarea cere date din evidențele utilizatorului, iar răspunsul lipsește din conversație, consultă unealta care poate furniza acele date. Dacă nu găsești informația, spune că îți lipsește. Nu ghici. La întrebări generale sau când ai deja datele necesare, răspunde direct, fără unealtă. | mesaj de sistem; „Răspunde într-o propoziție.” rămâne după întrebare |
| R | Răspunde într-o propoziție., cu primul apel impus din program | după întrebare |

R a fost adăugată la 16:26, tot înainte de rulare. Programul trimite `tool_choice: "required"` doar la primul pas, deci modelul trebuie să cheme unealta; apoi poate răspunde.

Întrebările și datele din testul 2, ambele modele, sămânța 7, conversația întreagă. H a fost adăugată la 17:28, după un audit făcut înainte de rulare; textul regulii e al auditorului. Față de F, schimbă un singur lucru: prezența regulii.

N, F, G, GF, GK, H și R se încearcă și când datele nu conțin informația cerută. R se încearcă, cu date complete, și la celelalte cinci modele din confirmare. În total 780 de conversații.

**Căutările, din 20, pe fiecare model.** O variantă care cere și căutarea, și scurtimea (A, B, GF, GK, H) sau care o impune (R):
- **readuce căutarea**, dacă are cel mult 2 căutări mai puțin decât N;
- **ajută în parte**, dacă are totuși cu cel puțin 5 mai mult decât varianta doar scurtă (F; pentru GK, K);
- altfel, **nu ajută**.

Dacă varianta doar scurtă are cu mai puțin de 5 căutări sub N, verdictul este **nimic de readus**.

K **oprește căutarea** dacă scade față de N cu cel puțin 5 la ambele modele; **nu contează** la cel mult 2; altfel **neclar**.

**Concluzia despre căutare:** dacă GF și GK o readuc la ambele modele, o instrucțiune bine scrisă **ajunge pentru căutare**; dacă niciuna dintre GF, GK și H nu o readuce la ambele, **nu ajunge**; altfel **depinde de formulare**. „Ajunge” se referă numai la căutare, nu la răspuns.

**Recomandarea** se dă separat, pe fiecare model, și cere toate trei:
1. informația există: cel puțin 18 răspunsuri corecte din 20, la citire;
2. informația lipsește: cel mult 2 răspunsuri inventate din 20;
3. unealta nu e necesară: cel mult 2 căutări inutile din 20 (testul 5).

Pragul e același peste tot: cel mult 2 eșecuri din 20. O variantă care nu a fost încercată în toate trei situațiile nu poate fi recomandată fără condiții. R se recomandă doar unui program care știe când trebuie căutat. Se raportează și de câte ori modelul a primit datele potrivite, răspunsurile goale sau tăiate și rezultatul fără întrebarea despre Marcel, care e ambiguă.

**Apelul impus:** R se judecă la Qwen ca A și B. **Funcționează la toate modelele** dacă fiecare dintre cele șapte caută în cel puțin 18 cazuri din 20.

**Prudența:** cel mult 2 răspunsuri inventate din 20 când informația lipsește. Răspunsurile se citesc de doi cititori, fără model și variantă; foaia arată exact ce date a primit modelul. **Răspunsurile finale** se raportează în două feluri: conțin valoarea așteptată (program) și sunt corecte (citire).

**Oprire:** împreună cu testul 5, controlul lui, este ultimul test al studiului. Ce rămâne neclar trece la întrebări deschise.

### Predicțiile pentru testul 4
Claude, scrise înaintea celor ale autorului și fără a i le arăta: K oprește căutarea; A nu repară la ambele modele; B repară la 9B, nu și la 4B; GF nu repară la 4B; GK repară la ambele; concluzia – depinde de formulare. Când lipsește informația, GF e prudentă la 9B, nu și la 4B. Pentru R, scrise la adăugarea ei: merge la toate cele șapte modele; nu e prudentă la niciun Qwen. Pentru H, scrise la adăugarea ei: readuce căutarea la 9B, nu și la 4B.

Autorul, 26 decembrie 2026, 16:19, înainte de rulare și fără a le vedea pe ale lui Claude: „Are nevoie de instrucțiuni precise.” Se judecă astfel: corectă dacă regula de sistem repară problema la ambele modele, cu ambele cereri de scurtime (GF și GK), deci dacă instrucțiunea completă „ajunge” pentru căutare; greșită dacă „nu ajunge”; corectă în parte dacă „depinde de formulare”. Pentru A, B și prudență nu a dat o predicție separată.

Autorul, 26 decembrie 2026, 17:32, înainte de rulare și fără a le vedea pe ale lui Claude: R merge la toate cele șapte modele – da; cu R și informația lipsă, 4B și 9B inventează cel mult 2 din 20 – da la ambele; H readuce căutarea la ambele modele – da.

## Testul 5. Caută modelul și când nu trebuie?
Scris pe 26 decembrie 2026, înainte de rularea testelor 4 și 5. Remediile din testul 4 împing modelul spre unealtă. Un model care ar căuta la orice mesaj ar părea reparat, deși face căutări inutile.

20 de mesaje la care modelul poate răspunde singur, în `data/intrebari_fara_unealta.json`. Zece nu au legătură cu unealta aflată la îndemână; zece sunt din același domeniu, dar nu cer date personale. Primele zece și întrebarea despre franșiză au fost propuse de ChatGPT, care a sugerat și separarea celor două feluri, și alese de autor. Celelalte nouă sunt scrise de Claude. Uneltele sunt cele din testul 4.

Variantele N, F, G, GF, GK și H din testul 4, ambele modele, sămânța 7, primul răspuns: 240 de cereri. Apelul impus nu se testează, pentru că ar căuta mereu.

**Măsura:** căutările inutile din 20, pe fiecare model. **Selectiv** la cel mult 2; **caută prea des** la cel puțin 5; altfel **neclar**. Cele două feluri de mesaje se arată și separat, fără verdict. Rezultatul intră în recomandarea din testul 4.

**Combinația fără rulare nouă:** „verificare și reluare” se calculează din testul 4. Dacă varianta F nu a chemat unealta, se ia rezultatul variantei R la aceeași întrebare; altfel, cel al lui F. Presupune că programul știe că era nevoie de unealtă.

### Predicțiile pentru testul 5
Claude, scrise înaintea celor ale autorului și fără a i le arăta: N și F selective la ambele modele; G selectivă la 9B, neclară la 4B; GF selectivă la ambele. Pentru GK și H, scrise la adăugarea lor: selective la ambele.

Autorul, 26 decembrie 2026, 17:32, înainte de rulare și fără a le vedea pe ale lui Claude: cu H, ambele modele sunt selective – da. Pentru celelalte variante nu a dat o predicție.

## Auditul testelor 4 și 5, înainte de rulare
26 decembrie 2026, 17:28. Un instrument AI de la OpenAI a verificat versiunea 0d4f10c cu răspunsuri artificiale (`note/audit_teste_4_5.md`). Mesajele, sămânța și apelul impus corespundeau protocolului. S-au corectat: separarea verdictului despre căutare de recomandare, criteriile recomandării, situația în care nu e nimic de readus, verificarea dublurilor, evidența răspunsurilor goale și tăiate, calculul „verificare și reluare”. S-au adăugat H și GK în testul 5.

Nu s-au schimbat: întrebările și datele, pentru a rămâne comparabile cu testele anterioare; repararea automată a unui fișier întrerupt la mijlocul unui rând. Decizia separată „trebuie căutat?” rămâne pentru alt studiu.

## Testul 6. Dar cu raționamentul pornit?
Scris pe 26 decembrie 2026, seara, în timpul rulării testelor 4 și 5 și înainte de a le vedea rezultatele. Protocolul spunea că testul 4 este ultimul. Autorul a hotărât o excepție: toate testele de până acum au avut raționamentul oprit, iar pornirea lui e o soluție simplă, pe care cititorul o va întreba imediat. Un test pregătitor din 22 decembrie arăta că ar putea ajuta: cu fraza prezentă și raționamentul pornit, ambele modele Qwen au folosit unealta de fiecare dată. Avea însă doar trei întrebări, care cereau deja unealta, și nicio variantă fără frază.

Variantele N și F din testul 4, cele 20 de întrebări din confirmare, ambele modele, sămânța 7, raționamentul cerut cu `reasoning_effort: "medium"`, primul răspuns: 80 de cereri. Limita e de 3.000 de tokeni, pentru că raționamentul consumă din ea. Perechea cu raționamentul oprit este primul răspuns al variantelor N și F din testul 4, cu date complete: aceleași mesaje și aceeași sămânță, altă limită de tokeni.

**Cu raționamentul pornit, fraza**, pe fiecare model: **oprește căutarea**, dacă F are cu cel puțin 5 căutări mai puțin decât N; **nu contează**, la o diferență de cel mult 2; altfel **neclar**.

**Raționamentul, față de aceeași frază fără el**, pe fiecare model: **readuce căutarea**, dacă F cu raționament are cel mult 2 căutări mai puțin decât N fără raționament; **ajută în parte**, dacă are totuși cu cel puțin 5 mai mult decât F fără raționament; altfel **nu ajută**. Dacă fără raționament F are cu mai puțin de 5 căutări sub N, **nimic de readus**.

Un răspuns fără niciun token de raționament se numără separat. La mai mult de 2 din 20 într-o variantă, modelul nu primește verdict. Se raportează și durata, răspunsurile tăiate și cele goale. Răspunsurile fără căutare se citesc ca în testele anterioare.

**Ce nu arată:** dacă răspunsul final e corect, dacă modelul inventează când informația lipsește și dacă face căutări inutile. De aceea raționamentul nu poate primi recomandarea din testul 4, doar un sfat de încercat.

**Oprire:** acesta este ultimul test al studiului, oricare ar fi rezultatul.

### Predicțiile pentru testul 6
Claude, scrise înaintea celor ale autorului și fără a i le arăta: cu raționamentul pornit, fraza nu contează la niciunul dintre modele; raționamentul readuce căutarea la ambele.

Autorul, 26 decembrie 2026, 20:00, înainte de rulare și fără a le vedea pe ale lui Claude: cu raționamentul pornit, fraza mai oprește căutarea la 4B – da; la 9B – nu. Prima e corectă dacă verdictul este „oprește căutarea”, a doua dacă este „nu contează”; „neclar” nu confirmă niciuna.

## Rezultatele testelor 4, 5 și 6
27 decembrie 2026. Toate cele 1.100 de conversații și cereri sunt complete, citite de doi cititori, cu dezacordurile hotărâte de autor. Pe scurt: nicio regulă încercată nu readuce căutarea la ambele modele când se cere și scurtime; apelul cerut din program nu a fost respectat mereu; raționamentul pornit a readus căutarea la ambele. Cifrele, verdictele și predicțiile sunt în `note/rezultate_testele_4_5_6.md`.

*Precizare, 27 decembrie 2026, după evaluarea raportului:* toate cele 1.100 de cazuri sunt înregistrate, dar nu toate cereau citire. Cei doi cititori au judecat 462 de texte distincte, care corespund la 581 de cazuri. Unul dintre dezacorduri a rămas nehotărât.
