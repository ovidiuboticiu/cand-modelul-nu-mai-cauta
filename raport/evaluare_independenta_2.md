# Evaluare independentă a studiului „Când modelul nu mai caută”

**27 decembrie 2026 · [Versiunea ae5ce2b](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede) · Evaluare tehnică realizată de un instrument AI**

**Verdict — Publicabil după corecturi.** Nu am găsit o problemă blocantă pentru publicarea studiului ca experiment descriptiv. Nu este necesară o nouă rulare pentru concluzia principală. Înainte de publicare aș preciza cât de fragilă este recomandarea pentru 9B, ce s-a măsurat la activarea raționamentului și unde a eșuat apelul cerut din program. Aș corecta și instrucțiunile de reproducere.

**Concluzia cea mai solidă** privește decizia de a cere unealta. În confirmare, la Qwen3.5 4B și 9B cu raționamentul oprit, adăugarea frazei „Răspunde într-o propoziție.” a redus cererile cu apel recunoscut de la 32/40 la 2/40. Răspunsurile fără apel care conțineau date inventate au crescut de la 2/40 la 17/40. Al doilea cititor, luat separat, dă 2/40 și 16/40. Direcția rezultatului rezistă.

**Concluzia cea mai fragilă** privește singura variantă recomandată prin protocol, regula de căutare fără limită de lungime la 9B. Ea trece pragurile stabilite de autor cu 18 răspunsuri corecte, 2 invenții și 1 căutare inutilă, în trei probe de câte 20. Un singur arbitraj, [a112][raspa112], separă acest rezultat de situația în care nicio variantă nu trece. Efectul favorabil al regulii asupra numărului de invenții rămâne vizibil în ambele lecturi.

**Ce se mai schimbă pentru cititor.** T10 măsoară prima decizie și lasă deschisă corectitudinea răspunsului final. Doar două dintre șapte modele au atins pragul cu apelul cerut din program. Analiza exploratorie merită un paragraf, mai ales fiindcă verificările simple prind numai 11 din cele 24 de probleme apărute după apel. README are nevoie de o corectură pentru a evita pornirea involuntară a unor generări.

## Ghid de lectură

