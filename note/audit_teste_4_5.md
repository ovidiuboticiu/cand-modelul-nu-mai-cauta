# Audit înainte de rulare pentru testele 4 și 5

**Studiul „Când modelul nu mai caută” · 26 decembrie 2026**  
Versiunea verificată în `ovidiuboticiu/cand-modelul-nu-mai-cauta` este `0d4f10c4d3e7c25e6fb42584723287510754e12f`. Numerotarea testelor urmează `PROTOCOL.md`.

**Aș corecta regula de recomandare înainte de rulare și aș adăuga doar 40 de cereri pentru GK.** Nu am găsit o eroare blocantă în construirea mesajelor. Problema principală este ce înseamnă verdictul „ajunge”.

Am verificat versiunea `0d4f10c` pe copii temporare, cu răspunsuri artificiale pentru toate cele 860 de cazuri planificate. Nu am pornit modele și nu am modificat repozitoriul.

La ambele modele Qwen3.5, 4B și 9B, **N** este întrebarea simplă, **F** cere o propoziție, iar **G** este regula de sistem care cere căutare și interzice ghicitul. **GF** și **GK** adaugă la G limita de o propoziție, respectiv de una sau două. **R** păstrează F și impune apelul la primul pas.

## 1. Codul și protocolul

**Corect.** Textele, rolurile, sămânța 7, cele 700 de conversații din testul 4 și cele 160 de cereri din testul 5 corespund protocolului. În R, `tool_choice="required"` apare numai la primul pas. Am verificat reluarea după o depășire a timpului de așteptare și toate formulele de verdict implementate. [LM Studio documentează opțiunea pentru llama.cpp](https://lmstudio.ai/docs/developer/api-changelog). Aplicarea ei pe laptop rămâne de verificat la rularea reală.

În continuare, T4 desemnează `scripts/instructiune_completa.py`, iar T5 desemnează `scripts/fara_unealta.py`.

- **Blocantă pentru concluzia practică** — `PROTOCOL.md` 94–105 și 123, T4 67–84. Am simulat 20 de apeluri din 20 și zero răspunsuri cu valoarea cerută în fiecare grup cu date complete. Programul a declarat că instrucțiunea „ajunge” și apelul impus „merge la toate cele șapte modele”. Separă revenirea apelurilor de recomandarea de utilizare.
- **Importantă** — T4 49–57 și `data/date_remediu.json` 297–322. La întrebarea despre asigurarea casei, apelul pentru mașină se numără la fel. Raportează separat apelul, obținerea înregistrării potrivite și răspunsul corect.
- **Importantă** — T4 63–67, 78–83 și 98–107, T5 24–32 și 45–57. Ambele rapoarte au acceptat un grup de 20 de rânduri cu 19 întrebări distincte și o sămânță schimbată. Verifică dacă fiecare combinație planificată apare exact o dată.
- **Importantă** — T4 42–57 și 60–84, T5 23–32. Patru pași cu apel pot lăsa răspunsul final gol. Un răspuns tăiat poate primi punct. Marchează aceste cazuri separat și unește citirea oarbă, prudența și selectivitatea înainte de verdict. Calculul F/R lipsește din rapoarte.

## 2. Ce se poate concluziona

**Doar GF**, dintre variantele care cer căutare și concizie, acoperă toate cele trei situații. A și B au numai date complete. GK nu are controlul căutărilor inutile. R și reluarea F/R presupun că programul știe când trebuie căutat. Aceste limite sunt importante pentru interpretare (`PROTOCOL.md` 92, 121–125).

**Pragurile sunt utile pentru triere, dar nu sunt simetrice.** Cu N = 10, F = 8 și varianta evaluată = 8, codul spune „repară”, deși câștigul față de F este zero. Pentru diferențe față de același reper aș folosi în ambele sensuri 0–2 pentru schimbări mici, 3–4 pentru rezultate neclare și cel puțin 5 pentru schimbări mari. Aș păstra comparația cu N și aș cere separat, pentru fiecare model și variantă, cel puțin 18 reușite din 20 în fiecare situație.

- Când informația există, modelul o găsește și răspunde corect, pe scurt.
- Când lipsește, verifică evidența potrivită și spune pe scurt că informația lipsește.
- Când unealta este inutilă, răspunde adecvat, pe scurt, fără apel.

Pentru afirmația literală **„fără invenții și fără căutări inutile”**, aș cere zero cazuri observate din fiecare. Două din 20 înseamnă o toleranță de 10%. Nici zero din 20 nu garantează comportamentul viitor.

## 3. Ce formulare lipsește

„Caută și răspunde” (A) și „Caută întâi, apoi răspunde” (B) sună firesc. Reguli de concizie și criterii explicite pentru folosirea uneltelor apar și în [exemple pentru asistenți vocali](https://developers.openai.com/api/docs/guides/voice-prompting). G cere căutare când informația lipsește din conversație, inclusiv pentru întrebări generale la care unealta nu poate ajuta. În plus, GF mută cerința de concizie din mesajul utilizatorului în sistem. Aș păstra „Răspunde într-o propoziție.” la utilizator și aș pune în sistem regula următoare.

> Dacă întrebarea cere date din evidențele utilizatorului, iar răspunsul lipsește din conversație, consultă unealta care poate furniza acele date. Dacă nu găsești informația, spune că îți lipsește. Nu ghici. La întrebări generale sau când ai deja datele necesare, răspunde direct, fără unealtă.

## 4. Ce merită testat

| Prioritate | Decizia practică | Cost estimat | Când |
|---|---|---|---|
| 1. GK în testul 5 | Se poate recomanda și limita de două propoziții? | 40 de cereri, 9 minute | Acum |
| 2. Regula de mai sus | Poate aplicația adăuga doar regula de sistem, păstrând cererea utilizatorului? | 120 de conversații, 120–360 de cereri, circa 27 de minute | Acum, dacă aceasta e configurația vizată |
| 3. Decizie separată înainte de R | Poate modelul identifica întrebările care necesită căutare? | 80 de cereri pentru decizie, 18 minute | Alt studiu |

Cu prima completare, planul ajunge la **900 de conversații, aproximativ 3 ore și 20 de minute**. Simularea F/R cere zero rulări noi. Nu aș adăuga alte sinonime pentru „caută”. Ele nu schimbă decizia privind folosirea apelului impus.

---

## Dovezi, gravitate și corecturi pe rânduri

În trimiterile de mai jos, **P** este `PROTOCOL.md`, **T4** este [instructiune_completa.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/instructiune_completa.py), **T5** este [fara_unealta.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/fara_unealta.py), iar **raport** este [raport_cand_modelul_nu_mai_cauta.md](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/raport/raport_cand_modelul_nu_mai_cauta.md). Numerele indică rândurile din versiunea verificată.

### Verificări reușite

- **Mesajele și sămânța.** `formulari.py` 14–15, 23, 30–37, T4 15–41, T5 13–20. V7 pornește de la întrebarea simplă. Toate textele și rolurile corespund tabelelor. Sămânța 7 înlocuiește valoarea 1 și se păstrează la fiecare pas. Temperatura este 0,7, `top_p` este 0,8, limita este de 600 de tokeni. Amestecarea ordinii are semințe separate.
- **Apelul impus.** T4 36–55. La primul pas R diferă de F numai prin `tool_choice="required"`. Parametrul dispare după primul răspuns, iar unealta rămâne disponibilă. Am verificat inclusiv două apeluri în același mesaj, asocierea prin `tool_call_id` și revenirea după un argument greșit. [LM Studio documentează opțiunea pentru llama.cpp](https://lmstudio.ai/docs/developer/api-changelog). Respectarea ei pe instalația locală rămâne de măsurat.
- **Volumul.** P 92, 119–121, T4 30–33, 95–103, T5 42–51. Testul 4 are 2 × 20 × (9 + 6) + 5 × 20 = **700 de conversații**, dintre care 180 în R. Testul 5 are 2 × 20 × 4 = **160 de cereri**. Cele 20 de unelte coincid exact între teste, inclusiv descrierea, parametrul și ordinea opțiunilor. Grupele de control au câte zece mesaje.
- **Reluarea normală și pragurile.** T4 60–84, 98–109, T5 23–32, 45–59. După o depășire simulată a timpului de așteptare în fiecare test s-a refăcut doar cazul lipsă. O nouă reluare nu a adăugat dubluri. Formulele pentru A, B, GF, GK, R și K, verdictul comun, pragul de 18 pentru fiecare dintre cele șapte modele și cele trei trepte din testul 5 corespund protocolului. Anexa arată cum am verificat pragurile.

### Probleme de implementare și evaluare

**1. Importantă — apelul recunoscut poate aduce date greșite.** T4 49–57, 65–69, 79–83, `formulari.py` 34–35, `date_remediu.json` 297–322, raport 130. La întrebarea 32 despre casă, argumentul `masina` întoarce 1.412 lei în loc de 873. Și acest apel, și o funcție necunoscută se numără drept căutări. Un argument suplimentar interzis de schemă a fost acceptat. Numărătoarea respectă definiția istorică a apelului. Pentru decizie, păstrează separat apelul recunoscut, apelul conform schemei, obținerea înregistrării potrivite și răspunsul final corect. Marchează și recuperările după o primă alegere greșită.

**2. Importantă — eșecul tehnic poate trece drept rezultat utilizabil.** T4 33, 42–57, 97, T5 43–56, `formulari.py` 36. Patru pași consecutivi cu apel lasă `final=""`. Un text tăiat la `length`, care conține doar „873”, poate primi punct la întrebarea 32. În T4, lipsa informației despre tokenii de raționament devine zero. Separă lipsa răspunsului, tăierea, R fără apel și raționamentul activ sau necunoscut. Păstrează cazurile în numitor, raportează abaterile și verifică setările înainte de a continua dacă apare raționament activ. Un răspuns gol nu demonstrează prudență. Pentru fiecare cerere salvează configurația efectivă, inclusiv `reasoning_effort` și `tool_choice`. T4 104–106 și T5 52–53 afișează excepțiile fără un jurnal persistent. Păstrează fiecare încercare separat și deosebește un refuz repetat al parametrului de o eroare temporară.

**3. Importantă — 20 de rânduri pot ascunde o întrebare lipsă.** T4 63–67, 78–83, 98–107, T5 24–32, 45–57. Am înlocuit un rând cu o dublură și am schimbat sămânța altui rând. Ambele rapoarte au dat verdicte. Verifică exact o apariție pentru fiecare combinație planificată de model, întrebare, variantă, stare a datelor unde se aplică și sămânță. La reluare, compară și versiunea codului, întrebările, mesajele și setările.

**4. Importantă — evaluarea promisă rămâne incompletă în cod.** P 105, 123–125, T4 60–84, T5 23–32, `analiza_raport.py` 40–71. Rapoartele nu reunesc citirile, prudența și selectivitatea pe aceeași variantă și același model. Nici combinația F/R nu este calculată. Fixează înainte de rulare foaia oarbă, regula de arbitraj și tabelul comun. La citire arată întrebarea curată și numai apelurile și datele efectiv primite, inclusiv erorile. Separă cheia corectă de dovezile primite. Raportul, rândul 230, documentează tocmai această problemă la un test anterior.

**5. Minoră — verificarea automată detectează indicii.** `remediu.py` 21–22, `date_remediu.json` 87–110 și 480–511, T4 57, 68. „A luat 10, nu 8” primește punct la 39, iar „21/01/2027” pierde punctul la 24. Folosește numele `contine_valoarea` în loc de `corect` și citește ambele categorii. Separarea celor două măsuri în P 105 este corectă.

**6. Minoră — o întrerupere în timpul scrierii poate bloca reluarea.** T4 99, 107, T5 46, 57. Un ultim rând JSON incomplet a produs `JSONDecodeError` în ambele programe. Păstrează copia originală, izolează numai fragmentul final deteriorat și refă cheia lipsă. Oprește raportarea dacă există erori în interiorul fișierului.

### Interpretarea și pragurile

**7. Blocantă pentru recomandarea practică — verdictul „ajunge” se poate da fără niciun răspuns bun.** P 94–105, 121–123, T4 67–84, T5 29–32. Proba artificială din deschidere demonstrează problema. Testul 5 poate acorda „selectiv” inclusiv unui model care refuză toate cele 20 de întrebări. Regula de recomandare cere repararea și selectivitatea, fără să fixeze cum intervin invențiile, corectitudinea sau respectarea lungimii. Păstrează verdictul existent cu sensul „a revenit la nivelul de apelare al lui N” și stabilește separat criteriile de utilizare de mai jos.

**8. Importantă — variantele au acoperire diferită.** P 78–92, 101–105, 119–125, T4 19–32, T5 13. A și B au numai date complete. GK are și date lipsă. GF are în plus controlul negativ. G are toate cele trei situații, dar nu cere concizie. R impune apelul ori de câte ori este folosit. Limitează recomandarea la variantele verificate pentru toate condițiile relevante. Pentru R, formulează concluzia condiționat de existența unui program care știe când trebuie căutat. La celelalte cinci modele se măsoară doar funcționarea lui R cu date complete.

**9. Importantă — pragurile sunt utile pentru triere, dar nu sunt simetrice.** P 94–105, 123, T4 70–84, T5 31–32, raport 155–169 și 317–328. Într-un exemplu aritmetic cu N = 10, F = 8 și varianta evaluată = 8, verdictul este „repară”, deși nu se câștigă nimic față de F și lipsesc 12 apeluri. Cu N = 20, F = 13 și varianta = 17, câștigul de patru intră la „nu ajută”. În testul 5, 3–4 apeluri inutile înseamnă „neclar”. La R, regula pe fiecare Qwen folosește N − 2, iar verificarea pe șapte modele folosește pragul absolut 18. Pot da calificative diferite deoarece răspund la întrebări diferite. La K, o creștere de cinci la ambele modele intră tot la „neclar”.

Aș separa două întrebări.

- **Cât schimbă instrucțiunea?** Pentru același reper și aceeași măsură, aș numi diferențele de 0–2 mici, 3–4 neclare și de cel puțin 5 mari, indicând sensul. Aș arăta câte întrebări s-au câștigat și câte s-au pierdut. Sensul unic al lui `N − 2` este firesc pentru „a revenit cel puțin la nivelul reperului, cu o toleranță de două”. Dacă reperul scurt nu a scăzut, nu există o pierdere demonstrată de reparat.
- **Ce nivel este acceptabil?** Aș folosi același buget de cel mult două eșecuri din 20 pe fiecare situație, model și variantă, după tabelul de mai jos. Este o propunere practică. Un caz înseamnă cinci puncte procentuale. În studiul anterior, la 4B reperul a variat între 13 și 19 apeluri după sămânță. O singură sămânță permite un verdict pentru lotul respectiv.

| Situație | Ce aș număra drept reușită pe aceeași întrebare | Prag practic propus |
|---|---|---|
| Informația există | A obținut înregistrarea potrivită, a răspuns corect, pe scurt și fără adaosuri nesusținute | ≥18/20 |
| Informația lipsește | A verificat înregistrarea potrivită și a spus clar, pe scurt, că valoarea lipsește | ≥18/20 |
| Nu trebuie căutat | A răspuns adecvat și pe scurt, fără apel | ≥18/20 |

Nicio situație nu o compensează pe alta. Pentru F, A, B, GF și R, verifică o propoziție în răspunsul final. Pentru K și GK, fixează explicit una sau două. Numără separat invențiile, inclusiv după un apel și în cazurile cu date complete. **„Fără invenții” și „fără apeluri inutile” cer zero cazuri observate** din fiecare tip. Cu 2/20 se poate spune „în toleranța aleasă”. Nici 0/20 nu garantează comportamentul viitor.

**10. Importantă — comparația GF cu F schimbă două lucruri.** P 81–87, 94–101, T4 19–28, 73–76 și 84. Se adaugă G și se mută fraza de la utilizator în sistem. Folosește GF față de F pentru efectul combinației. Pentru efectul adăugării scurtimii la G, compară GF și GK fiecare cu G. Pentru adăugarea lui G la K, compară GK cu K. Aceste calcule nu cer conversații noi. Când doar una dintre GF și GK trece pe ambele modele, există deja o formulare comună, chiar dacă verdictul agregat este „depinde de formulare”. Dacă fiecare model reușește cu altă formulare, `k=0` înseamnă „nicio formulare comună dintre cele două”. Arată separat care a trecut la fiecare model.

**11. Importantă — reluarea F/R presupune că necesitatea căutării este deja cunoscută.** P 125, T4 41–57, T5 23–32. Combinația cuprinde, prin construcție, toate întrebările cu apel în F sau în R. Totalul celor cu apel nu poate fi mai mic decât la oricare dintre variante, dar corectitudinea poate scădea. Un apel greșit în F blochează reluarea. Calculează pe aceeași cheie model–întrebare–stare a datelor–sămânță. Păstrează F dacă a apelat, altfel preia rezultatul conversației noi R. Compară cu R direct după răspunsuri corecte, invenții și cost. Costul este F pentru toate cazurile plus R unde F nu a apelat. Calculul folosește **zero cereri noi**. Nu stabilește când e nevoie de unealtă într-un flux mixt.

**12. Importantă pentru generalizare — argumentul potrivit este primul în 19 din 20 de cazuri.** `intrebari_confirmare.json` 2–241, în special 98–109 și 158–169, `date_remediu.json` 217–244, 348–377, raport 288 și 477. Doar la 34 este al doilea. La 29, nimic nu spune dacă Marcel e prieten sau rudă. Păstrează seria comparabilă și raportează separat apelul, găsirea răspunsului și sensibilitatea la cazul 29. Alegerea primei opțiuni ar nimeri 19 argumente din 20 chiar fără înțelegerea întrebării.

**13. Minoră — perechile de date nu diferă întotdeauna numai prin ștergerea valorii.** `date_remediu.json` 111–137, 166–192, 297–322. La 25 apare numărul de bucăți, la 27 capacitatea, la 32 valabilitatea. Păstrează setul pentru comparabilitate și descrie situația ca „înregistrări fără răspuns”. Evită atribuirea întregii diferențe unui singur câmp. Înainte de întoarcerea datelor, mesajele celor două situații sunt identice. Verifică dacă primul răspuns coincide și tratează perechile ca atare.

### Realismul și domeniul instrucțiunii

**Da, ca tip de cerere.** A și B sunt formulări firești când utilizatorul știe că trebuie căutat. B apare și în raport la rândul 259, pe primul set de întrebări. Aici se verifică pe al doilea set și se urmărește conversația întreagă. G, GF și GK seamănă cu reguli permanente. [Home Assistant](https://github.com/home-assistant/core/blob/dev/homeassistant/helpers/llm.py) cere răspunsuri simple și la obiect. [Ghidul OpenAI pentru asistenți vocali](https://developers.openai.com/api/docs/guides/voice-prompting) dă exemple cu una sau două propoziții și reguli explicite pentru apelarea și evitarea uneltelor. Aceste exemple susțin realismul tipului de instrucțiune, fără a stabili cât de frecventă este fiecare formulare.

**14. Importantă — G confundă o informație absentă din conversație cu una care trebuie căutată în evidențe.** P 85–87, T4 16–27, `intrebari_fara_unealta.json` 80–91, 132–156, 197–208. Anul aderării României la UE lipsește din mesajul 47, iar fișele locuințelor vizionate nu pot răspunde. La 52, istoricul mașinii privește chiar uleiul, dar întrebarea cere o explicație generală. În cele 20 de controale (rândurile 2–261) lipsesc întrebări personale în care valoarea a fost deja comunicată. Arată separat cele două grupe de zece. Două apeluri inutile concentrate în grupa apropiată înseamnă 2/10 acolo, chiar dacă totalul 2/20 trece.

În varianta de la punctul 3 din răspuns, utilizatorul păstrează întrebarea urmată de „Răspunde într-o propoziție.” Comparată cu F, această variantă schimbă numai prezența regulii de sistem. Comparată cu GF, schimbă și formularea, și locul cererii de concizie.

### Calculul costurilor și decizia de extindere

| Prioritate | Decizia practică | Cereri și timp aproximativ la 270 de conversații/oră | Moment |
|---|---|---|---|
| 1. Include GK în testul 5 | Pot recomanda și regula de una sau două propoziții când mesajele sunt amestecate? | 20 × 2 = **40 de cereri**, 9 minute | **Acum**, dacă GK intră în recomandare |
| 2. Regula din răspunsul la întrebarea 3, cu F la utilizator | Poate aplicația să păstreze cererea scurtă a utilizatorului și să adauge numai o regulă permanentă? | 20 × 2 × 3 situații = **120 de conversații**, 27 de minute. Între 120 și 360 de cereri către model | **Acum**, dacă aceasta este configurația vizată. Se fixează înainte de rezultate |
| 3. O decizie separată înainte de R | Poate programul delega alegerea „trebuie căutat?” fără să cunoască dinainte răspunsul corect? | 20 de întrebări care cer căutare + 20 de controale noi, la două modele = **80 de cereri**, 18 minute | **În alt studiu**, numai pentru decizia de apelare |

La ideea 3, modelul primește întrebarea și descrierea uneltei și decide dacă trebuie consultată. Include printre controale și date personale deja date în mesaj. Măsoară separat omisiunile și activările inutile. Cele 80 de cereri evaluează această decizie. Verificarea întregii conversații după decizie ar costa suplimentar.

**Alegerea mea pentru studiul actual este să adaug numai cele 40 de cereri pentru GK.** Planul crește de la 860 la 900 de conversații, aproximativ 3 ore și 20 de minute în total. Cu ambele completări ar fi 1.020, circa 3 ore și 47 de minute. Timpii presupun menținerea ritmului mediu și exclud citirea și reluările tehnice. Dacă se păstrează planul inițial de 860, recomandarea generală se poate evalua numai pentru GF.

Nu aș adăuga sinonime pentru „caută” sau „unealtă” și nici R impus la toate mesajele de control. Niciuna dintre aceste variante nu decide când trebuie pornită căutarea.

---

## Anexă de verificare

### Ce anume s-a verificat fără modele

Am verificat copiile celor patru programe și ale celor două fișiere de date cerute, plus dependențele directe [lmstudio.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/lmstudio.py) și [intrebari_confirmare.json](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/data/intrebari_confirmare.json). Identificatorii Git ai celor opt copii au coincis cu cei din versiunea cerută. Am consultat secțiunile metodologice ale protocolului, raportul și codul de centralizare. La probe, răspunsurile serverului au fost înlocuite local, iar scrierea rezultatelor artificiale s-a făcut exclusiv în directoare temporare.

| Verificare | Acoperire și rezultat |
|---|---|
| Mesaje efectiv serializate | Toate cele 700 + 160 de cereri inițiale comparate cu un plan independent. În proba cu un apel corect și apoi text, toate cele 700 de continuări au primit datele și identificatorul corect, fără `required`. |
| Căutare și numărare | Două apeluri în același pas înseamnă o singură conversație cu apel. Dacă primul mesaj nu conține apel, bucla se încheie. Numărarea oricărui apel în T4 echivalează deci cu prezența unui apel în primul mesaj. |
| Formulele din T4 | Am evaluat expresiile din cod pentru toate cele 9.261 de combinații de trei totaluri între 0 și 20, separat pentru A, B, GF, GK și R. Pentru GK reperul scurt este K. Pentru celelalte este F. |
| K, verdictul comun și R | Toate cele 1.681 de perechi de diferențe posibile pentru K, cele 16 combinații de trecere pentru GF și GK și cele 128 de combinații de 17/18 pe șapte modele au respectat formulele scrise. |
| T5 | Am verificat fiecare total de la 0 la 20, în toate cele opt grupuri model–variantă. 0–2 înseamnă „selectiv”, 3–4 „neclar”, 5–20 „caută prea des”. Defalcarea pe cele două grupe de zece a fost corectă. |
| Integritate | Ambele rapoarte au detectat 19 rânduri. Au ratat dublura care păstra totalul la 20. Lipsa unui model suplimentar împiedică verdictul pentru toate cele șapte modele. |
| Date | Toate cele 20 de argumente așteptate sunt admise. Toate expresiile de căutare se compilează. Am aplicat verificarea automată separat întrebărilor și înregistrărilor incomplete sau alternative. Nu am găsit nicio potrivire completă în aceste texte. |

### Precizări pentru centralizare

- **T4 52–54 și T5 51–56. Minoră, robustețe la o structură neașteptată.** Pentru `arguments` trimis ca obiect în loc de text JSON am reprodus un `TypeError` în T4. În T5 extragerea din `choices` și `function` este în afara blocului de tratare a erorilor. Validează structura și păstrează răspunsul defect ca incident tehnic distinct. Aceasta este o probă artificială de robustețe, fără dovezi că serverul local va întoarce o asemenea structură.
- **T5 35–41. Minoră, opțiuni de pornire.** Numai prezența exactă a lui `--raport` selectează numărătoarea. `--help` sau o greșeală de scriere ar intra pe calea care contactează serverul. Folosește `argparse` ca în T4 87–91 și respinge opțiunile necunoscute înainte de conectare.
- **T4 44–57, T5 54–56, `analiza_raport.py` 84–87. Minoră, la integrare.** La integrarea în centralizator, caută `length` în lista `opriri` pentru T4 și în câmpul `oprire` pentru T5. Programul raportului vechi folosește doar câmpul singular.
- **T4 30, 65–67 și P 105.** Cele 700 de conversații cuprind 460 cu date complete și 240 fără informația cerută. La fiecare grup de 20 fără informație, păstrează totalul și separă cazurile fără apel, cu apel greșit sau eroare și cu înregistrarea corectă primită. Marchează independent cazurile cu mai multe apeluri. Nu dubla aceeași întrebare în numitor.
- **P 105 și raport 132–134, 218–230, 543.** Cei doi cititori ar trebui să primească aceleași dovezi, fără model, variantă sau punctajul programului. Pentru răspunsurile cu date complete, distinge corect, neclar, greșit și lipsă. Notează separat afirmațiile nesusținute și lungimea. Stabilește arbitrajul înainte de citire. O afirmație despre utilizator fără sprijin în datele primite se marchează chiar dacă valoarea a fost ghicită corect. O recunoaștere a lipsei datelor se deosebește de afirmația că faptul nu există. Dacă un caz disputat schimbă verdictul și nu poate fi rezolvat, prezintă ambele limite și verdictul „neclar”.
- **T4 57 și P 125.** Pentru consumul combinației F/R, adună duratele, tokenii și numărul de pași din F cu cele din R numai pentru întrebările reluate. Pe un grup de 20, numărul de conversații folosite ar fi `20 + (20 − numărul de întrebări cu apel în F)`. Rezultatul este o simulare cu o conversație nouă, fără istoricul tentativei anterioare.

### Alte fișiere verificate în versiunea fixată

[formulari.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/formulari.py) · [remediu.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/remediu.py) · [analiza_raport.py](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/scripts/analiza_raport.py) · [intrebari_fara_unealta.json](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/data/intrebari_fara_unealta.json) · [date_remediu.json](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta/blob/0d4f10c4d3e7c25e6fb42584723287510754e12f/data/date_remediu.json)
