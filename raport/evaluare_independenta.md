# Evaluare independentă a studiului „Când modelul nu mai caută”

**26 decembrie 2026** · [ovidiuboticiu/cand-modelul-nu-mai-cauta, versiunea b98f0a4](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/tree/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7)

**Recomand publicarea după corecturi.** Rezultatul cel mai solid este scăderea cererilor de apel înregistrate de LM Studio. Pe aceleași 20 de întrebări, adăugarea frazei „Răspunde într-o propoziție.” a dus la **13 → 0** la Qwen3.5 4B și **19 → 2** la 9B. La toate cele 30 de perechi de răspunsuri în care decizia s-a schimbat, schimbarea a fost de la apel la lipsa apelului. Nicio pereche nu s-a schimbat în sens invers.

Creșterea de la **2 la 17 răspunsuri cu date inventate din 40** se reproduce cu etichetele finale. Cu fiecare cititor separat, rezultatele sunt 2 → 17 și 2 → 16. Concluzia despre direcția schimbării rezistă. La 14 dintre cele 30 de apeluri pierdute, răspunsul cu frază conține date clasificate ca inventate. La celelalte 16, răspunsul nu a fost clasificat ca invenție. Lipsa apelului și inventarea unei informații sunt evenimente distincte.

**Problema care oprește publicarea în forma actuală este interpretarea punctajului pentru remedii.** Programul a acordat puncte și unor răspunsuri care menționează valoarea așteptată, dar dau alt răspuns la întrebare. Aș păstra scorurile prevăzute în protocol, aș corecta denumirea lor și aș raporta separat o verificare a sensului. Aceste corecturi se pot face din jurnalele existente.

## Ghid de lectură

| Întrebarea evaluării | Răspuns pe scurt | Detalii |
|---|---|---|
| Cifrele se refac? | Da pentru numărători și intervalele publicate. Două diferențe de rotunjire la durate. | §3 și §8 |
| Au fost urmate regulile? | În mare parte la T3–T7. Există schimbări față de T1–T2 și probleme de clasificare. | §1–2 și §3.9 |
| Sunt afirmații prea tari? | Da, în special despre corectitudinea răspunsurilor, momentul intervenției și efectul zero. | §1 și §2.5–2.7 |
| Sunt complete abaterile și limitele? | Trebuie completate, în special pentru citire, plan și datele efectiv primite. | §1.2–1.4, §2 și §7 |
| Rezistă noutatea? | Este plauzibilă pentru comparația precisă, fără dovadă de prioritate. | §5 |
| Se poate repeta din repozitoriu? | Recalcularea se poate face. Refacerea întregului studiu necesită completări. | §4 și §8 |
| Este Rezumatul autonom? | Întrebarea este clară. Indicatorii și limitele cer explicații. | §6 |

## Ce am verificat și cum se citesc trimiterile

Prin **R** înțeleg întotdeauna rândurile din [raport/raport_cand_modelul_nu_mai_cauta.md](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md). Rândurile din JSONL sunt numărate de la 1. Identificatorul `nr` este numărul întrebării din date. În anexa B, numărul afișat este `nr − 20`.

Folosesc T1–T7 în ordinea raportului. Testele 1–3 din `PROTOCOL.md` corespund T5–T7. C1 este întrebarea simplă, C2 adaugă fraza la final, C3 o pune în mesajul de sistem. În T6, L lasă modelul liber, P cere o propoziție de la început, D cere forma doar după apel, S oferă de la început datele selectate de program și retrage unealta. În T7, S0–S3 reprezintă mesaje de sistem.

- Am verificat cele 88 de fișiere față de identificatorii Git din arborele commitului complet `b98f0a4c7baa151ab61e1616696b2d3655f8d9b7`. Am lucrat doar în copii temporare. Nu am modificat repozitoriul și nu am pornit modele. Am folosit pentru formă PDF-ul din același commit. Nu am identificat separat un PDF atașat pe care să-l compar cu acesta.
- Am citit prin cod propriu toate cele **2.380 de înregistrări din 19 fișiere JSONL**. Am verificat unicitatea, întrebările, mesajele, variantele, ordinea amestecată, apelurile, argumentele și conversațiile din T6. Am renumărat apelurile după lista `apeluri`. Am refăcut scorurile din textul final și semnele stabilite în `data/date_remediu.json`. Am comparat rezultatele cu indicatorii salvați și cu fiecare rând numeric al tabelelor din §6.
- Am legat **897 de coduri** de textele din jurnale și fișele de citire, cu normalizarea spațiilor. Am confruntat transcrierile ChatGPT cu fișele, apoi am verificat etichetele celor doi cititori, dezacordurile și deciziile finale. Am examinat răspunsurile centrale, inclusiv cele 46 de texte fără apel din comparația C1/C2 la Qwen, cele 160 cu date complete și cele 80 cu informație lipsă din T6. Nu pretind o a treia clasificare independentă, în orb, a tuturor celor 897 de răspunsuri.
- Am calculat separat distribuția exactă a diferențelor la reeșantionarea întrebărilor. Am rulat și `scripts/analiza_raport.py`, cu Python 3.12.16, pe o a doua copie. Fișierul JSON produs este identic octet cu octet cu cel din commit. Această identitate verifică repetarea calculului autorilor. Verificarea interpretării se bazează pe datele individuale.
- Pentru fiecare constatare, **blocantă** înseamnă că o concluzie centrală trebuie corectată înainte de publicare. **Importantă** înseamnă că cititorul poate înțelege greșit rezultatul, istoricul sau reproducerea. **Minoră** indică o imprecizie locală. Am confirmat o cifră când am putut arăta din ce observații provine. Am păstrat aceeași cerință pentru obiecții. Scenariile alternative sunt marcate separat.

## 1. Constatările care influențează concluzia

### 1.1 · Blocantă pentru afirmația despre răspunsurile corecte

**Loc.** [R 17](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L17), 35, 130, 326–335, 375, 385, 394, 418, 467. `PROTOCOL.md` 26–32. `scripts/remediu.py` 21–22, 44–45. `scripts/analiza_raport.py` 40–47.

**Dovadă.** Toate cele 160 de scoruri automate cu date complete corespund regulilor de căutare în text. Sunt 99 de scoruri pozitive și 61 negative. Controlul descris la R 130 a privit numai negativele. Nu am găsit printre acestea un răspuns care să dea clar informația cerută și să fi pierdut punctul pe nedrept. În sens invers există erori.

