# Oprește cererea de concizie folosirea uneltelor? Ce s-a publicat

25 decembrie 2026.

Nu am găsit nicio lucrare care să măsoare dacă o cerere obișnuită de concizie („Răspunde într-o propoziție”) face modelul să nu mai cheme unealta și să inventeze răspunsul. Bucățile din jur sunt însă publicate, iar una dintre lucrări e foarte apropiată. Rezultatul nostru le leagă; nu descoperă fiecare bucată.

## Cel mai apropiat rezultat

O cerință de formă poate opri complet uneltele, chiar când modelul știe să le folosească. [Li, Zhang și Lv 2026](https://doi.org/10.48550/arXiv.2606.25605) (preprint) au impus răspunsului o schemă JSON și apelurile au scăzut de la 100% la 0% la toate modelele cu ponderi deschise încercate, inclusiv două Qwen3.5 mari; GPT-5.4-mini nu a fost afectat. Deosebirea esențială e cauza: acolo schema interzice tehnic caracterul cu care începe apelul la Qwen. La noi răspunsul final nu are nicio schemă impusă (doar argumentele uneltei au una, ca la orice unealtă), ci doar o propoziție în limbaj obișnuit, deci explicația lor nu ni se potrivește. Au descris și răspunsuri care simulează căutarea, dar fără să le numere. Matricea principală are cinci repetări pe condiție.

Remediul lor seamănă cu sfatul nostru: întâi uneltele, fără nicio cerință de formă, apoi un al doilea pas care dă răspunsului forma dorită.

## Formularea schimbă decizia de a chema unealta

Decizia depinde de cuvinte, inclusiv la exact modelele noastre. [Gong și colab. 2026](https://doi.org/10.48550/arXiv.2610.09624) (acceptată la NeurIPS 2026) au studiat șapte modele, între care Qwen3.5 4B și 9B: verbele de analiză („discută”, „examinează”) scad apelurile, cele de execuție nu. La ei se schimbă ce se cere modelului să facă; la noi întrebarea rămâne aceeași și se schimbă doar cum să arate răspunsul. Concizia nu a fost testată, iar conținutul răspunsurilor fără apel nu a fost evaluat. Mecanismul lor e o ipoteză bună și pentru rezultatul nostru, dar nu îl demonstrează.

Tendința de a chema unelte se poate și regla din interior: [Chen și colab. 2026](https://doi.org/10.48550/arXiv.2608.25198) (preprint) o cresc și o scad fără să schimbe cererea. Nici ei nu au încercat cerințe de concizie.

O instrucțiune de stil poate schimba și acțiunile, nu doar textul. Într-un test publicat pe [blogul lui Baruffaldi](https://stuckinalocalminima.com/blog/2026/caveman/) (900 de încercări de programare), un stil foarte scurt a scăzut apelurile cu 19,7% la Claude Code și cu 2,7% la Codex. Diferența dintre agenți seamănă cu diferența noastră dintre familii. Nu a măsurat invențiile și nu e o lucrare evaluată.

## Concizia și invențiile

Legătura dintre răspunsul scurt și greșeli era cunoscută, dar fără unelte. În [Phare, Le Jeune și colab. 2025](https://doi.org/10.48550/arXiv.2505.11365) (preprint), 11 din 17 modele au fost sensibile la cererea de concizie, cu scăderi de până la 20%. Testul privea întrebări cu premise false. Phare are și o probă cu unelte, dar lucrarea nu spune că ar fi încercat concizia acolo. [Kartáč, Lango și Dušek 2026](https://doi.org/10.48550/arXiv.2603.20133) (preprint) au încercat și o limită de două propoziții în dialoguri cu unelte, însă rezultatele uneltelor erau deja în conversație; au măsurat corectitudinea răspunsului, nu apelurile.

## Unealta sărită și rezultatul inventat

Separarea celor două comportamente nu e o noutate. [Gurram 2026](https://doi.org/10.48550/arXiv.2604.16706) (preprint) măsoară, pe modele diferite, câte rulări nu cheamă unealta și câte pretind totuși un rezultat: de la 0% la 42,5%. Cele două merg de obicei împreună (corelație 0,88). Gemma E4B, care la noi aproape niciodată nu caută și aproape niciodată nu inventează, ar fi o excepție interesantă. Autorul atribuie cea mai mare parte modului în care programul lui citea răspunsurile, nu cererii.

[Soni 2026](https://doi.org/10.48550/arXiv.2607.04686) (atelier ICML 2026) numără separat uneltele sărite: Qwen3.5 9B le sare în 26,5% din sarcinile care le cer. Formularea a fost aceeași peste tot, iar ce scrie modelul când sare unealta nu e numărat ca invenție.

Un model poate greși și după ce a căutat. [Malkani 2026](https://doi.org/10.48550/arXiv.2612.26750) (preprint, un singur autor) a schimbat doar ce întoarce unealta de căutare, la 150 de întrebări și opt configurații, între care Qwen3.5 4B și 9B locale. Când dovada lipsea, dar unealta întorcea texte care păreau normale, 4B a răspuns totuși în 30,0% din cazuri, iar 9B în 36,0%; la o eroare vizibilă, în 0,7% și 4,7%. Cu raționamentul pornit, 9B găzduit în cloud a scăzut de la 52,0% la 12,7%. Verificarea automată că răspunsul apare în textele primite a lăsat să treacă 42,0% dintre aceste cazuri. Instrucțiunea lui cerea mereu și căutarea, și doar răspunsul, fără altceva; nu a încercat-o fără cererea de scurtime și nu spune de câte ori modelele au sărit unealta în total. De aceea susține testul nostru cu informația lipsă, dar nu răspunde la întrebarea despre concizie.

Efectul poate merge și invers: la [Paturi și colab. 2026](https://doi.org/10.48550/arXiv.2609.14157) (preprint), simpla prezență a unei unelte inutile face modelele să refuze întrebări la care știau răspunsul.

## Ce rămâne al nostru

Contribuția care se poate susține: o cerere de concizie în limbaj obișnuit, fără nicio constrângere tehnică, aproape oprește căutarea la Qwen3.5 4B și 9B, iar răspunsurile inventate cresc. La patru dintre celelalte cinci modele scăderea nu atinge pragul stabilit (la Ministral 8B e neclară, de la 10 la 7); Gemma E4B a căutat o singură dată și fără frază, deci nu putea arăta o scădere. Varianta „După ce ai rezultatul, răspunde într-o propoziție.” nu repară problema la Qwen. „Aproape oprește” se spune doar despre cererea unei singure propoziții; „Răspunde scurt.” înjumătățește apelurile, 16 din 40 față de 32.

Nu se poate susține că noi am descoperit:

- că forma cerută poate opri uneltele;
- că formularea schimbă decizia de a chema o unealtă;
- că răspunsurile scurte cresc greșelile;
- că un model poate pretinde un rezultat fără să fi chemat unealta.

**Acoperire:** căutarea s-a făcut pe web, nu direct în arXiv, deci pot lipsi lucrări din ultimele săptămâni. Cifrele citate în raport au fost verificate pe 26 decembrie 2026 în textul integral al lucrărilor. „Nu am găsit” nu înseamnă că nu există.