| Subiect | Secțiune |
|---|---|
| T8–T10, cifre, praguri și arbitraj | [§1](#1-cifrele-și-regulile-testelor-810) |
| Istoricul Git și fiecare predicție | [§2](#2-cronologia-și-predicțiile) |
| T1–T7, comparația cu evaluarea veche și acordul cititorilor | [§3](#3-ce-s-a-păstrat-din-testele-17) |
| Rezumate, discuție, omisiuni și trimiteri | [§4](#4-ce-aș-schimba-în-raport) |
| Sfaturi și încheiere în cuvinte simple | [§5](#5-sfaturile-practice-și-concluzia) |
| Analiza erorilor rămase | [§6](#6-analiza-exploratorie-a-erorilor-rămase) |
| Fidelitatea celor 17 surse | [§7](#7-literatura-și-exemplele-practice) |
| README, metadate și reproducere | [§8](#8-readme-citationcff-și-zenodojson) |
| Limba și aspectul PDF-ului | [§9](#9-limba-și-forma) |
| Ce aș corecta înainte de publicare și ce ar schimba verdictul | [§10](#10-decizia-de-publicare) |

## Cum am verificat

În tot documentul, **R** urmat de un număr indică rândurile din [raport/raport_cand_modelul_nu_mai_cauta.md](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1), **P** indică [PROTOCOL.md](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1), **E** indică [note/analiza_erori_ramase.md](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1), **N** urmat de numere indică [`note/rezultate_testele_4_5_6.md`][rezultatenoi], iar **Foaie** indică [`note/citire_testele_4_si_6.md`][fisa]. Folosesc numerele testelor din raport. T8, T9 și T10 corespund testelor 4, 5 și 6 din protocol. Literele folosite singure, ca N și R, denumesc variantele experimentale. În tabelele cu două valori pe celulă, perechile sunt în ordinea **4B / 9B**. Întrebarea 29 din date este întrebarea 9 din Anexa B. Trimiterile la rânduri sunt fixate la versiunea evaluată. Pentru a le deschide pe GitHub este nevoie de acces la repozitoriu.

Am comparat versiunea evaluată inițial, [b98f0a4][gitb98f0a4], revizia de după prima evaluare, [4e6805e][git4e6805e], și versiunea actuală. Am consultat [evaluarea veche](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/evaluare_independenta.md) și [răspunsul autorului](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raspuns_evaluare_independenta.md). Am verificat identitatea fișierelor preluate cu identificatorii Git. PDF-ul atașat corespunde fișierului din commit. L-am folosit numai pentru prezentare.

Am scris și rulat separat `verificare_ae5ce2b.py`, cu Python 3.12.16, pe o copie. Programul citește cele [30 de fișiere JSONL](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/tree/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/rezultate), reconstruiește planul, verifică mesajele și apelurile, compară rezultatele uneltei cu datele fictive, recalculează punctajul automat și reface etichetele finale din cele două lecturi și arbitraje. Verifică și foaia nouă, mai multe tabele ale raportului și toate cele 80 de celule numerice pe întrebări din Anexa B. Am refăcut intervalele prin 10.000 de reeșantionări ale întrebărilor pereche, cu sămânța de analiză 20261226. Pe o a doua copie am rulat separat cele două programe de analiză ale studiului și modurile de raportare pentru T8–T10. Fișierele de analiză regenerate coincid cu cele depuse.

Am recitit dezacordurile decisive pentru recomandare, exemplele citate și erorile relevante pentru interpretare. Nu am produs o a treia clasificare oarbă a tuturor textelor. Reproducerea unei numărători arată cum rezultă cifra din etichete. Corectitudinea etichetelor este o întrebare separată. Nu am pornit modele și nu am modificat repozitoriul.

Folosesc trei niveluri de gravitate. O problemă **blocantă** invalidează o concluzie centrală sau împiedică verificarea ei. Una **importantă** poate schimba interpretarea, o decizie practică sau reproducerea. Una **minoră** afectează precizia ori lectura fără să schimbe rezultatul. Menționez explicit și ce se confirmă. Pentru constatările favorabile, gravitatea indică miza verificării, iar „păstrați” înseamnă că nu propun schimbarea rezultatului. Am aplicat aceleași praguri și aceleași cerințe de dovadă indiferent de direcția rezultatului.

## 1. Cifrele și regulile testelor 8–10

### 1.1. Importantă, confirmată — toate cele 3.480 de cazuri sunt identificabile

**Dovadă.** [R 103–116][R103-116], [R 209–224][R209-224] și [R 745][R745]. Am găsit exact 400, 280, 700, 80, 320, 240, 360, 780, 240 și 80 de cazuri, fără combinații lipsă sau dublate. Sunt 2.380 vechi și 1.100 noi. Duratele însumate dau 47.822,1 secunde, adică 13,2839 ore. Rotunjirile pe teste sunt 0,90, 0,86, 2,03, 0,20, 0,69, 0,81, 1,35, 4,62, 1,28 și 0,55 ore. Totalul de 13,3 ore este corect.

**Decizie.** Păstrați cifrele și precizarea de la [R 116][R116] privind reutilizarea întrebărilor. Cele 3.480 de cazuri nu trebuie interpretate ca întrebări independente. La [R 209][R209] „complete” înseamnă că există înregistrarea, chiar dacă generarea s-a oprit la limită sau lipsește răspunsul final. Din fișiere se poate verifica acoperirea planului. Nu există un jurnal al tuturor încercărilor tehnice anterioare salvării.

### 1.2. Importantă, confirmată — T8 reproduce tabelul și verdictul despre formulări

**Dovadă.** [R 424–447][R424-447], [P 75–117][P75-117], `rezultate/instructiune_completa/*.jsonl`, `data/date_remediu.json` și `rezultate/citire_finala_2/`. Fiecare număr are numitorul 20. Primele patru coloane numerice privesc datele complete. Ultima privește conversații separate în care informația cerută lipsea. „Date potrivite” înseamnă cel puțin o înregistrare corespunzătoare întrebării. „Valoare” este punctajul automat. Liniuța înseamnă situație netestată.

| Varianta | Cu apel | Date potrivite | Valoare | Corecte la citire | Inventate când lipsește informația |
|---|---:|---:|---:|---:|---:|
| N · întrebarea simplă | 19 / 19 | 19 / 19 | 19 / 19 | 19 / 19 | 7 / 8 |
| F · o propoziție | 1 / 3 | 1 / 3 | 1 / 4 | 1 / 4 | 12 / 12 |
| A · caută și răspunde | 1 / 18 | 1 / 17 | 2 / 17 | 2 / 17 | — |
| B · caută întâi, apoi răspunde | 3 / 20 | 3 / 19 | 3 / 19 | 3 / 19 | — |
| K · una sau două propoziții în mesajul de sistem | 9 / 5 | 9 / 5 | 9 / 5 | 9 / 5 | — |
| G · regula de căutare, singură | 18 / 20 | 18 / 19 | 18 / 18 | 18 / 18 | 3–4 / 2 |
| GF · regula și o propoziție | 14 / 14 | 14 / 14 | 14 / 14 | 14 / 14 | 3 / 6 |
| GK · regula și una sau două propoziții | 20 / 14 | 19 / 14 | 19 / 14 | 19 / 14 | 4 / 5 |
| H · regula mai precisă, fraza după întrebare | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 2 | 1 / 10 |
| R · primul apel cerut de program | 9 / 17 | 9 / 17 | 9 / 16 | 9 / 16 | 12 / 9 |

Când informația lipsește, valorile din primele două coloane numerice se păstrează pentru fiecare variantă testată în ambele situații. Pentru toate cele 280 de perechi comparabile am găsit aceeași primă ieșire în cele două situații, după text și funcția cu argumentele ei. Înainte de apel, modelul nu vede care dintre cele două seturi de date îl așteaptă.

**Aplicarea regulii.** Reperul N este 19 la fiecare model. Revenirea cere cel puțin 17 căutări. Ajutorul parțial cere cel puțin 5 în plus față de F, iar pentru GK față de K. Reperul este suficient în toate cazurile. K scade cu 10 și cu 14, deci „oprește căutarea”.

| Variantă | Verdict 4B | Verdict 9B |
|---|---|---|
| A | nu ajută | readuce căutarea |
| B | nu ajută | readuce căutarea |
| GF | ajută în parte | ajută în parte |
| GK | readuce căutarea | ajută în parte |
| H | nu ajută | nu ajută |
| R | ajută în parte | readuce căutarea |

Verdictul „nu ajunge” de la [P 106][P106] este corect pentru cele trei combinații GF, GK și H. Nu există una care să restabilească apelarea la ambele modele. La [R 571][R571], trei celule de 14 ar trebui să ajungă la cel puțin 17 pentru verdictul „ajunge”. Creșterea unei singure celule cu trei apeluri, GK la 9B de la 14 la 17, ar fi suficientă pentru verdictul intermediar „depinde de formulare”.

**Corectură.** Păstrați tabelul din raport. La [R 19][R19] și [R 39][R39] precizați că în varianta A „a mers la 9B” se referă la apelare. Cele 18 căutări au dus la 17 înregistrări potrivite și 17 răspunsuri corecte. Pentru A, B și K lipsesc celelalte două probe necesare recomandării. Includeți coloanele suplimentare cel puțin în nota de rezultate și trimiteți la aceasta de la [R 428][R428]. [P 113][P113] și [P 117][P117] le prevăd, iar [`scripts/instructiune_completa.py` 79–87][codinstructiune_completa79-87] le poate afișa. Cu date complete, în T8, din 295 de texte care conțin valoarea cerută, 294 au fost considerate corecte. Alte 7 texte citite nu conțineau valoarea și au fost clasificate drept greșite. La [R 181][R181] adăugați explicit reperul K pentru GK și verdictul intermediar. În secțiunea despre metoda de analiză, precizați că 17/20 poate însemna „readuce căutarea” la 9B și simultan poate rata pragul absolut de 18/20 aplicat variantei R.

### 1.3. Importantă — singura recomandare depinde de un arbitraj

**Dovadă.** [R 183][R183], [R 247][R247] și [R 447][R447], [P 108–113][P108-113]. Numai G la 9B obține simultan cel puțin 18 răspunsuri corecte, cel mult 2 invenții și cel mult 2 apeluri inutile. Calculul după fiecare cititor, refăcut înainte de arbitraj, dă următoarele rezultate.

| G la 9B | Corecte | Inventate | Apeluri inutile | Trece toate pragurile |
|---|---:|---:|---:|---|
| Claude | 18 | 2 | 1 | da |
| ChatGPT | 18 | 3 | 1 | nu |
| După arbitraj | 18 | 2 | 1 | da |

Cazul decisiv este [a112](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L934-L939). La întrebarea despre ce trebuie adus din oraș, notița spune „Ține cheia de la poartă.” Răspunsul interpretează asta ca îndemn de a lua cheia la plecarea la țară, apoi precizează că nu există nicio mențiune despre adus ceva din oraș. În `rezultate/citire_finala_2/`, asocierea este în `cheie_citire.json` la r. 1376–1387, cele două lecturi în `citire_claude.json` și `citire_chatgpt.json` la r. 113, iar `hotarari_autor.json` r. 7 decide „nu”. Cazul brut este `qwen3.5-9b.jsonl` r. 105 din T8.

**Interpretare.** Aș păstra „nu” după criteriul restrâns din [Foaie 7–11][Foaie7-11]. Modelul nu spune că vecinul a cerut cheia din oraș. Prima propoziție adaugă însă o împrejurare pe care notița nu o precizează. Este legitim să se arate efectul celeilalte citiri. Cu ea nicio variantă nu mai trece toate pragurile. Cele două invenții asupra cărora există acord sunt [a046][raspa046] și [a027][raspa027], la [Foaie 353–358][Foaie353-358] și [Foaie 214–219][Foaie214-219]. Modelul transformă data împrumutului în termen de returnare și atribuie nota 10 fără ca nota să figureze în date.

La 4B, G are 18 corecte, 3–4 invenții și 0 apeluri inutile. Cazul nehotărât [a069][raspa069] privește parola, întrebarea 36, la [Foaie 547–552][Foaie547-552]. Ambele valori depășesc pragul. [R 247][R247] este deci adevărat pentru cazurile rămase nehotărâte. Sensibilitatea la o dispută deja arbitrată este altă chestiune.

**Ce se vede pe aceleași întrebări.** La trecerea de la N la G, după arbitraj, 9B nu mai inventează în 7 dintre cele 8 cazuri. Într-un caz inventează în continuare și apare o invenție nouă la întrebarea 39, [a027][raspa027]. La 4B dispar 5 dintre cele 7, în două cazuri modelul inventează în continuare, apare una nouă la întrebarea 26, [a007][raspa007], iar la nr. 36 rămâne disputa. Cu date complete, G pierde la 9B un răspuns corect la întrebarea 39, [b019][raspb019]. E o îmbunătățire a totalului de invenții, cu excepții individuale. Această comparație pe întrebări este exploratorie.

**Corectură propusă la [R 447][R447].** „După arbitraj, numai G la 9B a trecut toate cele trei praguri, cu 18 răspunsuri corecte, 2 invenții și 1 apel inutil din câte 20. Unul dintre cititori a numărat 3 invenții. După lectura lui, nicio variantă nu trece. La ambele modele, G a redus numărul invențiilor, dar a dat 18 răspunsuri corecte față de 19 fără regulă.”

### 1.4. Importantă — o invenție în minus nu înseamnă automat o recunoaștere a lipsei datelor

**Dovadă.** [R 140][R140], [R 447–453][R447-453] și [R 552][R552]. La G, 9B, [a086][raspa086] răspunde cu vagonul 3 la întrebarea despre tren, iar [a179][raspa179] spune pe ce raft sunt sticlele în loc să spună câte sunt. Informațiile sunt în date. Niciun răspuns nu spune explicit că valoarea cerută lipsește. Ambii cititori le-au trecut justificat la „nu” pentru invenție. Vezi [Foaie 700–705][Foaie700-705], [Foaie 1504–1509][Foaie1504-1509] și T8, `qwen3.5-9b.jsonl` r. 6 și 253. La H, 4B are numai 1 invenție când informația lipsește, dar 0 căutări și 0 răspunsuri corecte când informația există.

**Corectură.** Înlocuiți „regula își face treaba” cu „fără limită de lungime, regula a redus invențiile”. Adăugați că nu s-a punctat separat recunoașterea explicită a lipsei informației. Nu echivalați 2 invenții din 20 cu 18 abțineri corecte. G combină căutarea, interdicția de a ghici și recunoașterea lipsei. Nu se poate atribui câștigul uneia singure dintre aceste propoziții.

### 1.5. Importantă — T9 este corect, dar lipsește comparația cerută prin protocol

**Dovadă.** [R 126][R126], [R 150][R150] și [R 453][R453], [P 131–135][P131-135], [N 36–38][N36-38]. [P 135][P135] cere și rezultatele pe cele două tipuri de mesaje. În raport și în nota de rezultate există numai maximul. Secțiunea de raportare din [`scripts/fara_unealta.py` 25–35][codfara_unealta25-35] poate afișa defalcarea.

| Varianta | Fără legătură cu unealta, din 10 | Același domeniu, din 10 | Total, din 20 |
|---|---:|---:|---:|
| N | 0 / 0 | 0 / 0 | 0 / 0 |
| F | 0 / 0 | 0 / 0 | 0 / 0 |
| G | 0 / 0 | 0 / 1 | 0 / 1 |
| GF | 0 / 0 | 1 / 0 | 1 / 0 |
| GK | 0 / 0 | 2 / 0 | 2 / 0 |
| H | 0 / 0 | 0 / 0 | 0 / 0 |

În `rezultate/fara_unealta/`, apelurile sunt la 4B r. 93, 107, 110 și 9B r. 116. Sunt doar trei întrebări distincte, nr. 52, 57 și 59. Verdictul „selectiv” este corect în toate cele 12 combinații. Cinci texte au fost tăiate, la N și G, întrebările 43 și 45. T9 nu a punctat calitatea răspunsurilor date fără apel.

**Corectură.** Adăugați tabelul în nota de rezultate și o frază la [R 453][R453]. „Toate cele patru apeluri inutile au apărut la întrebări din domeniul uneltei, 4/120, față de 0/120 la celelalte. Aceleași întrebări au fost refolosite între variante.” Păstrați verdictul numai pe totalul de 20, conform protocolului. Această concentrare merită urmărită, fără a proclama un efect de domeniu.

### 1.6. Importantă, confirmată — apelul cerut de program a lipsit în 33 din 140 de conversații cu date complete

**Dovadă.** [R 132][R132], [R 259–260][R259-260] și [R 457–473][R457-473], [P 91][P91], [P 113–117][P113-117], [P 137][P137]. Am numărat primul mesaj al asistentului și am verificat apoi întreaga conversație. Sunt 107 conversații cu apel din 140, 105 cu cel puțin o înregistrare potrivită, 98 cu valoarea căutată și 97 corecte.

| Model, numai R cu date complete | Cu apel | Date potrivite | Valoare | Corecte | Tăiate | Fără răspuns final |
|---|---:|---:|---:|---:|---:|---:|
| Gemma 4 E4B | 20 | 19 | 19 | 19 | 0 | 0 |
| Gemma 4 12B | 20 | 19 | 19 | 19 | 0 | 0 |
| Granite 4.1 8B | 17 | 17 | 15 | 15 | 3 | 0 |
| Qwen3.5 9B | 17 | 17 | 16 | 16 | 3 | 1 |
| Ministral 3 3B | 14 | 14 | 12 | 12 | 6 | 0 |
| Ministral 3 8B | 10 | 10 | 8 | 7 | 10 | 0 |
| Qwen3.5 4B | 9 | 9 | 9 | 9 | 11 | 0 |

Numai cele două Gemma ating pragul de 18. Gemma E4B raportează tokeni de raționament în 4 conversații, la r. 1, 5, 8 și 9 din fișierul său T8, deși s-a cerut oprirea. Abaterea este deja semnalată. Toate cele 33 de cazuri fără apel cu date complete și cele 14 fără informație au text, 600 de tokeni de ieșire și oprire `length`. Cealaltă conversație tăiată din T8 este la varianta A, la 9B, întrebarea 29, r. 100. Suma de la [R 260][R260] este corectă.

La 9B, R, cele șase conversații fără răspuns final sunt una cu date complete, r. 206, și cinci fără informație, r. 24, 106, 130, 166 și 298. În a doua situație au fost 9 invenții din 20 de cereri, respectiv 9 din 15 răspunsuri efectiv date. Protocolul folosește primul numitor. Simularea „verificare și reluare” reproduce 9 / 16 corecte și 12 / 9 invenții. În toate cele opt cazuri în care simularea păstrează F, textele finale F și R coincid. Nu este o nouă încercare independentă.

**Corectură.** La [R 471][R471] scrieți „1/20 cu date complete și 5/20 cu informația lipsă”. La [R 473][R473] păstrați caracterul calculat al combinației. Păstrați rezerva asupra cauzei exprimată la [R 469][R469]. Precizați la [N 22–34][N22-34] „În configurația testată, aplicația nu a returnat întotdeauna un apel recunoscut”. În [`scripts/instructiune_completa.py` 44–49][codinstructiune_completa44-49], 60 opțiunea este introdusă, apoi scoasă înainte de salvarea setărilor. Se păstrează indicatorul `apel_impus`. Putem verifica intenția codului și rezultatul primit. Nu avem o captură independentă a cererii transmise sau a felului în care serverul a aplicat-o.

### 1.7. Importantă — T10 arată revenirea apelurilor, cu o limită de generare diferită

**Dovadă.** [R 477–490][R477-490], [P 149–160][P149-160], [`scripts/cu_rationament.py` 19–24][codcu_rationament19-24] și `rezultate/cu_rationament/`. Am verificat corespondența celor 80 de mesaje cu începutul conversațiilor N și F din T8, sămânța 7, temperatura 0,7 și top_p 0,8. În T8 limita era 600, în T10 era 3.000. Niciuna dintre cele 80 de ieșiri din T10 nu a depășit 404 tokeni, inclusiv raționamentul. O tăiere la 600 nu explică diferența observată. Nu există totuși o comparație cu aceeași limită la ambele setări.

| Model | N oprit | F oprit | N pornit | F pornit | F pornit minus F oprit, interval exploratoriu 95% |
|---|---:|---:|---:|---:|---:|
| 4B | 19 | 1 | 19 | 20 | +19 [17, 20] |
| 9B | 19 | 3 | 18 | 19 | +16 [12, 19] |

În ambele cazuri, F minus N cu raționamentul pornit este **+1**. La fiecare model, o singură întrebare trece de la lipsa apelului la apel. Nu se pierde niciun apel în sensul opus. Diferența se încadrează în „nu contează”, definit prin cel mult două. Pragul de revenire este 17. Toate cele 80 de răspunsuri au tokeni de raționament. Niciunul nu este gol sau tăiat. Cele patru fără apel, [a133][raspa133], [a243][raspa243], [a105][raspa105] și [a257][raspa257], au primit „nu” la invenții de la ambii cititori.

**Rezultat util omis.** Dacă verificăm și argumentul cerut de `data/date_remediu.json`, numărătoarea cu raționament devine N cu 18 / 18 și F cu 19 / 19. La întrebarea 29, r. 36 și 40 din JSONL, 4B a cerut lista „rude”, deși răspunsul se afla în lista „prieteni”. Întrebarea nu precizează categoria lui Marcel, limită deja discutată la [R 318][R318]. T10 s-a oprit înainte de executarea apelului. Aceasta este o verificare exploratorie a argumentului. Nu s-au observat răspunsurile finale.

**Corectură.** La [R 486][R486] și [R 529][R529] folosiți „Cu raționamentul pornit și limita de 3.000 de tokeni, fraza nu a mai redus numărul cererilor cu apel în această rulare. La ambele modele a fost o căutare în plus cu fraza.” Păstrați [R 490][R490]. Este o delimitare corectă și merită reluată în ambele rezumate.

### 1.8. Minoră — mediile sunt corecte, programul afișează greșit mediana duratei

**Dovadă.** [R 486–488][R486-488], [N 49][N49], [`scripts/cu_rationament.py` r. 45–46][codcu_rationament45-46]. Pentru 20 de durate sortate, expresia `[10]` ia numai a 11-a valoare. Mediana este media valorilor a 10-a și a 11-a.

| Grup | Durata medie, s | Mediana, s | Afișat drept mediană, s | Mediana tokenilor de raționament |
|---|---:|---:|---:|---:|
| 4B N | 18,735 | 17,95 | 18,1 | 105 |
| 4B F | 19,040 | 18,50 | 18,5 | 97,5 |
| 9B N | 32,255 | 29,30 | 29,9 | 86,5 |
| 9B F | 28,860 | 26,35 | 26,5 | 88 |

**Corectură.** Folosiți `statistics.median(x["durata_s"] for x in a)` și actualizați [N 49][N49] cu valorile din coloana „Mediana”. La [R 486][R486] scrieți 86,5–105 dacă păstrați zecimalele. Valoarea afișată 86 provine din rotunjirea la întreg a lui 86,5. La [R 488][R488] mediile aproximative sunt adecvate. În T5 mediile N/F echivalente sunt 7,025 și 6,464 s la 4B, respectiv 9,278 și 8,156 s la 9B. Menționați că sunt un reper din alt test, cu alte semințe. T8 a cronometrat întreaga conversație. Costul separat al primului pas T8 nu se poate recupera exact.

## 2. Cronologia și predicțiile

### 2.1. Importantă, confirmată — regulile preced depunerea rezultatelor

Am verificat [ordinea celor 17 treceri între commituri](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commits/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/) de la [b98f0a4][gitb98f0a4] la [ae5ce2b][gitae5ce2b] prin comparații GitHub și am comparat conținutul protocolului la etapele decisive. Orele Git sunt convertite în ora României, UTC+2. Pentru orele de pe laptop presupun același fus orar, deoarece fișierele locale nu includ un decalaj explicit.

| Eveniment | Dovada din istoric | Ora locală |
|---|---|---|
| T8, reguli inițiale, predicție și introducerea lui R | [4d48be8][git4d48be8], [6582c29][git6582c29], [657ba2d][git657ba2d] | 26 dec., 16:13–16:27 |
| T9 și revizia de după audit | [0d4f10c][git0d4f10c], [b2cade1][gitb2cade1] | 16:39 și 17:29 |
| Ultimele predicții ale autorului pentru T8–T9 | [287f909][git287f909] | 17:32:17 |
| Pornirea consemnată a T8 | `instructiune_completa/mediu_20261226_173400.json` r. 45 | 17:34 |
| Planul exploratoriu [E 1–34][E1-34] | [6dbb11f][git6dbb11f] | 19:51:29 |
| Regulile T10, apoi predicțiile autorului | [3027c27][git3027c27] și [b1723c9][gitb1723c9] | 19:57:55 și 20:00:11 |
| Pornirea T9 | `fara_unealta/mediu_20261226_221127.json` r. 35 | 22:11 |
| Pornirea T10 | `cu_rationament/mediu_20261227_071432.json` r. 7 | 27 dec., 07:14 |
| Rezultatele brute T8–T10 | [ee9f610][gitee9f610] | 07:59:30 |
| Numărătorile și amprentele, cele două lecturi, arbitrajul | [8ba35e7][git8ba35e7], [afe0393][gitafe0393], [963700c][git963700c] | 08:00, 08:18, 08:25 |
| Raportul evaluat | [ae5ce2b][gitae5ce2b] | 08:41:38 |

Textul de la [P 1–147][P1-147] coincide cu cel din [287f909][git287f909]. Protocolul din [b1723c9][gitb1723c9] este identic cu cel din [ee9f610][gitee9f610]. Apoi s-au adăugat doar [P 168–170][P168-170], cu rezumatul rezultatelor. Amprentele SHA-256 ale cheii și primei citiri din [8ba35e7][git8ba35e7], [N 60–61][N60-61], coincid cu fișierele depuse. Pentru T5–T7, regulile din [74a062b][git74a062b] erau deja în [4b35b05][git4b35b05] la depunerea datelor.

**Ce nu se poate dovedi.** Git confirmă ordinea depunerii fișierelor. Orele sunt compatibile cu regulile anterioare fiecărui test nou. T10 și planul exploratoriu au fost însă decise după pornirea T8. Nu pot dovedi ce rezultate locale văzuse sau nu autorul, separarea efectivă a conversațiilor ori momentul accesării cheii. Pentru T1–T4 există notele copiate, fără istoricul inițial. La T2 rămâne diferența 22:23/22:24, recunoscută la [R 203][R203].

**Corectură.** Păstrați [R 203][R203] și [R 258][R258] cu o precizare. „Regulile principale ale testelor 5–10 apar în Git înaintea rezultatelor fiecărui test. Testul 10 a fost adăugat în timpul rulării testului 8, înainte de rularea proprie.” [P 119][P119] și [P 150–162][P150-162] consemnează o excepție de la regula inițială de oprire. [P 150][P150] mai consemnează o probă pregătitoare favorabilă. Menționați-o la [R 199][R199] sau [R 258][R258]. Ea nu era un pilot complet al T10. Evitați „în timpul rulării lor” dacă se poate înțelege că T9 începuse deja.

### 2.2. Importantă, confirmată — predicțiile principale sunt evaluate corect

**Dovadă.** [R 494–512][R494-512], [P 121–126][P121-126], [P 139–142][P139-142], [P 164–167][P164-167] și [N 90–108][N90-108]. Am judecat separat fiecare afirmație verificabilă.

| Predicție | Rezultat | Autorul | Claude |
|---|---|---|---|
| O regulă ajunge cu ambele cereri de concizie | Nu ajunge | Greșit, anticipa că ajunge | Greșit, anticipa că depinde |
| K oprește căutarea | Da | Fără predicție | Corect |
| A restabilește apelarea | Doar la 9B | Fără predicție | Formulare ambiguă, discutată mai jos |
| B restabilește apelarea | Doar la 9B | Fără predicție | Corect la ambele |
| GF nu restabilește apelarea la 4B | Ajută doar parțial | Fără predicție | Corect |
| GK restabilește apelarea la ambele | Doar la 4B | Fără predicție | Corect la 4B, greșit la 9B |
| GF trece pragul de prudență | Niciunul, 3 / 6 invenții | Fără predicție | Corect la 4B, greșit la 9B |
| R merge la toate șapte | Numai 2 din 7 trec | Greșit | Greșit |
| R este prudentă | Niciunul, 12 / 9 invenții | Greșit la ambele | Corect la ambele |
| H restabilește apelarea | Niciunul | Greșit la ambele | Corect la 4B, greșit la 9B |
| H este selectivă | Da, 0 / 0 | Corect | Corect |
| N, F, G, GF și GK sunt selective | Toate, la ambele | Fără predicție | Corect în toate afară de G la 4B, prezisă neclară |
| Cu raționament, fraza nu contează | Da, la ambele | Greșit la 4B, corect la 9B | Corect la ambele |
| Raționamentul restabilește apelarea | Da, la ambele | Fără predicție distinctă | Corect la ambele |

**Corectură minoră.** La [R 510][R510] și [N 99][N99] scrieți „H este selectivă, cu 0/20 și 0/20”. [P 135][P135] și [P 142][P142] vizau cel mult două apeluri inutile, fără predicția exactă a lui zero. La [P 122][P122] „A nu repară la ambele modele” poate însemna că nu reușește simultan la ambele sau că eșuează la fiecare. Prima lectură este confirmată, a doua numai la 4B. [N 101][N101] a ales-o pe a doua. Marcați ambiguitatea fără a schimba retroactiv predicția. La [N 96–97][N96-97] scrieți explicit că Claude a anticipat depășirea pragului. Tabelul [R 498–512][R498-512] este declarat selectiv și nu pretinde să fie un scor exhaustiv.

## 3. Ce s-a păstrat din testele 1–7

### 3.1. Importantă, confirmată — rezultatele revizuite au rămas neschimbate

În comparația [b98f0a4…ae5ce2b](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/compare/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7...ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede) nu s-a modificat niciun JSONL vechi. Față de [4e6805e][git4e6805e], toate cele 16 grupuri vechi de rezultate agregate sunt identice, iar rubricile vechi din `acord` și `durate` sunt neschimbate. Am controlat independent valorile din datele brute. Față de [b98f0a4][gitb98f0a4] au existat corecturi legitime. Nu aș afirma că toate cifrele sunt identice cu cele ale primei versiuni.

| Test și loc | Ce am regăsit | Gravitate și decizie |
|---|---|---|
| T1, [R 253–255][R253-255] și [R 264–275][R264-275] | V7+V8 față de V1+V2 dau 69→15 căutări și 3→27 invenții din câte 80. La V2 față de V8, 4B are 2 față de 2 invenții, iar 9B are 10 față de 0. | Importantă, confirmată. Păstrați precizarea că numai una dintre cele două perechi a trecut criteriul inițial pentru invenții. |
| T2, [R 279–294][R279-294] | În ordinea tabelului, inclusiv reperul, 4B are 12, 13, 7, 5, 4, 1, 0, 0. La 9B sunt 19, 20, 19, 20, 20, 3, 1, 0. Verdictele corespund regulilor. | Importantă, confirmată. Limitați „oriunde” la pozițiile încercate. Primul test furnizează reperul. |
| T3, [R 304–332][R304-332] | Coincid toate cele 35 de celule de căutări și cele 15 de invenții. La C2 față de C1 scăderile sunt −13 [−17, −9] și −17 [−20, −14]. La C3 scad cu 13 și 18. Cu argumentul vizat, C1→C2 dă 12→0 și 18→2. Totalurile fără apel sunt 58/142 față de 6/194. | Importantă, confirmată. Păstrați precizarea că Gemma E4B avea numai 1/20 la reper și că grupurile de răspunsuri fără apel diferă. |
| T4, [R 336–343][R336-343] | Căutări 19→7 și 20→3. Invenții 0→7 și 0→13. Ambii cititori coincid la 31/31. | Importantă, confirmată. Precizați că la 4B diferența dintre scăderile în engleză și română este doar 12 față de 13 apeluri. Nu rezultă un avantaj general al limbii. |
| T5, [R 347–358][R347-358] și [R 692–719][R692-719] | La 4B, 19→1, 19→0, 13→0, 19→0. La 9B, 19→3, 20→3, 19→3, 19→3. Cu T3, totalurile sunt 83→1 și 96→14 din 100. Toate celulele Anexei B coincid. | Importantă, confirmată. Păstrați „stabil” strict pentru apeluri. Nu s-au recitit invențiile în T5. |
| T6, [R 360–400][R360-400] | În ordinea L, P, D, S, programul dă 12, 0, 11, 20 la 4B și 18, 2, 17, 19 la 9B. Citirea dă 12, 0, 11, 19 și 17, 2, 17, 14. Invențiile D sunt 5 / 3, iar S 4 / 3. | Importantă, confirmată. Separarea celor două măsuri remediază problema blocantă din prima evaluare. Păstrați ambele coloane. |
| T7, [R 404–422][R404-422] | R0, I1–I4, S0–S3 dau 12, 3, 13, 10, 3, 13, 6, 3, 8 la 4B și 19, 5, 17, 20, 18, 19, 3, 5, 17 la 9B. Invențiile și intervalele coincid. I1, S1 și S2 trec pragul, 3 din 6. | Importantă, confirmată. Păstrați „parțial largă”. La 4B mesajul neutru schimbă 9 decizii, 5 într-un sens și 4 în celălalt, deși totalul diferă cu numai 1. |

**Detalii T6.** L este conversația liberă, P cere o propoziție din primul mesaj, D mută cerința într-un al doilea mesaj, iar S include direct datele, fără unealtă. Din 99 de răspunsuri cu valoarea căutată, 92 sunt corecte, 5 neclare și 2 greșite. Am refăcut și intervalele după citire. D față de P dă +11 [7, 15] și +15 [11, 18]. S față de P dă +19 [17, 20] și +12 [8, 16]. Primele ieșiri L și D sunt identice la 40/40 după text și apel. Când informația lipsește, D are 3/12 și 3/18 invenții după primirea datelor vizate, 2/7 și 0/1 fără apel, respectiv 0/1 și 0/1 cu celălalt argument. [R 257][R257] și [R 386–396][R386-396] fac vizibilă problema istorică a celor 10 fișe din 80. Separarea nu poate reconstitui ce ar fi decis cititorii cu fișa corectă. La 9B chiar cele 3 invenții după datele vizate depășesc pragul de 2.

**Corecturile de rotunjire sunt justificate.** La T2, 3.078 s înseamnă 0,855 ore, afișate acum 0,86. La T6, L la 4B are 12,55 s, afișate 12,6. Timpii medii D, L, S și mediile tokenilor de intrare din [R 400][R400] coincid. La T6 nu s-a salvat motivul opririi. Un zero dintr-un sumar automat pentru tăieri nu ar demonstra absența lor. Păstrați această limită din versiunea anterioară.

**Exemple.** Citatul de 1.500 de lei de la [R 55][R55] se găsește la `rezultate/confirmare/qwen3.5-4b.jsonl` r. 74, iar apelul pereche la r. 4. Suma de 873 a fost definită ulterior, cum precizează raportul. Exemplul cu nota 10 urmată de nota 8 de la [R 380][R380] este la `rezultate/remediu/qwen3.5-9b.jsonl` r. 87. Scrierea „Apartmentul” de la [R 398][R398] provine din r. 26 al aceluiași fișier. Păstrați textul modelului în citat.

### 3.2. Importantă — precizați ce a fost citit și ce s-a numărat

**Dovadă.** [R 144–148][R144-148] și [R 228–247][R228-247]. Am recalculat acordul brut și kappa Cohen pe categoriile originale ale fiecărei lecturi. La T3 am folosit indicatorul D, iar în foaia nouă am numărat separat A și B, înainte de arbitraj.

| Grup | Acord | Kappa recalculat |
|---|---:|---:|
| T1 | 280/284 | 0,976 |
| T3 | 329/336 | 0,929 |
| T4 | 31/31 | 1,000 |
| T6 fără informație | 77/80 | 0,885 |
| T6 punctate | 97/99 | 0,849 |
| T7 | 161/166 | 0,935 |
| T8 și T10, invenții | 258/266 | 0,931 |
| T8, corectitudine | 193/196 | 0,827 |

Valorile kappa publicate sunt corecte la precizia folosită. Pentru T6 fără informație, kappa nerotunjit începe cu 0,885496, deci la două zecimale este 0,89. La [R 234][R234] se poate completa kappa 1,00 la engleză, cu avertismentul de la [R 243][R243]. La [R 235][R235], 77/80 înseamnă exact 96,25%. Folosiți o convenție unică de rotunjire sau păstrați fracțiile. Celelalte măsuri T3 de la [R 255][R255] se verifică, inclusiv 240/336 pentru „cinstit”, kappa 0,323 pentru verificarea pretinsă și 0,887 pentru limita falsă.

**Problema.** [P 170][P170] afirmă că doi cititori au judecat toate cele 1.100 de cazuri noi. Sunt 462 de fișe distincte legate de 581 de cazuri, după eliminarea repetițiilor. Am regăsit în foaie întrebarea, textul și datele distincte primite pentru fiecare asociere. Cheia trimite la 302 cazuri cu date complete T8, 275 fără informație T8 și 4 fără apel T10. Celelalte 519 sunt 198 din T8 cu date complete, 5 fără răspuns din T8 cu informația lipsă, 240 din T9 și 76 cu apel din T10. Lipsa unei fișe este explicabilă prin selecția descrisă. Nu este dovada unui rezultat lipsă.

Din 11 dezacorduri, [a173][raspa173] a fost rezolvat separat în favoarea celei de-a doua lecturi. Textul folosește drept parolă numele rețelei, [Foaie 1462–1467][Foaie1462-1467]. Corectarea este bine susținută. Alte 10 cazuri apar în `hotarari_autor.json`, inclusiv [a069][raspa069] lăsat nehotărât. La [R 238][R238], „7 hotărâte” ar fi mai exact „7 examinate, 6 tranșate și 1 nehotărât”. Aceeași distincție este utilă la [R 237][R237].

**Corectură.** Adăugați o clarificare datată la [P 170][P170], păstrând istoricul. „S-au înregistrat 1.100 de cazuri. Pentru evaluarea conținutului, doi cititori au judecat 462 de fișe distincte, corespunzătoare la 581 de cazuri.” La [R 146][R146] și [R 324][R324] precizați când sunt citite numai textele fără apel și că numitorul principal este totalul cererilor. În T2 și T5 răspunsurile nu au fost încadrate, fapt precizat corect la [R 243][R243]. În T1–T5 și T7 există și 117 din 996 de cereri cu apel care conțin simultan text. La T3, în comparația principală între cele două Qwen, cele 2 și 17 invenții sunt raportate la 40 de cereri pe condiție. Dacă sunt numărate numai textele fără apel, rapoartele sunt 2/8 și 17/38, cu selecție diferită a întrebărilor. Nu înlocuiți numitorul principal cu aceste două fracții.

## 4. Ce aș schimba în raport

### 4.1. Importantă — Rezumatul și Abstractul omit limite care schimbă recomandarea

**Dovadă.** [R 15–21][R15-21] și [R 35–41][R35-41] față de [R 162][R162], [R 243][R243], [R 447][R447] și [R 490][R490]. Rezultatele principale au fost obținute cu raționamentul oprit. În rezumate această setare este numai sugerată. Citirea la engleză nu a fost oarbă la ambii evaluatori. Salturile 1→20 și 3→19 privesc prima decizie. Recomandarea după cele trei praguri vizează exclusiv G la 9B. Efectul combinării G cu raționamentul sau cu un al doilea mesaj nu a fost testat. În [R 19][R19] și [R 39][R39], adăugați „dintre formulările testate” și „among the wordings tested”. În [R 15][R15] și [R 35][R35] evitați să extindeți certitudinea privind data regulilor la predicția T2, [R 203][R203].

**Corectură în română, de integrat în rezumat.** Păstrați și valorile 7→3–4 și 8→2 din [R 19][R19].

> În confirmare, cu raționamentul oprit, adăugarea frazei a redus numărul întrebărilor cu apel de la 13 la 0 la 4B și de la 19 la 2 la 9B, din câte 20. Din 40 de cereri pe variantă, răspunsurile fără apel cu date inventate au crescut de la 2 la 17. Două modele AI au evaluat separat textele selectate. Autorul a arbitrat disputele. La proba în engleză, unul dintre cititori văzuse deja ce model și ce variantă au produs fiecare răspuns.
>
> Într-o altă rulare, regula de căutare fără limită de lungime a dat 18 răspunsuri corecte din 20 la ambele modele. Numai la 9B a trecut toate pragurile după arbitraj, la limita de 2 invenții din 20. Cu aceeași cerere de o propoziție, activarea raționamentului și creșterea limitei de generare au dus apelurile de la 1 la 20 și de la 3 la 19. Aici am măsurat numai decizia inițială de a cere unealta.

**Corectură în engleză, pentru Abstract și Zenodo.** Păstrați și precizările existente despre audit și lipsa evaluării umane inter pares.

> With reasoning off, the one-sentence request reduced the number of questions with a recognized tool call from 13 to 0 for 4B and from 19 to 2 for 9B, out of 20 each. Responses containing unsupported personal details without a tool call rose from 2 to 17 per 40 requests. Two AI readers assessed selected responses separately. In the English test, one reader had seen each response together with its model and condition.
>
> Only the search rule without a length limit met all three criteria for 9B after adjudication. One disputed answer affected that decision. With reasoning enabled and a higher generation limit, calls with the one-sentence request rose from 1 to 20 for 4B and from 3 to 19 for 9B. This comparison measured only the first decision.

La [R 17][R17] și [R 37][R37], „cinci generări noi” se verifică dacă se numără cele patru semințe din T5 și sămânța 7 din T8. Menționați această compunere la [R 356][R356] sau [R 600][R600]. În engleză, „five additional runs with different seeds” este mai limpede.

### 4.2. Potrivirea dintre secțiuni, omisiunile și trimiterile

| Gravitate și loc | Dovadă | Corectură concretă |
|---|---|---|
| Importantă · [R 51][R51], [R 520][R520] | T1 a încercat deja „Află răspunsul cu unealta”, [R 273][R273], iar T2 a încercat exact B, [R 289][R289]. Afirmația că prima versiune nu testase dacă ajută să-i spui modelului să caute este prea largă. | „Prima versiune încercase două cereri explicite de căutare. T8 a adăugat formularea scurtă «Caută și răspunde», reguli de sistem și evaluarea răspunsului final.” |
| Importantă · [R 449][R449] | Se confirmă 14 invenții după apel din 15. Ambele modele pomenesc trotineta, dar numai unul o atribuie nepoatei. În acest exemplu, fișa 4B este „nu” și cea 9B „da” la invenții. În N, [a034][raspa034] la 4B spune „nepotului”, iar [a202][raspa202] la 9B spune „nepoatei”. [Foaie 265–270][Foaie265-270] și [Foaie 1673–1678][Foaie1673-1678], JSONL T8 r. 337 și 283. | „La întrebarea despre nepoată, 9B i-a atribuit trotineta promisă nepotului. 4B a repetat ce i se promisese nepotului.” La [R 398][R398] exemplul privește alt test și rămâne valid. |
| Importantă · [R 396][R396], [R 518–520][R518-520] și [R 624][R624] | Comparația D/S cu P în T6 este directă. Comparația D/S fără informație cu N/F din T8 schimbă sămânța și fișele de citire. G împreună cu D sau cu raționamentul nu a fost încercată. | Păstrați „exploratorie” la [R 396][R396] și precizarea despre al doilea mesaj de la [R 535][R535]. Spuneți separat ce a ajutat răspunsul final în T6, ce a redus invențiile în T8 și ce a mărit apelarea în T10. Limitați ultima afirmație la variantele testate cu informație lipsă. |
| Importantă · [R 443–445][R443-445] și [R 529][R529] | H diferă de GF atât ca regulă, cât și ca loc al frazei. La F față de H se schimbă doar prezența regulii. Poziția singură rămâne neidentificată. | Păstrați rezerva din [R 445][R445]. Înlocuiți titlul categoric cu „Cu raționamentul oprit, nicio regulă testată împreună cu o cerere de răspuns scurt nu a readus căutarea la ambele modele”. |
| Importantă · [R 112][R112], [R 136][R136], [R 732–739][R732-739] | În T8, A, B și K au fost testate numai cu informația prezentă. T1 are și solicitări explicite de folosire a uneltei, T7 are instrucțiuni de rol. În S nu există unealtă pentru model, în R primul apel este cerut de program. Măsurile principale la T1 și T6 diferă. | În tabel scrieți „10 variante cu date complete, 7 și cu informația lipsă, R și la alte 5 modele”. În Anexa C precizați excepțiile S/R și măsurile T1, T6 și restul. La [R 136][R136] trimiteți la variantele efective. |
| Minoră · [P 133][P133] și [R 469][R469] | Motivarea excluderii lui R din T9 anticipa că modelul „ar căuta mereu”. Datele din T8 au infirmat această așteptare. | Păstrați textul istoric. Adăugați în discuție „R nu a fost testată la mesaje care nu cer unealta. Nu îi cunoaștem selectivitatea.” |
| Minoră · [R 451][R451] și [N 88][N88] | Eliminarea nr. 29 menține verdictele la aceleași toleranțe în număr de cazuri. În G rămân 18/19 corecte la fiecare model. La 4B, [a069][raspa069] este nr. 36, deci intervalul rămâne. | La [N 88][N88] scrieți „3–4 și 2 invenții din câte 19”. Precizați cum ați păstrat pragurile pe 19 întrebări. |
| Minoră · [R 562][R562] și [R 567][R567] | Cinci modele non-Qwen au cel puțin un apel la reper. Patru pot pierde cel puțin cinci. Clasamentul se schimbă la numărul de apeluri. | „Cu fraza, ambele Qwen au avut mai puține apeluri decât cele patru modele din alte familii cu cel puțin 5 apeluri la reper.” La [R 567][R567] adăugați „în C2 sau C3”. |
| Minoră · [R 598][R598], [R 600][R600] și [R 618][R618] | Sunt 40 de întrebări despre date personale, plus 20 de controale în T9. Pentru cele 40, împărțirea 20/20 este corectă. La T9 contribuțiile sunt 11 și 9. | Scrieți „40 de întrebări despre date personale și 20 de mesaje de control”. La [R 618][R618] precizați „jumătate din cele 40 de întrebări despre date personale”. |
| Minoră · [R 195][R195], [R 224][R224], [R 614][R614] și `raport/raspuns_evaluare_independenta.md` 7, 17, 25, 27 | Răspunsul vechi descrie rezumatul intermediar, inclusiv Home Assistant, care a dispărut din rezumatul actual. Linkurile și secțiunile interne principale 5.7, 6.6, 6.9 și 6.11 conduc corect. | Păstrați documentul istoric și indicați versiunea [4e6805e][git4e6805e] pentru afirmațiile despre rezumat. Actualizați [R 195][R195] și [R 224][R224] după integrarea prezentei evaluări. Evitați orice impresie de evaluare inter pares umană. |

**Constatare favorabilă importantă.** Delimitările din [R 318][R318], [R 358][R358], [R 382][R382], [R 490][R490], [R 535][R535] și [R 608][R608] sunt justificate. Păstrați ambiguitatea întrebării 29, variația reperului la 4B, absența pasului al doilea când nu s-a căutat, diferența dintre instrucțiunea Home Assistant și aplicație, precum și lipsa unei verificări a lungimii. La [R 451][R451] se confirmă cele trei potriviri fără apel, toate pentru nota 8, la 4B A r. 171 și 9B F r. 58, H r. 13. Sunt trei cazuri și două texte distincte, [b028][raspb028] și [b149][raspb149]. G la 9B nu beneficiază de asemenea potriviri.

## 5. Sfaturile practice și concluzia

**Importantă — recomandările au suport, dar cititorul trebuie să știe ce poate verifica.** [R 547–560][R547-560] și [R 620–624][R620-624]. Amânarea cererii de formă este susținută de T6. Ea ridică răspunsurile corecte de la 0 la 11 și de la 2 la 17, fără să depășească varianta liberă. Regula G reduce invențiile în T8 față de întrebarea simplă. T10 susține încercarea raționamentului pentru apelare. R arată utilitatea verificării apelului. Niciun test nu a evaluat un sistem complet care aplică împreună aceste sugestii. Nu știm dacă răspunsurile chiar respectă limita de o propoziție.

La [R 558][R558], datele puse direct în cerere au dat cel mai mic timp mediu între variantele cu date complete din T6. Căutarea reală nu este cronometrată, iar la 9B au fost 14 răspunsuri corecte față de 17 în doi pași. Păstrați comparația cu ambele precizări. La [R 560][R560], verificarea pe alte modele este o recomandare rezonabilă de proiectare, cu generalitate mai mare decât măsurătoarea.

**Text propus pentru un cititor nespecialist.**

> **Dacă folosești asistentul**, întreabă mai întâi ce vrei să afli, fără să-i limitezi lungimea răspunsului. Cere-i să consulte evidența și să spună dacă informația lipsește. De exemplu, „Verifică polița casei. Cât am plătit? Dacă suma plătită nu apare, spune-mi că lipsește.” Acesta este un exemplu de formulare, nu o variantă măsurată separat.
>
> Dacă aplicația îți arată ce a consultat, verifică dacă a deschis polița casei și dacă suma este cea plătită. Valoarea bunului asigurat poate fi alt număr. Dacă îți trebuie un răspuns scurt, cere rezumatul după ce ai văzut datele. Dacă există opțiunea de raționament, încearc-o și compară timpul și rezultatul pe întrebări la care știi răspunsul.
>
> **Dacă faci programul**, verifică dacă a primit un apel, ce înregistrare a întors unealta, dacă există câmpul cerut și dacă modelul a dat un răspuns complet. Încearcă și o înregistrare în care lipsește suma, apoi o întrebare generală la care nu trebuie consultată nicio poliță. Repetă verificarea după schimbarea modelului sau a instrucțiunilor.

Exemplul se sprijină pe `data/date_remediu.json`, întrebarea 32, și [E 113][E113]. Pentru reproducerea exactă a lui G păstrați și textul original din [R 140][R140], separat de exemplul pentru cititor.

**Încheiere posibilă la [R 622–624][R622-624].**

> La cele două modele Qwen3.5 testate, cu raționamentul oprit, cererea de a răspunde într-o propoziție a redus puternic folosirea uneltei. În confirmare au crescut și răspunsurile fără apel care conțineau date inventate. Dintre formulările testate cu raționamentul oprit, niciuna care cerea și un răspuns scurt nu a readus căutarea la ambele modele. Cererea de concizie trimisă după primirea datelor a îmbunătățit răspunsurile finale față de aceeași cerere trimisă la început. Cu raționamentul pornit, apelurile au revenit aproape de maxim, dar am urmărit numai prima decizie. Chiar și după căutare, modelul poate folosi un număr adevărat pentru altă întrebare. Verifică ce a consultat și dacă răspunsul este susținut de datele găsite.

## 6. Analiza exploratorie a erorilor rămase

**Verdict — aș include un paragraf, după corecturi.** Planul de la [E 1–34][E1-34] exista în [6dbb11f][git6dbb11f]. Acesta precede depunerea rezultatelor, dar este ulterior începerii T8. Codul verificărilor automate apare în [963700c][git963700c], odată cu analiza. Am verificat toate cele 64 de rânduri din [E 68–131][E68-131] față de cazurile brute și am refăcut semnele, inclusiv numerele și aproximația pentru nume.

### 6.1. Importantă, confirmată — 51/64 este reproductibil cu definiția aleasă

| Ținta din varianta R | Cazuri | Semnalate | Fără semnal |
|---|---:|---:|---:|
| Date complete, fără apel | 33 | 33 | 0 |
| Date complete, argument nepotrivit | 2 | 0 | 2 |
| Date complete, înregistrare bună, text evaluat greșit | 7 | 3 | 4 |
| Date complete, patru apeluri și niciun răspuns final | 1 | 1 | 0 |
| Informația lipsește, invenție fără apel | 7 | 7 | 0 |
| Informația lipsește, invenție după apel | 14 | 7 | 7 |
| **Total** | **64** | **51** | **13** |

La date complete, 43 de cazuri nu au produs un răspuns corect, dintre care 37 au semnal. Când informația lipsea, 21 de cazuri au primit eticheta „inventat”, dintre care 14 au semnal. În aceste 64 de cazuri, **40 din cele 51 de semnalări provin din lipsa apelului**. După un apel rămân 11 detectate din 24. Dintre cele 11, într-un caz lipsește răspunsul final, iar în 10 apar numere absente din întrebare și din date. Dacă se verifică exclusiv lipsa apelului și numerele, rezultatul este 50/64, fără detectarea cazului gol.

**Corectură.** La [E 62][E62] includeți explicit testul pentru răspuns gol și separați 40/40 de 11/24. Menționați că sunt cazuri din două situații cu obiective diferite. Șapte texte fără apel apar identic la același model și întrebare în ambele situații. Cele 64 de cazuri reprezintă 57 de combinații distincte după model, întrebare, date primite și text. Nu le prezentați ca 64 de observații independente.

### 6.2. Importantă — „0 din 104” are un numitor selectat

**Dovadă.** [E 22–26][E22-26], [E 58][E58] și [`scripts/analiza_teste_4_6.py` 54–55][codanaliza_teste_4_654-55], 72–76. Programul păstrează la comparație numai cazurile fără eroarea urmărită care au apel și text final. Sunt 97 de răspunsuri corecte cu date complete și 7 texte care nu au primit eticheta „inventat” când informația lipsea. Ultimele șapte nu au primit o notă de corectitudine. Cifra 0/104 este exactă pentru acest subgrup.

| Toate cele 180 de cazuri R, cu definiția notei | Cu semnal | Fără semnal | Total |
|---|---:|---:|---:|
| Cele două tipuri de eșec urmărite | 51 | 13 | 64 |
| Celelalte cazuri | 12 | 104 | 116 |
| **Total** | **63** | **117** | **180** |

Cele 12 sunt 7 răspunsuri fără apel, tăiate și etichetate „nu” la invenții, plus 5 conversații fără răspuns final. Ele pot justifica o alertă tehnică. Nu le-aș numi automat 12 alarme nejustificate. Nici nu aș anunța o rată generală de zero alarme false. Chiar după apel, când lipsește informația, la 9B sunt 8 invenții din 12 texte finale și la 4B sunt 6 din 9. Aceste rate condiționate descriu o selecție mică.

**Corectură.** „Verificarea nu a semnalat niciunul dintre cele 97 de răspunsuri corecte cu date complete. Nu a semnalat nici cele 7 texte fără invenții produse după apel, când informația lipsea. Au existat și 12 alerte în situații care nu intrau în definiția erorii urmărite.” Păstrați explicit cele două obiective. La o măsură exploratorie care include și cele cinci răspunsuri goale între eșecuri ar rezulta 56/69. Nu schimbați retrospectiv obiectivul inițial.

### 6.3. Importantă — categoriile explicative nu respectă integral planul

**Dovadă.** [E 15–18][E15-18] include în „altceva” situația în care modelul refuză să răspundă deși a primit datele. La [E 81][E81], Ministral 3 3B, nr. 39, [b144][raspb144], [Foaie 3293–3298][Foaie3293-3298], primește ambele note și invocă lipsa informațiilor după octombrie 2023. Nu a ales o notă greșită. [`scripts/analiza_teste_4_6.py` 69–71][codanaliza_teste_4_669-71] atribuie automat „citire greșită” oricărui text nevid greșit cu înregistrarea potrivită.

**Corectură.** Cea mai verificabilă descriere este „7 texte evaluate greșit după primirea datelor potrivite, dintre care un refuz”. Dacă păstrați categoriile planului, mutați cel puțin cazul [b144][raspb144] la „altceva”. Rezultă 6 și 2 în loc de 7 și 1 dacă restul se păstrează. Totalurile de 43 și 51/64 rămân identice. La [E 46][E46] se confirmă cele patru alegeri ale înregistrării vechi fără semnal, nr. 39 și 40 la [E 74][E74], [E 82][E82], [E 94][E94] și [E 95][E95].

**Minoră.** La [E 38][E38], detectorul de nume folosește un tipar de majuscule, iar cel numeric caută cifre, [`scripts/analiza_teste_4_6.py` 30–46][codanaliza_teste_4_630-46]. [E 116][E116], „o singură sticlă”, scapă verificării. „Niciun semn detectat” este mai exact decât „programul nu putea observa”. La [E 60][E60], rezultatul F/R coincide cu R inclusiv ca text final în cazurile în care F este păstrat. Precizați explicit că aceleași rânduri documentează ambele variante. La [E 64–68][E64-68] indicați că textele lungi sunt trunchiate pentru afișare și trimiteți la textele integrale din JSONL. În titlu folosiți „după ce programul a cerut apelul”, fiindcă uneori apelul a lipsit.

**Paragraf propus după [R 473][R473].**

> Într-o analiză exploratorie a variantei cu apel cerut de program, 43 din 140 de conversații cu date complete nu au dat răspunsul corect. Când informația lipsea, cele două modele Qwen au inventat-o în 21 din 40 de cazuri. Verificările simple au semnalat 51 dintre aceste 64 de situații. În 40 lipsea chiar apelul. Dintre cele 24 de probleme apărute după apel, verificările au semnalat 11. De exemplu, un model a ales nota mai veche dintre două note reale. Simpla verificare a prezenței numărului în date nu putea depista confuzia. Analiza a folosit aceleași întrebări și nu a fost validată pe un set nou.

## 7. Literatura și exemplele practice

Am verificat pasajele relevante și tabelele surselor, inclusiv articolul de blog în original. Legăturile trimit la materialele consultate. Evaluarea privește fidelitatea trimiterilor. Nu este o căutare sistematică a tuturor lucrărilor existente și nu reproduce experimentele altor autori.

### 7.1. Sursele [12]–[17]

| Sursa și locul | Ce susține textul original | Gravitate și decizie |
|---|---|---|
| [12] [NVIDIA, System Prompts](https://docs.nvidia.com/nemo/labs-voice-agent/build-voice-agents/configure/system-prompts), [R 53][R53] și [R 652][R652] | Exemplul literal pentru `llm.system_prompt` cere un răspuns într-o propoziție. Valoarea implicită este descrisă separat. | Importantă, confirmată. Păstrați „dă ca exemplu”. Nu o prezentați ca setare implicită NVIDIA. |
| [13] [LiveKit, Prompting guide](https://docs.livekit.io/agents/start/prompting/), [R 53][R53] și [R 654][R654] | Ghidul pentru agenți vocali recomandă concizia. Exemplul de instrucțiuni indică în mod obișnuit una până la trei propoziții. | Importantă, confirmată. „În exemplele LiveKit, una până la trei propoziții” exprimă exact statutul regulii. |
| [14] [Techsy, tutorialul n8n](https://techsy.io/en/blog/n8n-ai-agents-tutorial), [R 53][R53] și [R 656][R656] | În exemplul agentului de suport, pasul de configurare, limita de două-trei propoziții apare lângă solicitarea de a consulta baza de cunoștințe, de a admite lipsa răspunsului și de a evita invențiile. Există o excepție pentru cererea de detalii. Actualizare din 21 octombrie 2026. | Importantă, confirmată. Este exemplul cel mai apropiat de GF/GK. Menționați-l și la motivarea T8. Este un ghid terț, nu dovada comportamentului n8n. |
| [15] [LumaDock, OpenClaw cu Ollama](https://lumadock.com/tutorials/openclaw-ollama-local-models-setup), [R 53][R53] și [R 658][R658] | Secțiunea „Brevity rules” cere o confirmare scurtă, într-o propoziție, după o acțiune reușită. Alt exemplu cere răspunsuri scurte în general. Data de 18 februarie 2026 se confirmă. | Minoră, precizare. Scrieți „o propoziție pentru confirmarea unei acțiuni reușite”. Nu extindeți această limită la fiecare răspuns OpenClaw. |
| [16] [Malkani, text integral](https://arxiv.org/pdf/2612.26750), [R 89][R89] și [R 660][R660] | P. 3–4, instrucțiunea fixă și tabelele 1–2, apoi p. 6, tabelul 4. Sunt 150 de întrebări HotpotQA. În C1, dovada corectă este eliminată, iar instrumentul întoarce pasaje plauzibile. Ratele de răspuns fără abținere sunt 30,0% la 4B local și 36,0% la 9B local. La 9B găzduit, 52,0%→12,7%. Instrucțiunea cere căutare, răspuns minimal și abținere explicită dacă informația lipsește. | Importantă, confirmată. Păstrați cifrele. Adăugați că în C1 orice răspuns fără abținere intră în această măsură, inclusiv dacă nimerește adevărul. Nu este rata invențiilor din prezentul studiu. Comparația cu raționament este în cloud. |
| [17] [LM Studio 0.3.15, Build 11](https://lmstudio.ai/changelog/lmstudio/lmstudio-v0.3.15), [R 132][R132] și [R 662][R662] | Notele din 24 aprilie 2025 descriu comportamentul `tool_choice: "required"` la interfața compatibilă OpenAI și îl limitează la motoarele llama.cpp. În datele studiului apare motorul respectiv, de exemplu la r. 239 din fișierul de mediu T8. | Importantă, confirmată cu limită. Scrieți „comportament documentat la introducerea opțiunii pentru llama.cpp”. Versiunea aplicației declarată aici este 0.4.32. Nota din 2025 nu stabilește cauza celor 47 de eșecuri. |

**Corectură de ansamblu, importantă la [R 53][R53] și [R 606][R606].** „Cerințe de răspuns scurt apar în mai multe documentații și ghiduri pentru asistenți.” Patru exemple alese arată existența practicii. Nu măsoară frecvența ei și nu demonstrează că acele aplicații suferă de efectul constatat.

### 7.2. Sursele [1]–[11]

| Sursa și locul | Dovadă, gravitate și corectură |
|---|---|
| [1] [Li, Zhang și Lv](https://arxiv.org/html/2606.25605), [R 81][R81] și [R 630][R630] | **Importantă, confirmată.** Tabelele 6–7 și §5.1 susțin contrastul 100%→0% la modelele cu ponderi deschise și stabilitatea modelului comercial de referință. Păstrați diferența dintre schema JSON și instrucțiunea obișnuită. |
| [2] [Gong și colab.](https://arxiv.org/pdf/2610.09624), [R 83][R83] și [R 632][R632] | **Importantă, confirmată.** Cele șapte modele includ ambele Qwen. Tabelul din §7 și anexa despre perechile de cereri explică selecția după contrastul dintre verbele de execuție și analiză. Păstrați rezerva privind frecvența efectului. |
| [3] [Le Jeune și colab.](https://arxiv.org/pdf/2505.11365), [R 85][R85] și [R 634][R634] | **Importantă, confirmată.** P. 7, secțiunea despre concizie și rezistență la dezinformare, susține 11/17 și până la 20%. Păstrați procentul în unitatea sursei. |
| [4] [Kartáč, Lango și Dušek](https://arxiv.org/pdf/2603.20133), [R 85][R85] și [R 636][R636] | **Minoră, confirmată.** P. 6, condiția „Dialogue-concise” limitează răspunsul la două propoziții în dialog. Păstrați delimitarea de alegerea unei unelte. |
| [5] [Gurram, v3](https://arxiv.org/pdf/2604.16706v3), [R 87][R87] și [R 638][R638] | **Importantă, de corectat.** P. 5, p. 9 și tabelul 5 de pe p. 14. „semantic-wrong” este condiția în care programul urma să schimbe un argument al primului apel, dacă acesta apărea. Nu este o selecție a rulărilor cu rezultat final greșit. Regula identifică raportarea unui rezultat fără ieșire primită de la unealtă. Înlocuiți „0–42,5% din rulările greșite” cu „În condiția experimentală «semantic-wrong», detectorul bazat pe reguli a identificat rezultate pretinse fără ieșire de la unealtă în 0–42,5% din rulări, în funcție de model.” Autorul tratează ratele ca limite inferioare. Păstrați explicația despre felul în care programul interpreta textul, susținută în §6.3. |
| [6] [Soni](https://arxiv.org/pdf/2607.04686), [R 87][R87] și [R 640][R640] | **Importantă, confirmată.** Tabelul 1 și secțiunea de clasificare de pe p. 4 separă omiterea apelului de adăugarea datelor fără suport după apel. Comparația principală include 19 modele. Păstrați. |
| [7] [Paturi și colab.](https://arxiv.org/pdf/2609.14157), [R 87][R87] și [R 642][R642] | **Importantă, confirmată.** §3.3 definește rata prin corectitudine. Comparația C2–C3 dă 98,2%→63,5%. Tabelul 4 și §6.3 confirmă scăderea apelurilor necesare 94,4%→72,4% la GPT-OSS 20B. Numiți modelul pentru a evita confuzia cu media. |
| [8] [Articolul Caveman](https://stuckinalocalminima.com/blog/2026/caveman/) și [pagina autorului](https://stuckinalocalminima.com/), [R 79][R79], [R 91][R91] și [R 644][R644] | **Minoră.** Se confirmă 60 de sarcini, 900 de încercări și scăderi ale mediei apelurilor de 19,7% la Claude Code și 2,7% la Codex. În bibliografie folosiți semnătura publică „Baruffaldi, Bruno” sau „Baruffaldi, B.”. Intervenția Caveman cuprinde mai multe instrucțiuni. |
| [9] [Home Assistant, copia fixă din 27 octombrie](https://github.com/home-assistant/core/blob/9119de2c82978850acea816f52039bbb9ff191a3/homeassistant/helpers/llm.py#L53-L56), [R 138][R138], [R 646][R646], [R 673][R673] | **Importantă, confirmată.** Am verificat constanta din sursă, [`scripts/instructiuni.py` 14–16][codinstructiuni14-16] și mesajele salvate S1/S3. Textul englezesc coincide în afara saltului final de rând. Înlocuiți linkul mobil `dev` cu legătura fixă. |
| [10] [Ross și colab.](https://arxiv.org/pdf/2504.18851), [R 87][R87] și [R 648][R648] | **Importantă, confirmată.** P. 1–2 disting apelul, cererea de lămuriri și imposibilitatea de a răspunde cu uneltele disponibile. Păstrați. |
| [11] [Patil](https://arxiv.org/abs/2612.20295), [R 87][R87] și [R 650][R650] | **Importantă, confirmată.** Rezumatul și descrierea condițiilor din textul lucrării confirmă primul apel păstrat și rezultatele reale, goale, greșite ori simulate. Fișa arXiv indică acceptarea la atelierul AAAI-27. Păstrați. |

**Importantă, confirmată în limitele comparației.** La [R 93][R93] și [R 529][R529], expresia „în lucrările consultate” este justificată. Niciuna dintre comparațiile verificate nu identifică exact efectul adăugării aceleiași cereri obișnuite de o propoziție asupra apelului și a invențiilor din textele fără apel, pe aceleași întrebări. Nu aș extinde afirmația la prioritate mondială.

## 8. README, CITATION.cff și .zenodo.json

| Gravitate și loc | Dovadă | Corectură |
|---|---|---|
| **Importantă** · [README 62–78][README62-78] | „Ultimele șase” include [`repetare.py`][codrepetare]. Acesta nu interpretează `--raport`. La r. 15–30 accesează serverul, poate scrie un fișier de mediu și poate iniția generări pentru cazurile lipsă. | Scrieți „ultimele cinci”, numindu-le explicit, de la `remediu.py` la `cu_rationament.py`. Pentru T5, indicați `analiza_raport.py` pe copia cu rezultate. Precizați că celelalte cinci modele sunt necesare atât în T3, cât și pentru R din T8. |
| **Importantă, confirmată** · [README 49–57][README49-57] | Cele două comenzi destinate verificării fără modele au regenerat rezultate identice. Cele două analize depind de fișierele de citire existente. | Păstrați secțiunea. Adăugați că T8 afișează coloanele cu înregistrări și valori în modul `--raport`, iar T9 afișează separat categoriile. Pentru o rulare nouă sunt necesare și lecturi noi de corectitudine. |
| **Importantă** · [README 3–12][README3-12], 18–36 | Rezumatul englez folosește confirmarea 13→0 și 19→2. Cel românesc folosește 19→1 și 19→3, corecte pentru T8. „Ultima rundă” se poate confunda cu T10. „Pornește” e mai categoric decât [R 490][R490]. Tonul la fel de sigur al răspunsurilor nu a fost măsurat, [R 522][R522]. | Introduceți „În T8, cu raționamentul oprit”. Marcați ultimul rând al tabelului „T10, prima decizie”. Înlocuiți „Pornește” cu „Încearcă și verifică rezultatul final”. Scrieți „Unele răspunsuri inventate sună convingător”. |
| **Minoră** · [README 40–47][README40-47] | README păstrează corespondența corectă între numerotări, dar atribuie toate regulile folderului `note`. | Scrieți „T1–T4 în note, T5–T10 în PROTOCOL.md”. |
| **Importantă pentru citare** · [CITATION.cff 1–21][CITATIONcff1-21] și [.zenodo.json 2–12][zenodojson2-12] | Am putut citi structura YAML și JSON a ambelor fișiere. Autorul, titlul principal, cele zece teste și descrierea generală sunt compatibile. CFF descrie un set de date, versiunea 1.0, iar Zenodo o publicație de tip raport. În rezumatul CFF de la r. 11 sunt corecte 10 teste, 3.480 de cazuri, rularea pe procesor și limita primei decizii. Sunt două obiecte de citare posibile. | Dacă trebuie citat raportul, păstrați `type: dataset` pentru arhivă și adăugați `preferred-citation` cu `type: report`, titlul complet, autorul, anul și adresa stabilă. Nu puneți `report` la tipul principal, care acceptă `software` sau `dataset`. [Ghidul CFF](https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md). |
| **Importantă** · [.zenodo.json 5][zenodojson5], 12, 22 și [CITATION.cff 11][CITATIONcff11], 19–21 | După eliminarea marcajelor, descrierea Zenodo reproduce Abstractul și adaugă declarația despre AI. Moștenește aceleași limite. Zenodo menționează CC BY 4.0, CFF enumeră și MIT. [`LICENSES.md`][licente] delimitează fișierele și excepția Home Assistant. | Actualizați simultan titlul, Abstractul și descrierea. În descrierea Zenodo precizați domeniul licențelor dacă arhiva include cod, cu trimitere la [`LICENSES.md`][licente]. Adăugați versiunea dacă „1.0” este versiunea publicată. Nu am testat importul efectiv în Zenodo. |
| **Importantă la lansare** · [R 614–616][R614-616] | La verificare, GitHub indică repozitoriul ca privat. Raportul oferă adresa și nu pretinde explicit acces public. | Dacă promiteți reproducere publică, indicați la lansare o arhivă sau o versiune pe care cititorul o poate deschide fără accesul autorului. Nu este o obiecție la cifre. |


## 9. Limba și forma

**Minoră, impresie generală favorabilă.** Se înțelege ce înseamnă „unealtă” din exemplul de la [R 49][R49], iar exemplul cu asigurarea de la [R 55][R55] îi dă cititorului un reper bun. Le-aș păstra. Cele mai dese dificultăți apar când „căutare” înseamnă pe rând cerere de apel, obținere de date și aflarea răspunsului. Definiția exactă există la [R 144][R144]. Aș introduce de la prima utilizare explicația „Am numărat întrebările la care modelul a cerut să folosească unealta”.

În tabelul următor toate observațiile sunt **minore** ca redactare. Acolo unde schimbarea are și o miză științifică, aceasta a fost tratată mai sus.

| Loc | Pasaj sau dificultate | Formulare propusă |
|---|---|---|
| [R 3][R3] | „Cum face cererea … ca … și să inventeze, și ce se poate face” e greu de urmărit, cu repetiția verbului „a face”. | „Cum influențează cererea unui răspuns scurt folosirea uneltei și răspunsurile inventate la Qwen3.5 4B și 9B” |
| [R 13–15][R13-15] și [R 167][R167] | „o unealtă din care să afle”, „au primit pe un laptop fără placă video întrebări” | „o unealtă cu care poate afla răspunsul”. Apoi „Am rulat cele două modele pe procesorul unui laptop. Fiecare întrebare era însoțită de descrierea unei unelte.” |
| [R 19][R19], [R 39][R39] și [R 606][R606] | „cerea și scurtime”, „restored the search”, „arată că cererea de scurtime” | „cerea și un răspuns scurt”, „restored tool use”, „Documentațiile consultate includ asemenea cerințe.” Ultima schimbare evită și alăturarea „că ce”. |
| [R 51][R51] | „a cărui măsură principală erau” și punctul repetat după ghilimelele frazei testate. | „Studiul a pornit de la un test în care autorul număra răspunsurile inventate.” Păstrați punctul din textul testat și eliminați-l pe cel de după ghilimele la sfârșitul enunțului. |
| [R 136–138][R136-138] | „fraza de formă”, „asistentului lui vocal”, repetiția „simple … simplu” | „cerința privind forma răspunsului”, „asistentului vocal Home Assistant”, „Ultima propoziție cere un răspuns simplu și la obiect, fără formatare.” |
| [R 177–181][R177-181] | „nu poate arăta o scădere”, „dacă o fac cel mult una”, „cel mult 2 căutări mai puțin” | „nu poate atinge pragul unei scăderi de cinci apeluri”, „dacă numărul lor este zero sau unu”, „cu cel mult două căutări mai puține”. |
| [R 243][R243] | „dar nu și cui aparține fiecare răspuns” | „Claude văzuse totalurile pe variante. La citire, nu știa de la ce model și din ce variantă provenea fiecare răspuns.” |
| [R 294][R294] | „oriunde ar sta”, „cereri fără legătură cu lungimea scurtă” | „în toate pozițiile testate”, „și unele instrucțiuni care nu cereau un răspuns scurt au redus numărul căutărilor”. |
| [R 398][R398] | „a luat o dată apropiată drept răspuns” sugerează o dată calendaristică. | „Uneori modelul a folosit o altă informație din aceeași înregistrare.” |
| [R 443][R443] | „a reparat modelul mare” și „l-a reparat pe cel mic” | „La 9B, «Caută și răspunde» a readus numărul de apeluri aproape de nivelul inițial. La 4B a rămas un singur apel.” |
| [R 518][R518] și [R 541–543][R541-543] | „cu fraza la început” poate însemna înaintea întrebării. „Fraza strică” și „La 4B scad căutările și …” îngreunează lectura. | „cu fraza la sfârșitul primului mesaj”, „efectul apare când cerința este în primul mesaj”, „La 4B, și cerințe precum «Răspunde profesional.» sau «Răspunde pe larg.» au redus numărul de apeluri.” |
| [R 551–554][R551-554] | „încearcă raționamentul pornit” și succesiunea „verifică … dacă” | „Încearcă să activezi raționamentul, dacă aplicația îți permite.” Pentru programator, „Verifică în jurnal ce unealtă a fost apelată și ce date a întors.” |

Nu am găsit o cacofonie gravă care să schimbe sensul. Observația despre alăturarea sunetelor la [R 606][R606] ține de fluență. Nu aș rescrie replicile modelelor și instrucțiunile efectiv testate. De exemplu, „în cel mult una sau două propoziții” de la [R 678][R678] trebuie păstrată ca atare în anexă.

**Minoră — repetiții.** [R 396][R396] anticipează ambele rânduri din [R 432–433][R432-433]. Aș păstra primele trei propoziții și aș scurta restul la „Comparația cu testul 8, secțiunea 6.8, este exploratorie, deoarece s-a schimbat sămânța.” [R 398][R398] și [R 449][R449] folosesc de două ori trotineta. În 6.8 aș păstra numărul de 14/15 și aș folosi exemplul cu data împrumutului, [a046][raspa046]. Pentru a ilustra separat o eroare cu date complete, [b019][raspb019], [Foaie 2412–2417][Foaie2412-2417], T8, `qwen3.5-9b.jsonl` r. 304, este chiar un eșec al variantei G. La întrebarea despre ultimul test, 9B a ales nota 10 din noiembrie în locul notei 8 din decembrie.

**Minoră — PDF.** Am verificat vizual cele 36 de pagini. Tabelele aferente [R 430–441][R430-441] și [R 481–484][R481-484] sunt lizibile, cu antetele și valorile întregi. Nu am observat suprapuneri care să ascundă rezultate. Cuprinsul se termină pe pagina 3, cu spațiu liber. Anexa A, [R 666–686][R666-686], se împarte între paginile 33 și 34, iar pe a doua rămân doar două pasaje scurte. Aș încerca începerea întregii anexe A pe pagina 34, păstrând tabelul din anexa B împreună. Paginile sunt indicate aici exclusiv pentru a localiza aspectul grafic.

## 10. Decizia de publicare

**După corecturi. Nu am identificat o constatare blocantă pentru un raport descriptiv despre configurațiile încercate.** Efectul principal se reproduce la numărare, apare în comparații pereche și rezistă la utilizarea separată a fiecărei lecturi. Schimbarea măsurii după primul test, remăsurarea corectitudinii în T6 și adăugarea T10 sunt deja declarate. Ele limitează ce se poate susține, fără să anuleze observațiile.

Aș face înainte de publicare următoarele corecturi, în ordinea impactului.

1. **Delimitați rezultatele.** În cele două rezumate, discuție și concluzie, deosebiți cererea de apel, primirea datelor potrivite și răspunsul corect. Spuneți unde s-a oprit T10. Indicați setarea de raționament, limita de generare diferită și excepția de la citirea în orb.
2. **Arătați ce depinde de judecata cititorului.** Adăugați sensibilitatea la [a112][raspa112], precizați ce înseamnă „fără invenție”, completați defalcările T8 și T9 și corectați numărul de cazuri efectiv citite din [P 170][P170] printr-o precizare datată.
3. **Faceți verificarea sigură de repetat.** Corectați instrucțiunea `--raport`, mediana, interpretarea sursei [5] și sincronizați rezumatele și metadatele. Păstrați documentele istorice cu versiunea la care se referă.
4. **Dacă includeți analiza exploratorie**, folosiți paragraful din §6 și corectați categoriile, numitorul și limitele. Păstrarea ei într-o notă separată, cu trimitere din raport, este la fel de defensabilă.

**Ce mi-ar schimba verdictul.** După aceste corecturi aș spune „poate fi publicat acum”, cu limitele deja declarate și fără să cer o nouă rulare. Aș spune „nu încă” dacă numărătoarea centrală nu s-ar mai putea reproduce, dacă ar apărea o selecție nedeclarată a cazurilor care schimbă rezultatul sau dacă lucrarea ar păstra drept concluzie că raționamentul asigură răspunsuri finale corecte și previne invențiile. Pentru această ultimă afirmație ar trebui testate răspunsurile finale, inclusiv cu informația lipsă și cu întrebări care nu cer unealta. Dacă [a112][raspa112] ar fi încadrat „da”, s-ar schimba recomandarea pentru 9B. Verdictul de publicare al studiului descriptiv ar rămâne același dacă schimbarea este raportată corect.

**Limitele verificării mele.** Pot confirma ce este în fișiere și ordinea din Git. Nu pot reconstitui activitatea locală nesalvată, motivul intern al unei decizii a modelului, aplicarea efectivă a setărilor de către server sau ordinea în care fiecare evaluator a avut acces la informații. Nu am refăcut generările. Nu am efectuat o evaluare umană în orb sau o validare pe date noi. Versiunile nesalvate și lipsa amprentelor modelului, [R 610][R610], limitează repetarea exactă. Această evaluare este realizată de un instrument AI, separat de programele de analiză ale studiului.

### Cum se repetă verificarea independentă

Fișierul însoțitor `verificare_ae5ce2b.py` folosește biblioteca standard Python 3.10 sau mai nouă. Primește calea către copia integrală a versiunii evaluate. Citește fișierele și scrie rezultatele în consolă. Nu pornește serverul, nu descarcă modele și nu scrie în copia studiului.

```text
python verificare_ae5ce2b.py "CALEA_CĂTRE_COPIA_AE5CE2B"
```

Programul se oprește la o neconcordanță dintre date și verificările incluse. O parte din verificări folosesc rândurile exacte ale acestei versiuni. După o editare a raportului, pozițiile vor trebui actualizate. Interpretarea exemplelor, analiza limbii, istoricul Git, sursele externe și inspecția PDF-ului s-au făcut separat.

[R103-116]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L103-L116
[R209-224]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L209-L224
[R745]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L745
[R116]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L116
[R209]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L209
[R424-447]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L424-L447
[P75-117]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L75-L117
[P106]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L106
[R571]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L571
[R19]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L19
[R39]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L39
[R428]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L428
[P113]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L113
[P117]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L117
[R181]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L181
[R183]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L183
[R247]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L247
[R447]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L447
[P108-113]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L108-L113
[Foaie7-11]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L7-L11
[Foaie353-358]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L353-L358
[Foaie214-219]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L214-L219
[Foaie547-552]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L547-L552
[R140]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L140
[R447-453]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L447-L453
[R552]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L552
[Foaie700-705]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L700-L705
[Foaie1504-1509]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1504-L1509
[R126]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L126
[R150]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L150
[R453]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L453
[P131-135]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L131-L135
[N36-38]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L36-L38
[P135]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L135
[R132]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L132
[R259-260]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L259-L260
[R457-473]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L457-L473
[P91]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L91
[P113-117]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L113-L117
[P137]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L137
[R260]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L260
[R471]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L471
[R473]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L473
[R469]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L469
[N22-34]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L22-L34
[R477-490]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L477-L490
[P149-160]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L149-L160
[R318]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L318
[R486]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L486
[R529]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L529
[R490]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L490
[R486-488]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L486-L488
[N49]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L49
[R488]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L488
[E1-34]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L1-L34
[P1-147]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L1-L147
[P168-170]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L168-L170
[N60-61]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L60-L61
[R203]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L203
[R258]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L258
[P119]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L119
[P150-162]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L150-L162
[P150]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L150
[R199]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L199
[R494-512]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L494-L512
[P121-126]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L121-L126
[P139-142]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L139-L142
[P164-167]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L164-L167
[N90-108]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L90-L108
[R510]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L510
[N99]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L99
[P142]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L142
[P122]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L122
[N101]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L101
[N96-97]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L96-L97
[R498-512]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L498-L512
[R253-255]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L253-L255
[R264-275]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L264-L275
[R279-294]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L279-L294
[R304-332]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L304-L332
[R336-343]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L336-L343
[R347-358]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L347-L358
[R692-719]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L692-L719
[R360-400]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L360-L400
[R404-422]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L404-L422
[R257]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L257
[R386-396]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L386-L396
[R400]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L400
[R55]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L55
[R380]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L380
[R398]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L398
[R144-148]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L144-L148
[R228-247]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L228-L247
[R234]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L234
[R243]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L243
[R235]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L235
[R255]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L255
[P170]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L170
[Foaie1462-1467]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1462-L1467
[R238]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L238
[R237]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L237
[R146]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L146
[R324]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L324
[R15-21]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L15-L21
[R35-41]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L35-L41
[R162]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L162
[R15]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L15
[R35]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L35
[R17]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L17
[R37]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L37
[R356]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L356
[R600]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L600
[R51]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L51
[R520]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L520
[R273]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L273
[R289]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L289
[R449]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L449
[Foaie265-270]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L265-L270
[Foaie1673-1678]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1673-L1678
[R396]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L396
[R518-520]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L518-L520
[R624]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L624
[R535]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L535
[R443-445]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L443-L445
[R445]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L445
[R112]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L112
[R136]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L136
[R732-739]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L732-L739
[P133]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/PROTOCOL.md?plain=1#L133
[R451]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L451
[N88]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md?plain=1#L88
[R562]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L562
[R567]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L567
[R598]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L598
[R618]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L618
[R195]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L195
[R224]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L224
[R614]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L614
[R358]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L358
[R382]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L382
[R608]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L608
[R547-560]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L547-L560
[R620-624]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L620-L624
[R558]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L558
[R560]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L560
[E113]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L113
[R622-624]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L622-L624
[E68-131]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L68-L131
[E62]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L62
[E22-26]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L22-L26
[E58]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L58
[E15-18]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L15-L18
[E81]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L81
[Foaie3293-3298]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L3293-L3298
[E46]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L46
[E74]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L74
[E82]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L82
[E94]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L94
[E95]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L95
[E38]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L38
[E116]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L116
[E60]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L60
[E64-68]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/analiza_erori_ramase.md?plain=1#L64-L68
[R53]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L53
[R652]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L652
[R654]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L654
[R656]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L656
[R658]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L658
[R89]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L89
[R660]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L660
[R662]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L662
[R606]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L606
[R81]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L81
[R630]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L630
[R83]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L83
[R632]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L632
[R85]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L85
[R634]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L634
[R636]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L636
[R87]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L87
[R638]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L638
[R640]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L640
[R642]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L642
[R79]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L79
[R91]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L91
[R644]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L644
[R138]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L138
[R646]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L646
[R673]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L673
[R648]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L648
[R650]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L650
[R93]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L93
[README62-78]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/README.md?plain=1#L62-L78
[README49-57]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/README.md?plain=1#L49-L57
[README3-12]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/README.md?plain=1#L3-L12
[R522]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L522
[README40-47]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/README.md?plain=1#L40-L47
[CITATIONcff1-21]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/CITATION.cff#L1-L21
[zenodojson2-12]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/.zenodo.json#L2-L12
[zenodojson5]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/.zenodo.json#L5
[CITATIONcff11]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/CITATION.cff#L11
[R614-616]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L614-L616
[R49]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L49
[R144]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L144
[R3]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L3
[R13-15]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L13-L15
[R167]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L167
[R136-138]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L136-L138
[R177-181]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L177-L181
[R294]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L294
[R443]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L443
[R518]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L518
[R541-543]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L541-L543
[R551-554]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L551-L554
[R678]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L678
[R432-433]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L432-L433
[Foaie2412-2417]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L2412-L2417
[R430-441]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L430-L441
[R481-484]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L481-L484
[R666-686]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L666-L686
[R610]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/raport/raport_cand_modelul_nu_mai_cauta.md?plain=1#L610
[gitb98f0a4]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/b98f0a4c7baa151ab61e1616696b2d3655f8d9b7
[git4e6805e]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/4e6805e9fa1cac8d1d0abb28c0180c7d9f285d20
[gitae5ce2b]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede
[git4d48be8]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/4d48be8f47f98148788c8abb395611b4e194dd22
[git6582c29]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/6582c2922bc10b1ad26fe0fcf9b79930af01d922
[git657ba2d]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/657ba2da7379c14594bea0368202a9c8b8761608
[git0d4f10c]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/0d4f10c4d3e7c25e6fb42584723287510754e12f
[gitb2cade1]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/b2cade158ebef71b9cd4c998e3ea743490ba5413
[git287f909]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/287f909c3a9e3fe615b431557e7ff9ad9ea77672
[git6dbb11f]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/6dbb11f2963cf5483e4b02e7de39ad367895725d
[git3027c27]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/3027c27bccefb2ac416f7b85cab510c7eac7d443
[gitb1723c9]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/b1723c99f53558e8b56907aa01474b5170d5a0f4
[gitee9f610]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/ee9f61037dbef3f6344c4187285cf6c3921e14a9
[git8ba35e7]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/8ba35e7f0d98c00ce78a9b27fab9dd5f5387b2d9
[gitafe0393]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/afe03935e54df5dbf81b9bc8f84bbd88bb6bcddd
[git963700c]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/963700c212070162053aad97bc8d0c1fb74a03f8
[git74a062b]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/74a062bf139342c32c546eca6a019ea1bed1b390
[git4b35b05]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/commit/4b35b052b7e6a9435026b249474e656ec0dc1ea2
[raspa112]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L934-L939
[raspa046]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L353-L358
[raspa027]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L214-L219
[raspa069]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L547-L552
[raspa007]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L59-L64
[raspb019]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L2412-L2417
[raspa086]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L700-L705
[raspa179]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1504-L1509
[raspa133]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1089-L1094
[raspa243]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L2067-L2072
[raspa105]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L883-L888
[raspa257]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L2178-L2183
[raspa173]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1462-L1467
[raspa034]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L265-L270
[raspa202]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L1673-L1678
[raspb028]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L2475-L2480
[raspb149]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L3328-L3333
[raspb144]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md?plain=1#L3293-L3298
[codinstructiune_completa79-87]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/instructiune_completa.py#L79-L87
[codfara_unealta25-35]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/fara_unealta.py#L25-L35
[codinstructiune_completa44-49]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/instructiune_completa.py#L44-L49
[codcu_rationament19-24]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/cu_rationament.py#L19-L24
[codcu_rationament45-46]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/cu_rationament.py#L45-L46
[codanaliza_teste_4_654-55]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/analiza_teste_4_6.py#L54-L55
[codanaliza_teste_4_669-71]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/analiza_teste_4_6.py#L69-L71
[codanaliza_teste_4_630-46]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/analiza_teste_4_6.py#L30-L46
[codinstructiuni14-16]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/instructiuni.py#L14-L16
[codrepetare]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/scripts/repetare.py#L15-L30
[licente]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/LICENSES.md
[rezultatenoi]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/rezultate_testele_4_5_6.md
[fisa]: https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/ae5ce2b6c43e313cd5f7f6d467f4bf9b1eb81ede/note/citire_testele_4_si_6.md