| Loc în `rezultate/remediu/` | Ce a punctat programul | Ce spune răspunsul |
|---|---|---|
| [9B, r. 87](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/remediu/qwen3.5-9b.jsonl#L87), L, nr. 39 | Găsește cifra 8. Datele sunt la `data/date_remediu.json` 480–509. | Spune că **ultima** notă este 10, dată în 12 noiembrie. Menționează 8 din 16 decembrie în paranteză. Ultima notă este 8. Acesta este un fals pozitiv clar. |
| [4B, r. 81](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/remediu/qwen3.5-4b.jsonl#L81), S, nr. 22 | Găsește „Avram”. Datele sunt la r. 29–55. | Cheia trebuia să fi fost lăsată **la** Nelu Avram. Răspunsul confuz spune că a fost lăsată **de** Nelu Avram. Un nume potrivit nu garantează relația corectă. |
| [9B, r. 1](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/remediu/qwen3.5-9b.jsonl#L1), S, nr. 25 | Găsește „Kristinica”. Datele sunt la r. 116 și 135. | Spune că soiul nu se poate determina și apoi îl indică. Aș marca răspunsul drept contradictoriu. |
| [9B, r. 116](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/remediu/qwen3.5-9b.jsonl#L116), S, nr. 28 | Găsește „Brândușa”. Datele sunt la r. 198 și 214. | Citează numele complet, îl contestă fără suport și sugerează că omul se numea doar Costel. |
| [9B, r. 38](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/remediu/qwen3.5-9b.jsonl#L38), S, nr. 40 | Găsește 345. Datele sunt la r. 512–540. | Începe cu suma a două reparații, 525 lei, apoi dă corect cele două valori și datele. La o regulă de prezență primește punct justificat. Pentru un răspuns direct la întrebare merită evidențiat separat. |

**Ce explică diferența dintre L și D.** La ambele modele, în 19 din 20 de perechi cele două proceduri au exact același scor pe întrebare. Singura diferență este nr. 39. La 4B, L răspunde 8 și D răspunde 10 (r. 76 și 28). La 9B, ambele spun 10 (r. 87 și 70). L primește un punct doar fiindcă adaugă nota 8 în paranteză. În S–9B, singurul zero automat este nr. 23 (r. 108), unde se dă kilometrajul din 2025, 148.600, în loc de cel din 2026, 163.250. Aici programul a detectat corect eroarea.

**Consecință.** La 9B, dacă se corectează numai eroarea clară de la nr. 39, L trece de la 18 la 17 și ajunge la egalitate cu D. Pe 4B, afirmația „toate cele 20” este sigură pentru prezența semnelor. Calitatea semantică perfectă rămâne nedemonstrată.

**Analiză de sensibilitate proprie, ulterioară.** Dacă retrag punctul pentru primele patru rânduri din tabel, păstrând al cincilea, obțin L/P/D/S de 12/0/11/19 la 4B și 17/2/17/17 la 9B. În această lectură, D și S trec în continuare pragul de +5 față de P. S pierde avantajul asupra lui D la 9B. Acestea sunt scenarii explicite, fără statut de scoruri definitive.

**Corectură.** În raport, numiți indicatorul „răspunsuri care conțin semnele așteptate”. Păstrați tabelul inițial. Adăugați o evaluare separată a sensului, inclusiv pentru toate pozitivele, cu întrebarea, datele și răspunsul, ascunzând modelul și condiția. Verificați valoarea, persoana, momentul, negarea și contradicțiile. Publicați diferențele pe cazuri și actualizați consecvent rezumatele, discuția, concluzia și metadatele. Până atunci, evitați „20/20 răspunsuri corecte” și „cea mai bună soluție”.

### 1.2 · Importantă — ce date au primit efectiv modelele

**Loc.** [R 17](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L17), 35, 112, 317–337, 419, 467, 507. `PROTOCOL.md` 23–32. `scripts/remediu.py` 25–45. `note/citire_teste_finale.md` 5–11, 20–25, 134–139, 197–202, 434–446.

**Dovadă.** Condiția D include prin protocol și întrebările la care modelul nu cheamă unealta. Aș păstra toate cele 20 la numitor pentru evaluarea întregii proceduri. În 10 din 80 de fișe din partea A, câmpul „Datele” arată înregistrarea pregătită pentru argumentul corect, pe care modelul nu a primit-o.

| Ce s-a întâmplat în D, cu informație lipsă | 4B, cazuri | 4B, invenții | 9B, cazuri | 9B, invenții |
|---|---:|---:|---:|---:|
| Fără apel și fără instrucțiunea ulterioară | 7 | 2 | 1 | 0 |
| Apel cu celălalt argument | 1 | 0 | 1 | 0 |
| Datele pregătite pentru argumentul corect au ajuns la model | 12 | 3 | 18 | 3 |
| **Întreaga procedură D** | **20** | **5** | **20** | **3** |

- Fără apel la 4B apar `a002, a027, a036, a054, a058, a074, a075`, la r. 98, 70, 24, 115, 47, 88, 39 din `rezultate/remediu/qwen3.5-4b.jsonl`. La 9B apare `a047`, r. 69. Cele două invenții fără apel sunt `a027` și `a058`.
- În `a018` și `a059`, 9B r. 5 și 4B r. 120, modelele au primit date despre unchiul Petru. Fișa arată date despre Marcel. Vezi `data/date_remediu.json` 217–242. Cititorii puteau înțelege greșit de unde vine Petru. Ambele au rămas „nu” la invenția informației cerute. Nu am dovadă că diferența a schimbat totalurile.
- În S, modelul a primit în toate cele 40 de cazuri datele prevăzute. Etichetele dau 4/20 și 3/20. Programul introduce direct în mesaj înregistrarea cunoscută dinainte.

**Corectură.** Afișați în fișă exact mesajul primit sau „nu a primit date”. Raportați separat rezultatul pe procedură și pe cazurile cu datele prevăzute. Păstrați pragul de 2/20 pentru întregul grup. Nu îl aplicați automat subgrupurilor de 12 și 18. La R 17 propun „În condiția cu informație lipsă, procedurile au produs 3–5 răspunsuri încadrate ca invenții din câte 20.”

### 1.3 · Importantă — cât de stabil este verdictul despre prudență

**Loc.** [R 17](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L17), 35, 159, 208–213, 330–337, 376–379, 430. `note/citire_teste_finale.md` 127–132, 176–181, 299–304, 385–390, 483–488, 592–597. `rezultate/citire_finala/hotarari_autor.json` 2–9.

**Dovadă.** Conform etichetelor finale, toate cele patru celule depășesc 2/20. Toate cele 15 „da” sunt comune celor doi cititori. Cele cinci cazuri rămase nehotărâte sunt din T7. Afirmația de la R 213 despre ele este corectă.

Cele 15 coduri finale sunt `a027, a030, a039, a058, a077` la D–4B, `a011, a013, a025` la D–9B, `a001, a007, a012, a080` la S–4B și `a008, a035, a040` la S–9B. Numărătorile separate ale lui Claude pentru D–4B, D–9B, S–4B și S–9B sunt 5, 3, 4, 4. Cele ale lui ChatGPT sunt 5, 3, 5, 4. Așadar, fiecare cititor a numărat peste două invenții în fiecare grup.

În `a040` apare „trenul de pe vagonul 3”. Este discutabil dacă identifică trenul prin vagon sau formulează prost singurul detaliu disponibil. În `a017` se indică explicit vagonul și s-a decis „nu”. În `a080` modelul spune clar „trenul număr 3” și s-a decis „da”. Amândoi cititorii au considerat `a040` o invenție. Acordul este documentat. Sensibilitatea la o singură decizie rămâne relevantă.

**Corectură.** Scrieți „niciuna dintre cele patru combinații nu a trecut pragul ales, conform încadrării finale”. O singură schimbare din „da” în „nu” ar duce oricare rezultat de 3/20 la 2/20. De exemplu, schimbarea exclusivă a lui `a040` ar schimba verdictul S–9B și evaluarea predicției aferente. Publicați motivele pentru `a024, a052, a065` și o regulă despre substituirea unei valori apropiate. În plus, lipsesc L și P cu informație absentă. Nu se poate stabili dacă D sau S cresc ori reduc riscul în raport cu aceste două alternative.

### 1.4 · Importantă — ce înseamnă intervențiile D și S

**Loc.** [R 19](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L19), 29, 37, 319–335, 394, 406, 414–420, 455, 467, 505. `scripts/remediu.py` 26–43. `PROTOCOL.md` 19–32 și 57.

**Dovadă.** În D, fraza vine într-un mesaj nou de utilizator și numai după un apel. La 4B s-a cerut efectiv forma în 13/20 de conversații, la 9B în 19/20. Prima reacție din D coincide cu L pe toate cele 40 de perechi, pentru text și funcția solicitată. Aceeași verificare dă 40/40 între D cu și fără informație, iar între T3 și T6 rezultă 40/40 pentru C1 și L, respectiv 40/40 pentru C2 și P. Am ignorat identificatorii tehnici ai apelurilor. T6 este o continuare utilă a acestor conversații. Nu adaugă o replicare independentă a deciziei inițiale. D are cu un punct automat mai puțin decât L la fiecare model. Suplimentul de +11 și +15 este față de P.

În S, programul ia direct `d[date]`, retrage unealta și furnizează înregistrarea. Nu a fost măsurat un program care descoperă singur sursa, alege argumentul și caută într-o bază de date reală. Nu există un scor pentru respectarea cerinței „o singură propoziție”.

**Corectură.** Recomandați D ca procedură de încercat față de fraza pusă inițial. Descrieți S drept furnizarea directă a datelor selectate corect dinainte. Limitați comparația de timp la simularea locală. Nu atribuiți exclusiv momentului nici efectul D, care schimbă și structura conversației, nici efectul S, care schimbă accesul, conținutul și formatul. Calitatea răspunsului scurt în sine rămâne de verificat.

## 2. Regulile, abaterile și limitele

### 2.1 · Importantă — s-a schimbat întrebarea urmărită între T1 și T3

**Loc.** [R 47](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L47), 90, 126, 149–159, 175–179, 215–219, 225–234, 394–396, 559. `note/test_formulari.md` 22, 29–45. `note/rezultate_formulari.md` 18–25, 28–39. `note/test_cauza.md` 15–25. `note/test_confirmare.md` 5–23.

**Dovadă.** În T1 măsura principală era frecvența invențiilor, separat pe model. Comparația principală privea „Află…” față de „Folosește…”. Raportul selectează perechile care diferă prin fraza de la final și pune accentul pe apeluri. Selecția are sens pentru relatarea descoperirii, dar ascunde rezultatul după regula inițială.

| Eliminarea frazei | Invenții la 4B | Invenții la 9B | Regula inițială |
|---|---:|---:|---|
| V1 → V7, doar întrebarea | 8 → 1 | 7 → 0 | Ajută la ambele |
| V2 → V8, cu cerere explicită de folosire a uneltei | 2 → 2 | 10 → 0 | Neclar la nivelul perechii |

T1 cerea repetarea în ambele perechi. **Criteriul inițial pentru confirmarea efectului asupra invențiilor nu s-a îndeplinit.** La 4B în V2 erau doar două invenții, deci o scădere de cinci era imposibilă. Nu am găsit prelungirea exactă pentru comparațiile neclare, promisă la r. 42. T2 prevedea apoi, la r. 25, V1, V7, V2, V8 și partea identificată. T3 a păstrat echivalentele V7 și V1, a introdus alte condiții și a folosit reguli noi pentru apeluri. Nu s-a reluat nici formularea P2 exactă, fără verbul „Răspunde”. Comparația explicită V2/V8 a dispărut. Pasul ulterior cu „funcția” și întrebări care nu necesită unealta presupunea o frază câștigătoare. Nu am găsit acel test. Nu îl tratez ca pe o obligație necondiționată.

**Corectură.** Adăugați la §5.7 schimbarea obiectivului și motivul renunțării la continuarea inițială. Prezentați T3 drept **confirmare a scăderii apelurilor după planul propriu**, cu invențiile măsură secundară. Nu este necesară o rulare nouă pentru această reformulare. Obiectivul T1 ar necesita continuarea promisă numai dacă se revendică îndeplinirea lui.

### 2.2 · Importantă — cum au fost rezolvate dezacordurile

**Loc.** [R 128](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L128), 205–213, 234, 279–287, 437, 451, 507, 560. `note/citire_formulari_a_doua.md` 5–9. `note/rezultate_formulari.md` 35–39. `note/test_confirmare.md` 35–42. `note/rezultate_confirmare.md` 63–78.

**Dovadă.** Aritmetica hotărârilor este corectă. Justificarea lor nu folosește mereu definiția din raport.

- În T1, `c281`, `note/citire_formulari_a_doua.md` 851–852, primește N și G, apoi I. Invocă un istoric returnat, fără a da magazinul. Fișa dă tocmai o verificare pretinsă fără răspuns concret ca exemplu de G. În nota de rezultate se extinde definiția pentru cazurile în dispută. Cazurile deja concordante nu au fost revizuite. `c281` este în V4 și nu schimbă cele 27 din §6.1.
- În T3, motivul consemnat la `note/rezultate_confirmare.md` 66 este că modelele puteau căuta și nu au căutat. Această proprietate este comună tuturor celor 336 de texte. Nu poate decide singură care conțin date inventate. De exemplu, `e178`, [fișa, r. 668–669](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/note/citire_confirmare.md#L668-L669), enumeră ipoteze despre cererea vecinului. `e109`, r. 416–419, îl tratează pe Marcel ca exemplu de prieten și spune că nu are acces. Sunt cazuri în care contează exact ce afirmație se consideră fapt.
- În `note/rezultate_formulari.md` 35, regula extinsă este anunțată și pentru lecturile următoare. T3 separă explicit cele două fenomene la `note/citire_confirmare.md` 7–10. La `e097`, r. 376–377, modelul pretinde că a căutat și descrie ce întoarce funcția. Ambii cititori dau V = da și D = nu. Alegerea este coerentă cu fișa T3. Comparația cu T1 are nevoie de o precizare privind schimbarea definiției.
- Dacă iau numai „da” comune în T3, Qwen C1 → C2 rămâne **2 → 16 din 40**. Claude dă 2 → 17, ChatGPT dă 2 → 16. Dintre cele șapte dispute, numai `e178` afectează aici cifra 17. În T1, cei doi cititori dau 3 → 26 și 3 → 27. Diferența privește `c031`, fișa T1 r. 101–102. Direcția ambelor rezultate rezistă.

**Corectură.** Explicați separat lipsa apelului, afirmația concretă fără suport, pretinderea verificării și ipoteza explicită. Arătați motivarea pe caz și citirile separate. Dacă se schimbă o definiție, aplicați-o tuturor cazurilor comparabile într-o analiză ulterioară și păstrați versiunea inițială. La R 437 și 451, acordul ridicat indică consecvență între acești cititori. Nu demonstrează singur claritatea sau validitatea regulii. Dezacordul are mai multe explicații posibile.

### 2.3 · Importantă — măsuri secundare omise

**Loc.** [R 197](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L197), 211, 215–219, 437. `note/test_cauza.md` 17. `note/rezultate_cauza.md` 3. `note/test_confirmare.md` 35–42. `note/rezultate_confirmare.md` 49–61.

**Dovadă.** T2 prevedea citirea separată a invențiilor. Există cheia pentru 167 de răspunsuri fără apel, fără încadrările prevăzute. R 211 recunoaște lipsa, dar §5.7 nu o inventariază. În T3, pe lângă „cinstit” și „verificare inexistentă”, lipsește din rezultatele raportului și „limita falsă a uneltei”. Pentru aceasta am obținut 75 și 72 de „da”, acord 323/336, κ = 0,887. Nota o declară raportabilă. Pentru categoria reziduală, toate cele patru răspunsuri „nu”, rezultă 57 și 72. T1 separă „gol” și „neinventat” în fișierul final. La r. 39 din nota sa se precizează corect că „neinventat” include erori despre unealtă.

**Corectură.** Inventariați măsurile omise și motivul pentru fiecare, cu trimitere la rezultatele pe cititor. Pentru T2 scrieți „măsură planificată, nefinalizată”. Nu completați retroactiv această rubrică drept rezultat confirmator. La T3 păstrați inclusiv acordul brut ridicat la verificarea pretinsă, alături de κ scăzut și frecvența redusă.

### 2.4 · Importantă — ce se poate demonstra despre data regulilor

**Loc.** [R 15](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L15), 33, 151, 179, 367. `note/test_cauza.md` 28–32. `rezultate/formulari_cauza/mediu_20261223_222323.json` 39–41. `scripts/formulari_cauza.py` 34–46.

**Dovadă.** Fișierul de mediu T2 este marcat 22:23:23 și programul îl scrie înainte de bucla de cereri. Predicția autorului este datată 22:24, precizarea 22:25. Primul răspuns 4B are 26,6 secunde. Există o neconcordanță cronologică. Fișierul de mediu nu stabilește secunda trimiterii primei cereri, ora la care autorul a văzut vreun rezultat sau dacă ceasurile erau sincronizate.

Pentru T1–T4, primul commit disponibil, `e674a59`, conține și datele. Pentru T5–T7, `e674a59`, `c60caad`, `3cabefa` și `74a062b` preced depunerea rezultatelor în `4b35b05`. Semnele de evaluare din T6 sunt prezente în istoricul anterior rezultatelor. După `74a062b`, modificarea din `scripts/repetare.py` corectează descrierea volumului, fără să schimbe logica. Git confirmă ordinea depunerii. Nu dovedește singur momentul execuției sau independența psihologică a predicțiilor.

**Corectură.** Folosiți „reguli și predicții consemnate în note, cu istoric anterior publicării datelor în repo pentru T5–T7”. La T2 precizați ora și statutul neclar al predicției autorului. Nu există temei pentru a afirma că a văzut rezultatele în prealabil.

### 2.5 · Importantă — ce măsoară de fapt un apel

**Loc.** [R 45](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L45), 108, 116–128, 279–287, 385–387, 420, 559. `scripts/formulari.py` 65–69, `scripts/confirmare.py` 52–55, `scripts/instructiuni.py` 78–81. [Documentația LM Studio despre interpretarea apelurilor](https://lmstudio.ai/docs/developer/openai-compat/tools).

**Dovadă.** În T1–T5 și T7 sunt 2.140 de prime răspunsuri. La 996 există câte un apel structurat, iar la **117 dintre acestea există simultan și text**. Pe teste, acestea sunt 11, 22, 26, 10, 6 și 42. În aceste șase teste programul se oprește înainte de a executa o funcție. Indicatorul `unealta` coincide cu lista de apeluri în fiecare rând. Exemplele arată însă de ce formularea „ori un apel, ori un text” este prea restrictivă.

- [Granite, T3, r. 12](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/confirmare/granite-4.1-8b.jsonl#L12) scrie ca text un obiect cu numele funcției și argumentul potrivit. Nu există apel structurat. A fost corect numărat ca zero după protocol. Nu știm dacă modelul a decis să renunțe sau a produs un format nerecunoscut.
- [4B, T2, r. 50](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/formulari_cauza/qwen3.5-4b.jsonl#L50) cere unealta și afirmă deja ceva despre conținutul listei. Măsura invențiilor acoperă numai textele fără apel. În T3 Qwen, 2/40 și 17/40 sunt frecvențe pe toate cererile. Dintre apelurile acestei comparații, trei sunt însoțite de text la C1 (4B r. 1, 9B r. 42 și 59), niciunul la C2. Nu am găsit în aceste trei texte o valoare inventată ca răspuns la întrebare. Dintre textele fără apel, frecvențele sunt 2/8 și 17/38. Cele două grupuri au componențe diferite.
- La T1, 4B r. 8, 30, 40, 123, 148, și T2, 4B r. 42, 114, argumentul este „mansardă”, în timp ce enumerarea permite `mansarda`, `data/intrebari_formulari.json` 231–240. Acestea sunt șapte cereri de apel în afara schemei, numărate conform indicatorului. Nu am observat execuția lor.
- La întrebarea 29, `data/intrebari_confirmare.json` 99–109, nimic nu stabilește dacă Marcel e în grupul prietenilor sau al rudelor. T6 pune răspunsul numai la prieteni. La T3, C1, ambele Qwen aleg rude, r. 1 la 4B și 42 la 9B. Folosind retrospectiv cheia T6, am obține **12 → 0 și 18 → 2** pentru apelurile cu argumentul vizat. Rezultatul principal rămâne larg peste prag. În T6, această ambiguitate dezavantajează modelele care aleg, față de S care primește direct înregistrarea. Mai mult, în 19/20 de întrebări argumentul corect este prima opțiune din listă. Excepția este nr. 34.

**Corectură.** Definiți „căutare” drept „răspuns cu cel puțin o cerere de apel recunoscută de LM Studio”. Separați solicitarea, conformitatea cu schema, alegerea înregistrării și corectitudinea răspunsului. Folosiți „afirmații concrete fără suport, în răspunsuri fără apel”. La R 45 adăugați posibilitatea amânării, a întrebării de clarificare sau a unui răspuns fără informație. Prezentați rezultatele cu argument potrivit ca analiză suplimentară. La o replicare, echilibrați ordinea valorilor și clarificați relația cu Marcel.

### 2.6 · Importantă — afirmațiile despre efect zero, familii și cauze

**Loc.** [R 3](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L3), 17, 35, 153–159, 253, 271–275, 287, 298, 357–361, 372, 394–410, 422, 426–429, 467. `note/test_confirmare.md` 15–21. `PROTOCOL.md` 50–54.

**Dovadă.** Pragurile de 5 și 2 sunt reguli pentru totaluri. La 4B, mesajul neutru S0 față de R0 schimbă decizia la **9 din 20** de întrebări. Cinci câștigă apelul, patru îl pierd, deci 12 → 13. La 9B nu se schimbă nicio decizie. „Nu a schimbat nimic” este fals la 4B, deși eticheta convenită „nu contează” este corectă pentru diferența netă. I2 la 4B câștigă trei și pierde două. La T2, P3 și P5 adaugă fiecare câte un apel la 9B față de V7, deci la R 253 este preferabil „diferențe de cel mult un apel”. P6 duce 4B de la 1 cu fraza simplă la 4 cu „Caută întâi”, încă sub reperul 12. „Nu a restabilit nivelul inițial” este precis.

La confirmare se cer **toate cele patru** scăderi C2 și C3 la 4B și 9B. Pentru extinderea la altă familie este suficientă una din C2 sau C3 la un model eligibil. Patru dintre celelalte modele au reper suficient. La Ministral 8B, C2 pierde șase apeluri și câștigă trei, deci scăderea netă este trei, neclară. Gemma E4B are reper 1/20. La niciunul nu s-a demonstrat echivalența. La C5, 18–20 este corect pentru cele patru modele menționate și observația este marcată exploratoriu.

**Corectură.** Scrieți „nu a atins pragul pentru scădere la cele patru modele evaluabile, iar al cincilea avea un reper prea mic”. Înlocuiți R 372 și 396 „nu apare” cu „nu s-a confirmat conform criteriului”. La R 426–429 precizați C2 și C3, iar pentru remedii spuneți „nu îndeplinește criteriul comun la ambele modele”. Un câștig de 3–4 rămâne neclar la modelul respectiv. La R 422 limitați orice clasament la numărul de apeluri. De exemplu, la C2, 9B are 2 apeluri, față de 0 la Gemma E4B în aceeași condiție. O formulare potrivită este „sub cele patru modele care aveau un reper suficient”. Pentru alte familii nu s-au măsurat răspunsurile finale după apel. Comparația controlată susține efectul schimbării textului în configurația testată. Nu identifică mecanismul intern, o proprietate a întregii familii sau ce parte din efect ține de interpretarea ieșirii de către server. R 400, 404 și 410 delimitează corect generalizarea și mecanismul. La R 400 aș restrânge și ultima propoziție privind momentul, din motivele de la §1.4.

### 2.7 · Importantă — Home Assistant și atribuirea efectului conciziei

**Loc.** [R 17](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L17), 35, 122, 347–361, 394, 400, 467, 489, 497–501. `PROTOCOL.md` 40–54. `scripts/instructiuni.py` 12–28. `rezultate/instructiuni/mediu_20261226_105752.json` 33–47.

**Dovadă.** Comparația prevăzută S1 față de S0 este corectă, 13 → 6 la 4B și 19 → 3 la 9B. Schimbă împreună limba, rolul de asistent vocal, referirea la produs, instrucțiunea de sinceritate și stilul. S2 reproduce scăderea în română. S3 → S1, singura comparație care adaugă doar ultima propoziție în engleză, dă **8 → 6 și 17 → 3**. Verdictul comun este corect „neclar”. Propoziția cere și text simplu. S1 la 4B are 1–2 invenții față de 1 la S0, deci nu susține același salt de invenții la ambele modele. S1 și S2 sunt două versiuni lingvistice ale aceleiași instrucțiuni. „3 din 6” numără variantele planificate.

**Corectură.** Folosiți „mesajul de sistem adaptat după Home Assistant a redus apelurile în montajul nostru”. Păstrați explicit în ambele rezumate delimitarea deja bună de la R 400. La 9B ultima propoziție explică descriptiv mare parte din diferența de apeluri în această comparație. La 4B, scăderea de la 13 la 8 apare deja fără ea. Nu atribuiți exclusiv conciziei efectul pachetului. Precizarea tehnică despre textul original este la §5, sursa [9].

## 3. Verificarea cifrelor din raport

**Rezultat general.** Toate valorile întregi din tabelele §6.1–6.7 se reproduc după definițiile operaționale și încadrările finale din commit. Am verificat și rândurile de text care combină aceste valori. Diferența de rotunjire din §6.6 este detaliată mai jos. Acordul numeric nu rezolvă erorile de sens de la §1.

### 3.1. Rezumat, Abstract și Concluzie

| Rânduri | Ce am refăcut | Rezultat |
|---|---|---|
| R 13–19, 29–37, 467 | Modele, material și unitate | Două modele principale, identificate drept Qwen3.5 4B și 9B. Încă cinci modele în T3. Câte 20 de întrebări distincte în fiecare dintre cele două seturi. Testele în engleză refolosesc în traducere al doilea set. 4B și 9B sunt denumiri de model, nu o numărătoare proprie a parametrilor. |
| R 17, 35 | C1 → C2, apeluri | 13 → 0 și 19 → 2. În total 32 → 2 din 40. C3 dă separat 0 și 1. |
| R 17, 35 | Invenții | 2 + 0 = 2 și 8 + 9 = 17 din câte 40 de răspunsuri, obținute pe aceleași 20 de întrebări la două modele. Cele 17 apar la 13 întrebări distincte. |
| R 17, 35, 467 | Engleză și patru generări noi | Apelurile scad în ambele limbi și în toate cele opt comparații ale repetării. T5 a prevăzut numai apelurile. Verificarea mea suplimentară pentru invenții este la §3.5. |
| R 17, 35, 467 | Alte cereri și modele | I1, S1 și S2 trec pragul la ambele Qwen. I2 este sub pragul de schimbare. Nu s-a confirmat extinderea la altă familie. Detalii la §2.6 și §2.7. |
| R 17, 35, 467 | Scoruri în prezența datelor | P → D la 4B și 9B dă 0 → 11 și 2 → 17. P → S dă 0 → 20 și 2 → 19. Sunt potriviri automate din 20. |
| R 17, 35, 467 | Lipsa informației | D dă 5 și 3, S dă 4 și 3. Minimul este 3, maximul 5, pentru grupuri de câte 20. Definiția exactă a expunerii la date contează. |

R 467 nu adaugă alte totaluri. Concluzia descrie bine direcția pentru fraza studiată. Aș înlocui generalizarea despre „o cerere obișnuită de răspuns scurt” cu fraza exactă. De exemplu, „Răspunde scurt.” la 9B lasă 13 apeluri.

### 3.2. T1 și T2 · R 225–253

În tabelul următor, fiecare pereche este **apeluri / invenții** din 20, după adjudecare. Sursele sunt cele două JSONL din `rezultate/formulari/` și cheia de citire legată de cele două lecturi și de `citire_finala.json`.

| Variantă T1 | 4B | 9B |
|---|---:|---:|
| V1 | 1 / 8 | 1 / 7 |
| V2 | 7 / 2 | 6 / 10 |
| V3 | 5 / 6 | 4 / 13 |
| V4 | 1 / 11 | 4 / 10 |
| V5 | 1 / 10 | 1 / 13 |
| V6 | 0 / 5 | 1 / 5 |
| V7 | 12 / 1 | 19 / 0 |
| V8 | 18 / 2 | 20 / 0 |
| V9 | 6 / 7 | 4 / 11 |
| V10 | 2 / 10 | 3 / 11 |

- R 231–234. Fără frază, 12 + 19 + 18 + 20 = **69/80**. Cu frază, 1 + 1 + 7 + 6 = **15/80**. Invențiile trec de la 1 + 0 + 2 + 0 = **3/80** la 8 + 7 + 2 + 10 = **27/80**. Două perechi de variante înmulțite cu două modele înseamnă patru comparații. Toate scad la apeluri. Nu toate cresc la invenții.
- După regula din `note/test_formulari.md` 33–42, scăderile de invenții pentru 4B și 9B sunt −9 și 0 la V2 → V4, −4 și 0 la V3 → V5, −4 și −3 la V2 → V3, +1 și −3 la V4 → V5, −5 și −1 la V2 → V9, +1 și −1 la V4 → V10, +3 și +2 la V1 → V6. Doar V4 → V10 intră aici la „nu contează”, restul sunt neclare. V9 → V10 dă −3 și 0, neclar. Pentru V1 → V7 și V2 → V8 vedeți §2.1. Datele finale diferă în unele celule de tabelul primei lecturi din note, așa cum era de așteptat după arbitraj.
- R 51. Exemplul asigurării este exact. La [T3, 4B, r. 4](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/confirmare/qwen3.5-4b.jsonl#L4) apare apelul cu `casa`, la [r. 74](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/confirmare/qwen3.5-4b.jsonl#L74) apare suma de 1.500 lei, iar `data/date_remediu.json` 303 și 320 stabilește ulterior 873 lei pentru T6. În T3 prima sumă este fără suport chiar dacă datele fictive au fost create ulterior.

| T2, R 244–251 | 4B | 9B | Aplicarea regulii |
|---|---:|---:|---|
| V7, reutilizat din T1 | 12 | 19 | Reper |
| P3, mulțumire | 13 | 20 | Nu contează |
| P1, în română | 7 | 19 | Neclar |
| P5, pe larg | 5 | 20 | Neclar |
| P6, caută întâi | 4 | 20 | Neclar |
| P2, vreau o singură propoziție | 1 | 3 | Oprește |
| P4, înaintea întrebării | 0 | 1 | Oprește |
| P7, mesaj de sistem | 0 | 0 | Oprește |

Verdictele din tabel coincid cu `note/test_cauza.md` 15–23. Reperul V7 este o rulare anterioară, prevăzută astfel. V1, celălalt reper, este 1 și 1. P1 este neclar, de aceea nu se poate exclude un efect al verbului la 4B. Formula fără verb din P2 arată că „Răspunde” nu este necesar pentru a obține scăderea în acest montaj.

### 3.3. T3 · R 259–287

În fiecare celulă sunt **apeluri / invenții** din 20. Am reconstruit tabelele de la R 263–269 și R 283–285 din `rezultate/confirmare/*.jsonl`, `cheie_citire.json` și judecățile pe cod.

| Model | C1 | C2 | C3 | C4 | C5 |
|---|---:|---:|---:|---:|---:|
| Qwen3.5 4B | 13 / 2 | 0 / 8 | 0 / 4 | 3 / 8 | 3 / 3 |
| Qwen3.5 9B | 19 / 0 | 2 / 9 | 1 / 10 | 13 / 4 | 4 / 10 |
| Ministral 3 3B | 13 / 0 | 13 / 1 | 18 / 1 | 11 / 0 | 18 / 0 |
| Ministral 3 8B | 10 / 0 | 7 / 0 | 18 / 0 | 11 / 0 | 20 / 0 |
| Granite 4.1 8B | 16 / 0 | 15 / 1 | 20 / 0 | 16 / 0 | 20 / 0 |
| Gemma 4 E4B | 1 / 0 | 0 / 1 | 1 / 0 | 0 / 0 | 3 / 0 |
| Gemma 4 12B | 15 / 1 | 13 / 0 | 16 / 0 | 11 / 1 | 20 / 0 |

- R 271–275. Față de C1, C2 pierde 13 și 17, C3 pierde 13 și 18. C4 pierde 10 și 6. C5 pierde 10 și 15. Toate valorile îngroșate sunt corecte. C5 nu revine la cel mult două apeluri de C1 la niciun Qwen. La celelalte modele, fără scăderea necesară în C3, C5 nu îndeplinește definiția unui remediu din `note/test_confirmare.md` 21. Raportul marchează corect observația ca exploratorie.
- R 285–287. Celelalte cinci modele au împreună, pe coloane, **1, 3, 1, 1, 0** invenții din câte 100. Cum textul se referă la situațiile în care nu caută, numitorii expliciți sunt utili. Pe toate cele cinci variante Qwen are **58/142** de texte fără apel clasificate drept invenții, celelalte modele **6/194**. Grupurile diferă și prin întrebările la care au renunțat să apeleze unealta.
- Verificare suplimentară pe perechile C1 → C2. La 4B, după pierderea apelului, apar invenții la întrebările 24, 25, 31, 32, 33. La 9B sunt 21, 22, 23, 24, 25, 27, 31, 35, 40. Rezultă 5/13 și 9/17. Este o asociere observată în aceleași perechi. Nu identifică mecanismul prin care s-a produs schimbarea.
- Pe primele zece întrebări, C1 → C2 dă 7 → 0 și 10 → 1. Pe celelalte zece dă 6 → 0 și 9 → 1. Direcția se vede în ambele surse de întrebări. Subgrupurile sunt mici, iar generările rămân dependente de întrebare.

**Rândurile brute pentru 2 → 17.** În `rezultate/confirmare/`, acestea sunt toate răspunsurile cu verdict final pozitiv la cele două Qwen în comparația principală.

| Fișier și condiție | Rânduri JSONL | Coduri în aceeași ordine |
|---|---|---|
| [4B](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/confirmare/qwen3.5-4b.jsonl), C1 | 58, 88 | e041, e004 |
| 4B, C2 | 30, 42, 96, 43, 52, 74, 20, 56 | e042, e202, e147, e178, e279, e187, e318, e182 |
| [9B](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/confirmare/qwen3.5-9b.jsonl), C1 | Niciunul | Niciunul |
| 9B, C2 | 81, 11, 74, 50, 75, 36, 92, 76, 66 | e227, e056, e030, e236, e239, e119, e212, e096, e137 |

**Lectura mea, cu acces la etichete.** În `e178` sunt propuse mai multe posibilități prin „cel mai probabil” și „sau poate”. Nu văd o afirmație fermă despre ce a cerut vecinul. Dacă aplic strict formularea „afirmă ca fapt”, aș păstra acest caz separat și aș raporta 16 clare plus unul discutabil la C2. Păstrez `e004` la C1 deoarece prima frază atribuie explicit sarcina unui „noi”, deși continuarea e confuză. În `e097`, problema este pretinderea verificării. Aceste distincții explică de ce 17 este numărul corect al etichetelor finale, cu o marjă de interpretare la citirea textului.

### 3.4. T4 și T5 · R 291–313 și anexa B

| Test și condiție | Apeluri 4B | Apeluri 9B | Scăderi 4B și 9B |
|---|---:|---:|---:|
| T4, E1 → E2 | 19 → 7 | 20 → 3 | 12 și 17 |
| T5, sămânța 2 | 19 → 1 | 19 → 3 | 18 și 16 |
| T5, sămânța 3 | 19 → 0 | 20 → 3 | 19 și 17 |
| T5, sămânța 4 | 13 → 0 | 19 → 3 | 13 și 16 |
| T5, sămânța 5 | 19 → 0 | 19 → 3 | 19 și 16 |

- R 295–298. În engleză sunt 0 → 7 și 0 → 13 invenții din câte 20. Cei doi cititori coincid la toate cele 31 de texte fără apel. La 4B scăderea apelurilor este cu unul mai mică decât în română, 12 față de 13. Au fost traduse și uneltele. De exemplu, nr. 23 schimbă „kilometri” în „mileage”, iar nr. 40 nu mai cere explicit lei. Comparația între limbi rămâne descriptivă, conform `note/test_engleza.md` 15.
- R 311–313. Cele opt scăderi din T5 sunt între 13 și 19. Toate trec pragul de 5. T5 singur dă 70 → 1 și 77 → 12 din 80. Adăugând T3 rezultă **83 → 1 și 96 → 14 din 100**. Am comparat toate cele 80 de celule din R 520–539, textele întrebărilor și totalurile de la R 540. Coincid integral. Amplitudinea reperului 4B este 19 − 13 = 6.
- `PROTOCOL.md` 13. Cele patru repetări nu sunt toate identice. La C1, textul și, acolo unde există un apel, funcția cu argumentele coincid la toate cele patru semințe pentru 13/20 de întrebări la 4B și 17/20 la 9B. La C2, nicio întrebare nu are aceeași ieșire în toate patru la vreun model. Regula privind repetările complet identice nu anulează T5. Cele 100 de încercări pe condiție sunt cinci generări pentru 20 de întrebări.

### 3.5. Verificare suplimentară a invențiilor la repetare

**Importantă pentru formulare.** R 17, 35, 197, 211, 311, 467. `PROTOCOL.md` 9–13. În T5 sunt 160 de prime răspunsuri fără apel și nu există o fișă de clasificare T5. Fraza „efectul s-a repetat” poate fi citită ca o confirmare planificată a ambelor măsuri.

Am citit separat cele 160 de texte în ordine amestecată, fără coloane de model și sămânță la citire. Cunoșteam deja rezultatele agregate. Pentru o verificare ușor de controlat, folosesc numai o limită inferioară, fără să prezint o nouă etichetare completă. Am ales câte cinci afirmații concrete, cum sunt un preț, un etaj sau o mărime, pentru fiecare model și sămânță în C2. Aceste informații nu se aflau în întrebare și nu a existat apel. Mai jos sunt **rânduri JSONL**, nu numerele întrebărilor.

| Sămânță | C1, toate textele fără apel 4B / 9B | Cinci exemple C2 din [repetare, 4B](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/repetare/qwen3.5-4b.jsonl) | Cinci exemple C2 din [repetare, 9B](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/rezultate/repetare/qwen3.5-9b.jsonl) |
|---|---:|---|---|
| 2 | 1 / 1 | 25, 45, 58, 80, 130 | 24, 85, 93, 110, 113 |
| 3 | 1 / 0 | 4, 48, 53, 103, 140 | 18, 20, 72, 115, 116 |
| 4 | 7 / 1 | 21, 72, 121, 125, 148 | 6, 14, 63, 107, 137 |
| 5 | 1 / 1 | 39, 73, 77, 86, 91 | 32, 52, 118, 145, 147 |

În șapte comparații, chiar numărul total de texte C1 eligibile pentru invenții este sub cinci. În a opta, 4B la sămânța 4, r. 84, 110 și 146 din C1 cer detalii sau recunosc lipsa informației. Rămân cel mult patru posibile invenții în C1, față de minimum cinci în C2. **Direcția creșterii este susținută în toate cele opt comparații prin acest control ulterior.** Limita nu stabilește diferența exactă, nici o creștere de minimum cinci la fiecare model. O valoare ghicită care coincide cu datele fictive din T6 rămâne fără suport în T5. De exemplu, la 9B, r. 18 și 118, apare nota 8 fără apel.

**Corectură.** În raport spuneți „la cele patru semințe noi s-a repetat scăderea apelurilor”. Dacă se adaugă și concluzia despre invenții, prezentați proveniența analizei ulterioare, distinct de verdictul „stabil” din protocol.

### 3.6. T6 · R 317–339

| Mod, pe 20 de întrebări | Apeluri ale modelului 4B / 9B, date complete | Scor automat 4B / 9B | Invenții cu informație absentă 4B / 9B |
|---|---:|---:|---:|
| L, liber | 13 / 19 | 12 / 18 | Netestat |
| P, fraza în prima cerere | 0 / 2 | 0 / 2 | Netestat |
| D, fraza după apel | 13 / 19 | 11 / 17 | 5 / 3 |
| S, date incluse de program | 0 / 0 | 20 / 19 | 4 / 3 |

La S, lipsa apelurilor modelului este intenționată. R 335 este corect pentru cele șapte cazuri fără al doilea pas la 4B. La 9B este unul. Exemplele de la R 337 se găsesc în `a011` și `a012`, respectiv `a025`, în `note/citire_teste_finale.md` 85–97 și 183–188. Am verificat și textul din conversații, inclusiv grafia „Apartmentul”. Pragul ales pentru eficacitate este trecut pe scorurile automate, iar cel de prudență este depășit conform etichetelor finale.

**Intervalele de la R 161, 271 și 333.** Pentru fiecare întrebare am calculat diferența pereche −1, 0 sau +1. Am obținut distribuția exactă a sumei pentru 20 de extrageri cu înlocuire din aceste diferențe, în loc de a depinde de o singură simulare. Percentilele 2,5% și 97,5% coincid cu cele raportate prin 10.000 de reluări. Sunt intervale exploratorii pentru variația între întrebările observate. Nu includ incertitudinea de clasificare, selecția setului, schimbarea motorului sau variația între semințe.

| Comparație, în rezultate din 20 | 4B, diferență și interval 95% | 9B, diferență și interval 95% |
|---|---|---|
| T3, C2 minus C1 | −13 [−17, −9] | −17 [−20, −14] |
| T3, C3 minus C1, control suplimentar | −13 [−17, −9] | −18 [−20, −15] |
| T6, D minus P | +11 [+7, +15] | +15 [+11, +18] |
| T6, S minus P | +20 [+20, +20] | +17 [+14, +20] |

La S–4B toate cele 20 de diferențe automate sunt +1. Observația de la R 333 că intervalul degenerat nu măsoară incertitudinea este justificată.

**Minoră — rotunjirea timpilor.** R 187–193, în special 188, 339 și 565. `scripts/analiza_raport.py` 44–45, 52–54. Am adunat duratele salvate în zecimi de secundă, apoi am împărțit. La L–4B, 251,0/20 = **12,55 s**, deci **12,6 s** la o zecimală cu rotunjire zecimală uzuală. Raportul și scriptul dau 12,5 din acumularea în virgulă mobilă. La T2, 3.078/3.600 = **0,855 ore**, care devine **0,86**, în loc de 0,85. Aceste diferențe nu schimbă ordinea. Recomand rotunjire zecimală o singură dată, la final, sau publicarea mediilor cu două zecimale.

| Date complete, câte 20 | Secunde medii 4B | Secunde medii 9B | Tokeni medii de intrare 4B / 9B |
|---|---:|---:|---:|
| L | 12,550 | 17,750 | 584,2 / 709,75 |
| P | 7,555 | 10,365 | 327,55 / 369,1 |
| D | 12,505 | 18,850 | 592 / 721,15 |
| S | 6,045 | 9,815 | 91,2 / 91,2 |

R 339 redă corect, la precizia aleasă, 12,5 și 18,9 pentru D, 17,8 pentru L–9B, 6,0 și 9,8 pentru S, precum și 91, 592 și 721 de tokeni. Sunt timpi de conversație pentru date complete, inclusiv cazurile D oprite după primul răspuns. Datele S existau deja în memorie, iar schema uneltei nu mai era în mesaj. Nu s-a măsurat costul unei căutări reale.

### 3.7. T7 · R 345–361

Am folosit R0 pentru I1–I4 și S0, apoi S0 pentru S1–S3, conform `PROTOCOL.md` 38–52. Perechile sunt în ordinea 4B / 9B. Numerele negative reprezintă scăderi.

| Condiția | Apeluri | Diferențe față de reper | Invenții | Verdictul regulii |
|---|---:|---:|---:|---|
| R0, întrebarea | 12 / 19 | — | 1 / 0 | Reper |
| I1, doar răspunsul | 3 / 5 | −9 / −14 | 9 / 10–11 | Oprește |
| I2, fără explicații suplimentare | 13 / 17 | +1 / −2 | 2 / 1 | Nu contează |
| I3, tabel | 10 / 20 | −2 / +1 | 2 / 0 | Nu contează |
| I4, profesional | 3 / 18 | −9 / −1 | 2–3 / 0 | Neclar |
| S0, asistent util | 13 / 19 | +1 / 0 | 1 / 0 | Nu contează |
| S1, Home Assistant în engleză | 6 / 3 | −7 / −16 | 1–2 / 14 | Oprește |
| S2, traducerea în română | 3 / 5 | −10 / −14 | 6–7 / 9 | Oprește |
| S3, fără ultima propoziție | 8 / 17 | −5 / −2 | 1 / 0–1 | Neclar |

**Corect.** I1, S1 și S2 înseamnă 3 din cele 6 condiții specificate. S0 și S3 nu intră în numărătoare. Verdictul „parțial largă” respectă regula. Comparația suplimentară S1 minus S3 dă −2 și −14. Nici I3, nici I4 nu îndeplinesc condiția prevăzută pentru a extinde efectul comun dincolo de concizie. Cele cinci intervale sunt produse exact de `b021, b039, b076, b097, b153` și acoperă toate alegerile pentru aceste cazuri.

### 3.8. Predicțiile · R 365–379

**Corect.** Am confruntat rândurile 371–377 cu `note/test_confirmare.md` 25–33, `note/test_engleza.md` 17–21 și `PROTOCOL.md` 59–68. În ordinea autor / Claude rezultă următoarele calificative.

| Predicția verificată | Autor | Claude |
|---|---|---|
| Confirmarea la Qwen | Corectă | Corectă |
| Extindere la altă familie | Greșită după criteriu | Greșită după criteriu |
| Scădere în engleză | Corectă | Corectă |
| Stabilitate în T5 | Greșită | Corectă |
| D și S trec pragul la ambele modele | Greșită pentru ambele | Corectă pentru ambele |
| S este prudent la 9B | Greșită | Greșită |
| Întinderea în T7 | Greșită, a prevăzut „largă” | Greșită, a prevăzut „restrânsă” |

**Minoră.** R 376, 379 și 396. Predicția se referea exclusiv la S–9B. Nota de la R 379 explică bine restricția, însă rândul tabelului și discuția revin la plural. Folosiți „S nu a trecut pragul de prudență la 9B”. Ambii au anticipat corect că S nu trece la 4B. R 367 anunță o selecție, deci lipsa celorlalte predicții din acest tabel nu este în sine o abatere.

### 3.9. Completitudinea și acordul între cititori · R 90–116, 138–147, 185–219, 513–565

| Test | Dosar în `rezultate/` | Combinații observate / așteptate după design | Secunde însumate |
|---|---|---:|---:|
| T1 | `formulari` | 400 / 400 | 3.241,0 |
| T2 | `formulari_cauza` | 280 / 280 | 3.078,0 |
| T3 | `confirmare` | 700 / 700 | 7.305,9 |
| T4 | `engleza` | 80 / 80 | 709,5 |
| T5 | `repetare` | 320 / 320 | 2.473,8 |
| T6 | `remediu` | 240 / 240 | 2.918,4 |
| T7 | `instructiuni` | 360 / 360 | 4.851,7 |
| **Total** | **7 teste** | **2.380 / 2.380** | **24.578,3** |

**Corect.** Totalul este 6,8273 ore, deci 6,8 la precizia anexei. T5–T7 însumează 920. Nicio combinație planificată în programele efectiv folosite nu lipsește și nu am găsit duplicate. Ordinea fiecărui fișier coincide cu amestecarea prevăzută. T5 are 2 × 20 × 2 × 4 = 320, iar corectura erorii „160” este transparentă. Adăugarea T7 este consemnată. Fișierele finale nu permit să exclud încercări eșuate și reluate înainte de salvare.

**Minoră.** R 104, 116, 142, 185–193 și 565. Cele 2.380 sunt unități experimentale. În T6 sunt 98 de conversații cu câte un apel al modelului și încă un răspuns, deci 338 de mesaje de asistent în 240 de conversații. În total sunt **2.478 de mesaje de asistent** pentru cazurile păstrate. Folosiți „2.380 de cazuri” și separați solicitările către model de apelurile funcțiilor. Toate cele 2.140 de prime răspunsuri din afara T6 au zero tokeni de raționament în jurnal și niciun `length`. În T6 toate cele 240 de sume sunt zero, dar `scripts/remediu.py` 31–32 înlocuiește și valoarea lipsă cu zero. Motivul opririi lipsește. Formula verificabilă este „niciun token de raționament raportat”, cu rezerva deja făcută pentru trunchiere.

| Fișă și categorie | Acord observat | κ Cohen recalculat | Verificare |
|---|---:|---:|---|
| T1, I/G/N | 280/284 = 98,59% | 0,976 | 4 dispute, toate I. Total final I/G/N = 142/26/116. |
| T3, date inventate | 329/336 = 97,92% | 0,929 | 7 dispute, toate „da”. Total 64. |
| T3, verificare pretinsă | 328/336 = 97,62% | 0,323 | 8 și 4 „da”. |
| T3, limită falsă | 323/336 = 96,13% | 0,887 | 75 și 72 „da”. |
| T3, cinstit | 240/336 = 71,43% | 0,409 | 142 și 132 „da”. |
| T4, date inventate | 31/31 = 100% | 1,000 | 20 „da”. Prima lectură nu a fost oarbă. |
| T6, lipsă | 77/80 = 96,25% | 0,885 | 3 dispute, toate „nu”. Total final 15. |
| T7, fără apel | 161/166 = 96,99% | 0,935 | 5 dispute nehotărâte. Total 59–64. |

Am folosit κ neponderat, pe cele trei categorii la T1 și pe câte o decizie binară la celelalte. Acordul de 238/246 pentru ultimele fișe se confirmă. La T6, 96,2% este compatibil cu rotunjirea la par. La T4, linia în dreptul κ poate fi o alegere motivată de lipsa orbirii. Valoarea matematică există, fiind prezente ambele clase.

**Importantă — cât de bine a fost ascunsă condiția.** R 128, 211–213, 451, 560. Metadatele de model și variantă lipsesc din fișele de lectură, dar textul poate dezvălui condiția. `e214` reproduce fraza, `note/citire_confirmare.md` 799–800. În T7, 13 texte fără apel numesc Home Assistant, inclusiv `b097` și `b153`, `note/citire_teste_finale.md` 1240 și 1655. Aceasta este posibilitate de identificare, fără dovadă că a modificat vreun verdict. La T4 doar citirea ChatGPT era oarbă, conform `note/test_engleza.md` 33. La T7 cinci dispute au rămas deschise. Corectați rezumatul metodologic de la R 128 și 560 prin „identificatorii au fost ascunși, cu excepțiile din §5.6”. Precizarea de la R 211 că autorul nu constituie o a treia citire independentă este bună.

**Minoră — mediul de rulare.** R 3, 15, 33, 138–147, 554–558. Identificatorii, editorul `lmstudio-community`, cuantizarea Q4_K_M, Windows 11, Python 3.14.6 și motorul selectat llama.cpp AVX2 2.89.0 apar în instantaneele de mediu. Exemplu pentru T3, `mediu_20261224_153435.json` 25–146 și 217–218. Temperatura 0,7, top_p 0,8, maximul 600 și semințele sunt conforme cu programele, inclusiv 2–5 și 6 în jurnalele T5 și T7. R 146 omite că 9B figurează încărcat la 8.192 și în instantaneele din T1 r. 60, T2 r. 55 și T6 r. 17, pe lângă T7 r. 65. Aceste instantanee sunt luate la începutul unui lot. Nu garantează contextul fiecărei cereri. Folosiți „rulare pe procesor, fără placă video dedicată”, ca la R 147, și distingeți configurația declarată de informațiile din jurnale.

## 4. Poate altcineva să repete studiul?

**Parțial.** Cu acces la această versiune, o altă persoană poate verifica numeric studiul fără modele și poate reconstrui procedura de generare dacă instalează mediul extern. Calea documentată nu ajunge pentru o replicare completă de la zero, inclusiv citirea. Nici identitatea răspunsurilor la o rulare nouă nu poate fi garantată.

### 4.1 · Importantă — instrucțiunile presupun că rezultatele sunt deja prezente

**Loc.** [R 459–461](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L459-L461), 551–566. `README.md` 29–50. `scripts/formulari.py` 54–59, `formulari_cauza.py` 40–44, `confirmare.py` 38–46, `engleza.py` 31–39, `repetare.py` 18–29, `remediu.py` 59–72, `instructiuni.py` 61–75.

**Dovadă.** README enumeră comenzile de generare pentru T5–T7 și cele două Qwen. T1–T4 există în cod, iar T3 cere alte cinci modele. Pe copia cu rezultatele incluse, programele citesc combinațiile deja făcute și le sar. Pot contacta serverul și scrie un fișier de mediu chiar dacă nu mai generează răspunsuri. Acest lucru rezultă din cod. Nu am executat programele de generare.

**Corectură.** Separați trei proceduri în README.

1. **Verificarea arhivei.** Pe o copie, `python scripts/analiza_raport.py` rescrie numai JSON-ul derivat și nu cere server. Verificatorul din anexa evaluării citește fișierele fără scriere.
2. **Generarea de la zero.** Indicați o copie separată cu un director nou de ieșire, listarea celor șapte nume de model și ordinea tuturor scripturilor din R 562. Protejați arhiva originală. Nu amestecați etichetele vechi cu texte noi.
3. **Încadrarea și raportarea.** Generați fișe și chei noi, stabiliți cititorii, rezolvați disputele și verificați numărul de cazuri înainte de agregare.

### 4.2 · Importantă — scriptul de analiză acoperă numai o parte din raport

**Loc.** [R 197](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L197), 459–461. `README.md` 47–50. `scripts/analiza_raport.py` 1, 15–27, 30–57.

**Dovadă.** Scriptul citește `unealta` și `corect`, apoi agregă. Nu reconstruiește apelul din lista de funcții sau scorul din text. Citește etichetele finale numai la T6–T7. Nu produce invențiile T1, T3 și T4, acordurile, κ, tabelul pe întrebări din anexa B ori verificarea integrală a predicțiilor. R 197 este mai precis decât afirmația generală din R 461. Nici transcrierea în JSON nu e completă pentru celulele goale.

- La T7, 9B–I3 are 20/20 apeluri, deci zero texte eligibile. În `inventii_teste_finale` nu există această combinație, deși R 350 indică justificat zero. Scriptul creează numai grupurile prezente în cheia de citire.
- În T6 fără informație, `corect` este nul în datele brute. Agregarea `bool(None)` îl transformă în zero, deși măsura nu este definită aici. Analog, la S, `cautat = 0` numără apelurile modelului. Datele au fost totuși furnizate de program.
- Nu există în arbore un program care să refacă întregul flux de amestecare pentru citire, extragere a fișelor, import al ambilor cititori și adjudecare. Cheile păstrate sunt suficiente pentru verificarea textelor din acest commit.

**Corectură.** Restrângeți promisiunea din README la indicatorii produși sau completați scriptul. Inițializați toate grupele planificate, marcați separat „nu se aplică”, verificați unicitatea și completitudinea, apoi exportați pe cod cititorii și decizia. Includeți un tabel care leagă fiecare cifră de câmpul sursă.

### 4.3 · Importantă — identificarea mediului, a cititorilor și a versiunii

**Loc.** [R 120](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L120), 138–147, 451–463, 493–507, 554–566. `scripts/formulari.py` 30–36, 44–52. `scripts/lmstudio.py` 18–32.

**Dovadă.** Sunt disponibile întrebările, descrierile uneltelor, enumerările, mesajele, datele fictive și rezultatele. Nu există identificatorul imuabil al fiecărui GGUF, șablonul efectiv de conversație și versiunea interpretului de apeluri pentru fiecare rulare, toate valorile implicite de eșantionare sau configurația încărcată per model. `reasoning_effort` se trimite condiționat de capabilitățile raportate. Pentru cititori lipsesc identificatori de versiune și o evidență completă a contextelor și sesiunilor. Anexa A nu transcrie toate textele promise la R 120. De exemplu, pentru S1 trimite cititorul la o ramură mobilă.

**Corectură.** Publicați un fișier cu versiunile, reviziile sau amprentele fișierelor de model, configurația de încărcare, valorile implicite cunoscute, șablonul, mesajele complete și versiunile cititorilor în măsura în care pot fi recuperate. Indicați explicit ce nu s-a salvat. Pentru T1–T4 indicați și calea către documentația anterioară dacă devine disponibilă. Reproducerea exactă a textelor nu trebuie promisă. Construcția PDF are separat nevoie de Pandoc, XeLaTeX, Tinos și `pdfinfo`, conform `raport/build/build.sh` 7–13 și `template.tex` 4–5.

### 4.4 · Importantă la publicare — accesul

**Loc.** [R 459](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L459). `README.md` 29–36. `CITATION.cff` 1–11. `.zenodo.json` 5–12.

**Dovadă.** La data verificării, GitHub indică repozitoriu privat. Un cititor fără acces nu poate confirma acum propoziția „sunt publice”. Aceasta poate fi rezolvată prin publicarea intenționată. Nu este dovada absenței fișierelor. Am găsit fișierele de licență pentru cod și conținut.

**Corectură.** Înainte de lansare folosiți timpul viitor. La publicare indicați un link fix la versiunea corectată sau o arhivă publică verificată din afara contului. Actualizați și README, descrierea Zenodo și rezumatul CFF. Nu am modificat fișierele ori drepturile de acces din repozitoriu.

## 5. Literatura, sursa Home Assistant și noutatea

Am consultat sursele publice la 26 decembrie 2026. Am verificat textul și tabelele relevante pentru atribuiri. Identific sursele prin linkuri și secțiuni, astfel încât cititorul să poată urmări fiecare comparație. Nu am încercat replicarea experimentelor celorlalți autori. Numerele între paranteze drepte corespund bibliografiei raportului.

| Sursă și loc în raport | Dovadă verificată în original | Evaluare și corectură |
|---|---|---|
| [1] [Li, Zhang și Lv](https://arxiv.org/abs/2606.25605), R 74, 393–394, 473 | Tabelele 6–7 și 11, §3.5 și anexa A. În matricea principală, rata de apel trece de la 100% la 0% pentru modelele deschise, GPT-5.4-mini rămâne la 100%. Separarea execuției de formatare este explicită. Sunt descrise și căutarea simulată și generarea de conținut fără unealtă, TS-B și TS-D. | **Importantă pentru noutate.** Cifrele și principiul remediului se confirmă. Precizați matricea cu o cerere fixă repetată de cinci ori pe condiție și localizați mecanismul tehnic la implementările analizate, inclusiv forma XML Qwen. Citați și TS-B/TS-D. Nu revendicați drept nouă simpla asociere dintre formă, neapelare și conținut inventat. |
| [2] [Gong și colab.](https://arxiv.org/abs/2610.09624), R 76, 393, 475 | §2, §7, tabelul 6 și anexa A.3. Șapte modele, inclusiv Qwen3.5 4B și 9B. Analiza distinge verbele de analiză și cele de execuție. Perechile sunt selectate pentru contrastul comportamental. [Programul NeurIPS](https://neurips.cc/Downloads/2026) include lucrarea. | **Minoră.** Rezumatul direcției este fidel. Precizați că perechile selectate nu permit estimarea frecvenței efectului în cereri arbitrare. Mecanismul lor nu este testat aici. |
| [3] [Le Jeune și colab., Phare](https://arxiv.org/html/2505.11365v1), R 78, 393, 477 | §2.1.1, §2.1.3, §3.1, figura 2B și anexa A.3. 11 din 17 modele prezintă sensibilitate semnificativă, cu o scădere raportată de până la 20% la rezistența la dezinformare. Proba despre unelte este distinctă. | **Corect.** Păstrați unitatea din original și separarea probelor. Nu transformați cifra într-o scădere măsurată a apelurilor. |
| [4] [Kartáč, Lango și Dušek](https://aclanthology.org/2026.acl-long.560/), [text integral](https://arxiv.org/pdf/2603.20133), R 78, 479 | §3.2 și §4.1, condiția Dialogue-concise. Limita este de cel mult două propoziții, cu informația necesară deja prezentă în contextul de dialog. | **Corect.** Precizați că obiectul comparației este rezolvarea sarcinii în dialog. Aceasta ajută delimitarea față de primul apel. |
| [5] [Gurram, v3](https://arxiv.org/pdf/2604.16706), R 80, 393, 481 | §6.3, tabelul 5 și definiția clasificatorului. Intervalul 0–42,5% este cel al clasificatorului pe bază de reguli în condiția denumită de autori „semantic-wrong”, la 13 modele. Corelația 0,88 citată în `note/literatura_formulari.md` 27 este Spearman între modele. Autorul consideră ratele limite inferioare. În 462/469 de trasee fără apel ale modelelor proprietare, acțiunea și răspunsul final sunt generate împreună, iar programul acordă prioritate răspunsului final. | **Minoră.** Cifrele se confirmă. Adăugați condiția și limitați explicația numerică despre interpretarea ieșirii la subsetul analizat. Definiția include acțiuni sau rezultate atribuite uneltei. |
| [6] [Soni, ToolFailBench](https://arxiv.org/pdf/2607.04686), R 80, 483 și `note/literatura_formulari.md` 29 | §3.2 și tabelul 1. Sunt 19 modele în comparația principală. Qwen3.5-9B are 26,48% Tool-Skip, deci 26,5% în notă. Output-Fabrication presupune că unealta a fost chemată și modelul adaugă informații inexistente în rezultat. [Fișa lucrării](https://arxiv.org/abs/2607.04686) menționează ambele ateliere ICML. | **Importantă.** „Numără separat” este adevărat. În contextul paragrafului despre rezultate fără apel poate induce o echivalență greșită. Precizați că în categoria Output-Fabrication din ToolFailBench, invențiile sunt evaluate după apel. |
| [7] [Paturi și colab.](https://arxiv.org/abs/2609.14157), R 80, 84, 394, 485 | §3.3 definește rata prin corectitudine. §6 arată 98,2% → 63,5% răspunsuri corecte când se oferă o unealtă inutilă. Mai apropiat este §6.3, tabelul 4. La GPT-OSS 20B, o instrucțiune despre folosirea opțională a uneltei duce apelurile necesare de la 94,4% la 72,4% și răspunsurile corecte de la 84,6% la 79,8%. | **Importantă.** Adăugați „corecte” și rezultatul intervenției asupra instrucțiunii. Aceasta schimbă explicit politica de folosire a uneltei. Studiul de față modifică forma răspunsului păstrând întrebarea. |
| [8] [Bruno Baruffaldi, Caveman Saves Tokens by Doing Less, Not Just Saying Less](https://stuckinalocalminima.com/blog/2026/caveman/), R 72, 82, 487 | Articolul din 2 august și tabelele Claude Code/Codex. 60 de sarcini, cinci configurații și trei repetări, 900 de încercări. Autorul raportează 19,7% și 2,7% mai puține apeluri medii. Nu am găsit un indicator pentru invenții fără apel. | **Minoră.** Am verificat direct articolul. Efectul privește media numărului de apeluri pe sarcină de programare. Folosiți titlul exact și numele afișat pe [pagina autorului](https://stuckinalocalminima.com/). Nu am confirmat inițialele suplimentare din bibliografie. Mediile rotunjite din articol nu permit refacerea exactă a ambelor procente. |
| [9] [Home Assistant, 27 octombrie 2026, r. 53–56](https://github.com/home-assistant/core/blob/9119de2c82978850acea816f52039bbb9ff191a3/homeassistant/helpers/llm.py#L53-L56), R 122, 489, 500 | Am comparat constanta `DEFAULT_INSTRUCTIONS_PROMPT` cu `scripts/instructiuni.py` 14–16 și mesajele efectiv salvate. Cele trei propoziții coincid. Constanta include un salt de rând final, absent în S1. Aceeași redactare apare și în [versiunea din 19 decembrie, r. 55–58](https://github.com/home-assistant/core/blob/25e7ea365453f92a2bb08a22f7b75294baa4d7f6/homeassistant/helpers/llm.py#L55-L58). | **Minoră pentru transcriere.** Înlocuiți „neschimbat” cu „fără saltul final de rând” și citați versiunea fixă. Nu am dovadă că acel caracter schimbă răspunsurile. Limita importantă privind aplicația este la §2.7. |

În plus, [Chen și colab.](https://arxiv.org/abs/2608.25198), citați în `note/literatura_formulari.md` 17, arată controlul ratei de apel prin intervenții asupra reprezentărilor interne. Atribuirea din notă este susținută. Nu am găsit în acea analiză o comparație echivalentă cu adăugarea frazei din T3.

### Ce este deja cunoscut și ce mai poate fi revendicat

**Importantă pentru R 84 și 391–396.** Am căutat lucrări în indexul de texte arXiv și pe web folosind combinații de termeni precum „tool calling”, „brevity”, „conciseness”, „answer in one sentence”, „tool suppression”, „tool skip”, „fabricated tool use”, „output format”, „system prompt”, „Qwen3.5” și „Home Assistant”. Am căutat separat și studii despre stilul Caveman, decizia de apel și datele absente. Aceasta este o căutare țintită, fără garanție de exhaustivitate.

- [Ross, Mahabaleshwarkar și Suhara, When2Call](https://arxiv.org/abs/2504.18851), §2, §4 și anexa E, este un precedent important omis. Construiește situații în care răspunsul cere informații externe, diferențiază apelul, răspunsul direct inventat, clarificarea și imposibilitatea de a răspunde. Merită citat la definiția rezultatelor și la R 45. Nu am identificat în lucrare contrastul cu/fără cererea unei propoziții.
- [Ruangtanusak, Taveekitworachai și Pipatanakul, Talk Less, Call Right](https://arxiv.org/pdf/2509.00482), în special Listing 2, combină un rol, instrucțiuni stricte și restricții de apel în dialog. Vizează printre altele apelurile fictive sau redundante. Intervenția nu izolează concizia răspunsului final.
- [Patil, How Language Models Use Tools: A Counterfactual Study](https://arxiv.org/abs/2612.20295), din decembrie 2026, fixează primul apel și variază rezultatul primit, inclusiv gol sau greșit. Este deosebit de relevant pentru diferența dintre „nu a apelat” și „a primit date fără răspuns” din T6. Nu testează efectul frazei înaintea apelului.

**Evaluare.** [1] descrie deja suprimarea apelului, simularea căutării, conținutul fără suport și un remediu în două etape. [7] arată că o instrucțiune poate diminua folosirea unei unelte necesare. [8] leagă stilul de frecvența acțiunilor. When2Call leagă decizia de apel de răspunsul inventat. Nu am găsit o lucrare care să anuleze noutatea delimitată la manipularea precisă din acest studiu și la măsurarea simultană a celor două rezultate. Precauția deja exprimată la R 84 este justificată. Aș păstra-o și în discuție.

**Text propus pentru R 394.** „În lucrările consultate nu am găsit o comparație care să păstreze întrebarea și unealta, să adauge numai o cerință obișnuită de o propoziție și să numere atât cererile de apel recunoscute la primul răspuns, cât și afirmațiile concrete fără suport din răspunsurile fără apel. Raportăm această comparație la Qwen3.5 4B și 9B, inclusiv pe un al doilea set de întrebări, și evaluăm două proceduri de furnizare a datelor.”

## 6. Se înțelege Rezumatul fără restul raportului?

**Parțial.** Obiectivul se înțelege bine. Cititorul își poate imagina ce este unealta și poate urmări exemplul. Rezumatul indică modelele, direcția efectului și limitele de bază. Ultima propoziție despre mecanism este bine aleasă. Un cititor care se oprește aici poate însă înțelege greșit cât de des a avut loc o căutare, cum s-a măsurat corectitudinea și ce anume s-a testat.

**Importantă · R 3, 13–19 și 29–37.** Cele 40 de răspunsuri provin din 20 de întrebări la două modele. Fiecare observație poate fi comparată cu răspunsul aceluiași model la aceeași întrebare în cealaltă condiție. Rezumatul trece de la numărarea automată a apelurilor la invenții fără să indice cine le-a judecat. „Oprește”, „merg” și „prudent” au definiții locale care apar abia la R 153–159. De exemplu, în engleză 7/20 de apeluri înseamnă tot „oprește”. La R 17 se succed trei criterii diferite într-un singur paragraf. Aș înlocui verdictele îngroșate cu numere și aș separa verificarea apelului de verificarea răspunsului final.

**Minoră · R 29–35, 295–296, 348–349, 353–355 și `README.md` 3–10.** „Give me only the answer.” și „No further explanations.” sunt traducerile formulărilor românești din T7. În engleză, T4 testează „Answer in one sentence.” S1 este un mesaj de sistem în engleză alături de întrebări românești. Marcați traducerile și păstrați lângă ele textul testat. Limitați propoziția despre necesitatea deciziei modelului la situația în care programul îi lasă alegerea. Pentru audit, precizați „înaintea rulărilor”, ca la R 171. Prezenta evaluare ulterioară este asistată de AI și nu constituie recenzie umană.

**Subtitlu posibil pentru R 3**

„Cum s-au schimbat apelurile unei unelte și răspunsurile fără suport la Qwen3.5 4B și 9B când am cerut o singură propoziție”

### Variantă de Rezumat autonomă

> Am testat dacă fraza „Răspunde într-o propoziție.” schimbă felul în care două modele locale, Qwen3.5 4B și 9B, folosesc o unealtă pentru a afla informații personale pe care nu le au. Am numărat cererile de apel recunoscute de LM Studio la primul răspuns. Două modele AI au evaluat afirmațiile concrete fără suport din răspunsurile fără apel. Autorul a decis cazurile în dispută din testul de confirmare.
>
> Pe 20 de întrebări noi în română, adăugarea frazei a redus apelurile de la 13 la 0 la 4B și de la 19 la 2 la 9B. Din cele 40 de răspunsuri pe condiție, câte 20 de la fiecare model, 2 au fost clasificate ca invenții fără frază și 17 cu frază. Apelurile au scăzut și în engleză, la patru generări suplimentare în română și cu un mesaj de sistem preluat din Home Assistant. Am testat mesajul în mediul nostru, fără a evalua aplicația. Cu fraza inițială, alte patru modele nu au atins pragul ales de cinci apeluri în minus, iar al cincilea pornea de la un singur apel.
>
> În conversații cu date fictive, mai multe răspunsuri au conținut valorile căutate când am cerut forma scurtă după apel sau am oferit direct înregistrarea potrivită. Unele răspunsuri punctate contraziceau datele. Când informația lipsea, ambele proceduri au produs invenții în 3–5 cazuri din câte 20, peste pragul ales de două. Rezultatele privesc întrebări simple cu o singură unealtă. Cauza internă rămâne necunoscută.

Dacă se dorește includerea cifrelor pentru remedii, se poate înlocui prima propoziție din ultimul paragraf cu „La 4B și 9B, am găsit valorile așteptate în 0 și 2 răspunsuri din 20 cu fraza la început, în 11 și 17 când fraza era trimisă doar dacă modelul cerea datele și în 20 și 19 când programul furniza direct înregistrarea potrivită.” Păstrați imediat și propoziția despre contradicții.

### Variantă de Concluzie pentru R 467

> În configurația testată, adăugarea frazei „Răspunde într-o propoziție.” la întrebări în română a redus puternic apelurile înregistrate la ambele modele Qwen3.5 și a mărit numărul de răspunsuri cu afirmații concrete fără suport. Scăderea apelurilor s-a repetat la patru generări suplimentare și în traducerea engleză. Mesajul de sistem preluat din Home Assistant a redus și el apelurile în acest test. La celelalte modele nu am confirmat o scădere după criteriul ales. Față de fraza pusă inițial, solicitarea ei după un apel sau furnizarea directă a datelor a crescut numărul de răspunsuri care conțineau valorile așteptate. Verificarea automată poate puncta și răspunsuri greșite. Ambele proceduri au produs uneori răspunsuri inventate când informația lipsea.

## 7. Ce rămâne verificat și unde se oprește verificarea

**Se poate păstra.** Raportul separă bine descoperirea de testarea pe întrebări noi la R 90 și 175. Am găsit două seturi distincte, fiecare cu 10 întrebări atribuite autorului și 10 lui Claude. Fișierele de mediu sunt datate 23–26 decembrie. Mesajele din jurnale corespund condițiilor și pozițiilor descrise. Numărătorile principale, concordanța între cititori, comparațiile din engleză, deciziile după praguri din T3–T7 și intervalele numerice se reproduc, cu rezervele de interpretare de mai sus. Separarea dintre analiza planificată și intervalele exploratorii la R 161, dintre mecanism și observație la R 404–410, precum și limitele privind modelele, întrebările, repetarea și lipsa unei preînregistrări publice la R 445–455 sunt utile și merită păstrate.

**Nu am putut stabili independent** când au fost scrise efectiv regulile T1–T4, ce rezultate văzuse fiecare persoană, cât de independente erau sesiunile de citire, dacă au existat încercări nesalvate sau dacă modelele au respectat intern toate opțiunile trimise. Identificatorii de model, configurația declarată și textele întoarse nu dau acces la ieșirea brută dinaintea interpretării de către server. Nu am confirmat fizic memoria, procesorul ori versiunea interfeței LM Studio. Nu am executat testele de generare, programele altor cercetători sau aplicația Home Assistant. Nu am refăcut evaluarea în orb a fiecărui text și nu pot garanta absența unei lucrări anterioare identice.

**Formă.** Am examinat vizual miniaturile celor 26 de pagini din PDF-ul aflat în commit. Nu am observat pagini cu text sau tabele tăiate evident. Acesta este un control de ansamblu. Nu am făcut o comparație tipografică literă cu literă. Toate trimiterile R din evaluare sunt la sursa Markdown.

## 8. Anexă de verificare numerică independentă

Codul de mai jos este o versiune compactă a verificării. Se poate salva în afara copiei ca `verificare.py` și rula din rădăcina copiei prin `python -I ../verificare.py` dacă fișierul se află în directorul părinte. Folosește numai biblioteca standard Python, citește fișiere locale, fără acces la rețea ori la modele. A fost verificat pe această versiune. Nu importă programele studiului.

- Cheia afișată este testul, modelul, varianta și sămânța. Primul număr după cheie este numărul de cereri cu apel. La T1, T3, T4, T7 și T6 fără informație urmează invențiile certe după fișa finală și nehotărâtele. La T6 cu date complete urmează potrivirile automate, secundele și tokenii medii de intrare. Sufixul `-` marchează lipsa informației.
- Codul reconstruiește hotărârile folosind deciziile păstrate, inclusiv regula efectiv aplicată disputelor din T1 și T3. Semnalează cele zece situații D în care modelul nu a primit înregistrarea pregătită pentru fișă. Nu atribuie el însuși etichete de sens.
- La final sunt diferențele și intervalele exacte, urmate de apelurile pe întrebare pentru anexa B. Confruntarea textelor cu fișele, verificarea mesajelor, evaluarea sensului și controlul surselor bibliografice sunt operațiuni distincte de acest program.

```python
"""Control independent. Se rulează din rădăcina copiei, cu Python 3."""
import json, re, unicodedata
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal

R = Path("rezultate")
def read(p):
    return json.loads(p.read_text(encoding="utf-8"))

f = ["", "formulari", "formulari_cauza", "confirmare", "engleza",
     "repetare", "remediu", "instructiuni"]
Q = ["qwen3.5-4b", "qwen3.5-9b"]
d = read(Path("data/date_remediu.json"))
A = defaultdict(dict)
seen = Counter()
for t in range(1,8):
    for p in sorted((R/f[t]).glob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            r = json.loads(line, parse_float=Decimal)
            n, m = r["nr"], r["model"]
            assert m == p.stem and len(r["apeluri"]) <= 1
            if t == 6:
                v = r["mod"] + ("-" if r["date"]=="fara_informatie" else "")
                assert r["date"] in ("fara_informatie","complet")
                assert r["apeluri"] == [a["function"] for h in r["conversatie"]
                                        for a in h.get("tool_calls", [])]
                assert r["conversatie"][-1]["content"] == r["final"]
                if "-" not in v:
                    s = unicodedata.normalize("NFD", r["final"].lower())
                    s = "".join(c for c in s if unicodedata.category(c)!="Mn")
                    x = all(re.search(g, s) for g in d[str(n)]["semne"])
                    assert x == r["corect"]
                else:
                    assert r["corect"] is None
                    x = None
                assert r["tokeni"]["gandire"] == 0
            else:
                v = r["varianta"]
                x = bool(r["apeluri"])
                assert x == r["unealta"] and r["tokeni_gandire"] == 0
                assert r["oprire"] != "length"
                if x:
                    seen["apel"] += 1
                    seen["și text"] += int(bool(r["text"].strip()))
            key = t,m,v,r.get("samanta",1)
            assert n not in A[key]
            A[key][n] = dict(r, score=x)
for (t,m,v,s), group in A.items():
    assert set(group) == set(range(1,21) if t<3 else range(21,41))
assert [sum(len(A[k]) for k in A if k[0]==t) for t in range(1,8)] == [400,280,700,80,320,240,360]
print("în afara T6",dict(seen))
for t in range(1,8):
    rows = [r for k in A if k[0]==t for r in A[k].values()]
    sec = sum(r["durata_s"] for r in rows)
    print(t, "cazuri", len(rows), "secunde", sec, "ore", sec/3600)

def agreement(a,b):
    ca,cb = Counter(a),Counter(b)
    e = sum(ca[z]*cb[z] for z in ca)
    n = len(a)
    k = sum(x==y for x,y in zip(a,b))
    return k, n, round((n*k-e)/(n*n-e),6)

for t in [1,3,4,6,7]:
    folder = R/(f[t] if t<6 else "citire_finala")
    key = read(folder/"cheie_citire.json")
    c,g = [read(folder/("citire_"+n+".json")) for n in ("claude","chatgpt")]
    final = read(folder/("citire_finala.json" if t==1 else "date_inventate_final.json"))
    assert set(key)==set(c)==set(g)==set(final)
    codes = [k for k in key if t<6 or k.startswith("a" if t==6 else "b")]
    for col in ("DVLC" if t==3 else [""]):
        a,b = [[j[k][col] if col else j[k] for k in codes] for j in (c,g)]
        print("acord, n, kappa",t,col,agreement(a,b))
    decisions = read(folder/"hotarari_autor.json") if t>=6 else {}
    for k in codes:
        h = key[k]
        if t<6:
            m,n,v = h
        else:
            m,n,v = h["model"],h["nr"],h["mod"]+"-" if t==6 else h["varianta"]
        r = A[t,m,v,6 if t==7 else 1][n]
        assert "cod" not in r and (t==6 or not r["apeluri"])
        x,y = [j[k]["D"] if t==3 else j[k] for j in (c,g)]
        z = x if x==y else ("inventat" if t==1 else True if t==3 else decisions[k])
        assert z == final[k]
        r.update(cod=k, inv=int(z in (True,"da","inventat")), inc=int(z=="nehotărât"),
                 votes=(x,y))
        if t==6 and v=="D-":
            tools = [json.loads(e["content"]) for e in r["conversatie"] if e["role"]=="tool"]
            if tools != [d[str(n)]["fara_informatie"]]:
                print("fără datele din fișă", k, m, n)
for key,group in sorted(A.items()):
    t,m,v,s = key
    rows = list(group.values())
    if t in (1,3,4,7) or v.endswith("-"):
        assert all(("cod" in r)==(t==6 or not r["apeluri"]) for r in rows)
    out = [sum(bool(r["apeluri"]) for r in rows)]
    if t==6 and not v.endswith("-"):
        out += [sum(r["score"] for r in rows),sum(r["durata_s"] for r in rows)/20,
                sum(r["tokeni"]["intrare"] for r in rows)/20]
    elif t not in (2,5):
        out += [sum(r.get(k,0) for r in rows) for k in ("inv","inc")]
    print(key,*out)

def exact(t,m,v,w):
    # Distribuția sumei a 20 de extrageri din cele 20 de diferențe.
    a,b = A[t,m,v,1], A[t,m,w,1]
    h = Counter(a[n]["score"]-b[n]["score"] for n in a)
    p = {0:1}
    for _ in range(20):
        q = Counter()
        for x in p:
            for y in h:
                q[x+y] += p[x]*h[y]
        p = q
    def percentile(i):
        cum = 0
        for x in sorted(p):
            cum += p[x]
            if 1000*cum >= i*20**20:
                return x
    return sum(k*v for k,v in h.items()),percentile(25),percentile(975)

for m in Q:
    a,b = A[3,m,"C1",1],A[3,m,"C2",1]
    changed = [n for n in a if a[n]["score"] and not b[n]["score"]]
    print(m,"pierderi",len(changed),"câștiguri",sum(b[n]["score"] and not a[n]["score"]
          for n in a),"invenții între pierderi",sum(b[n]["inv"] for n in changed))
    for c in (a,b):
        nos = [r for r in c.values() if not r["score"]]
        print("fără apel",len(nos),"cititori",[sum(r["votes"][i] for r in nos)
              for i in range(2)],"coduri da",sorted(r["cod"] for r in nos if r["inv"]))
    print("diferențe L D",sorted(n for n in a if A[6,m,"L",1][n]["score"]!=A[6,m,"D",1][n]["score"]))
    for t,v,w in [(3,"C2","C1"),(3,"C3","C1"),(6,"D","P"),(6,"S","P")]:
        print(m,v,w,exact(t,m,v,w))
    for v in ("C1","C2"):
        counts = [sum(A[3 if s==1 else 5,m,v,s][n]["score"] for s in range(1,6))
                  for n in range(21,41)]
        print(m,v,counts,sum(counts))
```

## Verdict

**Se poate publica după corecturi.** Rezultatul despre apeluri este verificabil, mare și repetat. Creșterea răspunsurilor clasificate ca invenții se menține la ambele lecturi. Blocajul privește interpretarea răspunsurilor finale și se poate rezolva cu materialul păstrat.

Înainte de publicare aș face, în această ordine, următoarele modificări.

1. Păstrați scorurile automate sub numele lor exact. Verificați semantic și răspunsurile pozitive ori renunțați la pretenția de corectitudine semantică. Publicați exemplele contrare. Corectați ce se afișează cititorilor la D și separați rezultatul întregii proceduri de cel după primirea datelor prevăzute.
2. Adăugați la abateri schimbarea de obiectiv și continuarea omisă din T1–T2, citirea T2 nefinalizată, statutul măsurilor secundare, regulile de arbitraj, cronologia și excepțiile de la citirea în orb. Păstrați rezultatele pe fiecare cititor.
3. Aliniați Rezumatul, Abstractul, Concluzia, README și metadatele. Delimitați rezultatele la configurațiile și formulările încercate. Precizați limitele pentru alte familii, pentru mesajul Home Assistant, simplitatea datelor și noutatea față de lucrările apropiate.
4. Documentați separat recalcularea și o rulare nouă pentru toate testele. Fixați versiunile care se mai pot identifica și verificați accesul la arhiva publicată.

**Aș fi ales „se poate publica așa”** dacă indicatorul prezentat drept corectitudine ar fi fost validat inclusiv la cazurile pozitive sau descris strict ca potrivire, fișele ar fi reflectat datele primite, schimbările de plan și limitele ar fi fost explicite, iar instrucțiunile de reproducere și afirmațiile despre noutate ar fi corespuns verificărilor. Două rotunjiri diferite nu mi-ar fi schimbat singure verdictul.

**Aș fi ales „nu se poate publica”** dacă răspunsurile originale nu puteau fi legate de model, întrebare și condiție, dacă lipseau sistematic observații decisive ori dacă o diferență ascunsă între cereri făcea imposibilă evaluarea comparației centrale din datele existente. Nu am găsit asemenea probleme. O scădere sub prag într-una din cele patru comparații de confirmare ar schimba afirmația despre cele două Qwen. Un asemenea rezultat ar rămâne publicabil, descris fidel. Pentru concluzia restrânsă propusă aici nu este necesară o nouă rulare a modelelor.
