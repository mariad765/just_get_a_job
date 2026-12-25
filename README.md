# Just Get a Job

**Platformă inteligentă de pregătire și simulare a interviurilor tehnice**  
Job_catchers · Analiza și Modelarea Sistemelor Software (AMSS) · 2026/2027 · versiunea 0.4

Antonie Chirilus și Maracine Constantin-Razvan (grupa 406), Turculeț Alexandru-Ioan și Dobre Maria-Adina (grupa 408).

## Sinteză

Ana se pregătește pentru un interviu de programare. Spune că „un index ajută mereu”. O simulare utilă îi arată unde a generalizat și îi propune să compare două interogări. Pentru a explica observația, păstrăm împreună cerința postului, întrebarea, criteriul ales înaintea interviului și răspunsul Anei.

| Criteriu din barem | Puncte | Ce se poate verifica în capitol |
|---|---:|---|
| [Formularea problemei și cerințe](#problema) | 1,2 | Beneficiari, obiective și limite clare, cerințe verificabile, ipoteze și întrebări deschise explicite, exemple de acceptare și efectul schimbării unei cerințe. |
| [Modelarea domeniului](#domeniu) | 1,2 | Concepte, identități, relații și reguli coerente cu problema, exemple care verifică distincțiile importante, justificarea alegerilor față de alternative. |
| [Contracte și invarianți](#contracte) | 1,2 | Obligații și garanții ale operațiilor importante, reguli care trebuie să rămână adevărate, verificări și contraexemple legate de cerințe. |
| [Stare și comportament](#stare) | 1,2 | Comportamente și tranziții permise, condiții și efecte, scenarii normale și excepționale care verifică modelul, concordanță cu regulile domeniului. |
| [Responsabilități, coeziune și cuplare](#decizii) | 1,2 | Cine răspunde de fiecare decizie sau comportament important, justificarea grupării responsabilităților, a dependențelor și a interfețelor, prin alternative și prin consecințele unei schimbări. |

**Deciziile centrale.** Versiunea fixă a profilului permite explicarea unui raport după schimbarea rolului. Poziția întrebării previne consumarea accidentală a două întrebări la o retrimitere. Rezervarea înainte de apel protejează bugetul chiar când furnizorul răspunde târziu. Un plan de trei întrebări simplifică verificarea, dar trebuie revizuit dacă introducem clarificări intermediare.

**Rezultate și limite.** Modelul explorează 12 stări abstracte și 93 312 secvențe de buget. Cele 22 de teste automate includ o sesiune prin serverul web. În browser am verificat două dimensiuni de ecran. Rămân de decis retenția datelor, calitatea pedagogică și tarifele furnizorului. Contribuțiile individuale trebuie confirmate de echipă.

[Pornește demonstrația](#demo) · [Glosar](#glosar) · [Trasabilitate și verificări](#probe) · [Revizuiri](#revizuiri) · [Contribuții](#echipa)

<a id="demo"></a>
## Demonstrație web în Docker

**Direct din GitHub, fără descărcare pe calculator.** Dacă ai acces la GitHub Codespaces, deschide meniul **Code → Codespaces → Create codespace on main**. În terminalul acelui mediu rulează comanda de mai jos. În fila **Ports**, deschide portul 8765 în browser și păstrează vizibilitatea privată. Codespaces necesită cotă disponibilă. Oprește mediul după utilizare.

**Pe un calculator cu Docker și Docker Compose**, aceeași comandă se rulează în directorul proiectului.

```sh
docker compose up --build -d
```

Local, deschide [pagina de interviu](http://127.0.0.1:8765). Dacă portul este ocupat, schimbă variabila PORT din [configurația Compose](compose.yaml). În container serverul ascultă pe 8080. Docker mapează acest port pe interfața locală a gazdei.

1. Alege Backend sau Frontend. Selectează nivelul Junior, Mid (intermediar) sau Senior și programul Full-time (normă întreagă) sau Part-time (normă parțială). Încarcă un CV PDF cu text selectabil, de maximum 2 MiB. Verifică lista extrasă sau introdu manual competențele. Alternativ, folosește exemplul fictiv.
2. Pentru Backend scrie „Un index ajută mereu”. Reîncarcă pagina după confirmare. Ar trebui să vezi întrebarea 2.
3. Răspunde la celelalte două întrebări. Raportul arată termenii găsiți și propune exerciții. Încearcă și o simulare fără competențe comune sau abandonează una activă.
4. Pentru verificări și oprire folosește comenzile de mai jos.

```sh
docker compose exec interviu python model.py
docker compose down
```

**Ce simulează pagina.** [Interfața](index.html) și [serverul](server.py) folosesc [un furnizor local determinist](simulare.py). Cele 12 combinații de profil au planuri distincte. Nivelul schimbă dificultatea, iar pentru normă parțială o întrebare tratează colaborarea asincronă. Întrebările pe competențe comune apar primele. Fără potrivire, pornirea este refuzată. Feedbackul caută cuvinte și poate rata sinonime ori accepta o negație greșită. Nu există apeluri plătite. Folosește exclusiv date fictive. Nu există cont real sau bază de date persistentă. Un identificator temporar din browser separă sesiunile. Datele se pierd la repornire, la înlocuirea simulării sau la curățarea sesiunilor inactive de peste 30 de minute, efectuată la următoarea cerere. Bugetul demonstrativ se resetează la un interviu nou. Limita comună pentru mai multe sesiuni este testată separat. Serverul este destinat demonstrațiilor private.

**Cum este prelucrat CV-ul în versiunea 0.4.** La selectare, browserul trimite PDF-ul serverului din container. Utilitarul pdftotext din Poppler extrage textul în memorie. Serverul întoarce doar termenii SQL, HTTP, HTML și CSS identificați ca termeni separați. Nu scrie documentul pe disc și nu îl trimite către un furnizor de AI. PDF-urile scanate fără text, cele care cer parolă și documentele deteriorate pot fi introduse manual sub formă de competențe. Pentru instalarea fără Docker este necesar și pachetul poppler-utils. Păstrarea și versionarea documentelor din cerința C1 sunt funcții proiectate pentru sistemul complet.

<a id="glosar"></a>
## Glosar și legendă

**Ce este o fișă de rol?** Este o descriere scurtă a competențelor cerute de un post. Un CV arată ce declară candidatul că știe. Fișa arată ce se cere. Intersecția lor oferă punctul de pornire pentru întrebări.

| Cod din exemple | Post fictiv | Competențe cerute | Exemplu de legătură cu interviul |
|---|---|---|---|
| F7/v1 | Backend, junior, normă întreagă | SQL și HTTP | Ana menționează SQL, deci este întrebată despre indexare. |
| F8/v1 | Frontend, junior, normă întreagă | HTML și CSS | Un candidat care menționează CSS primește o întrebare despre grile. |

**F** înseamnă fișă. Numerele 7 și 8 sunt doar identificatori aleși pentru exemple. Nu există șase fișe obligatorii înaintea lor. **v1** înseamnă prima versiune a fișei. În simulator, cele două fișe de bază au variante pentru fiecare nivel și program. Ambele sunt date de test create pentru proiect, fără anunțuri reale de angajare.

| Termen sau simbol | Semnificație în proiect |
|---|---|
| C1–C7, N1–N6 | Cerințe funcționale și cerințe nefuncționale măsurabile. |
| UC1–UC5 | Use Case, adică un caz de utilizare descris pas cu pas. |
| I1–I5, D1–D4, M1–M3 | Invarianți, decizii de proiectare și verificări manuale. Un invariant este o regulă care trebuie să rămână adevărată după fiecare operație. |
| A, B, C, D | Modulele agenți, acces la modele, server și interfață. În exemplele de buget A și B pot desemna două sesiuni, iar R o reîncercare. |
| S1, S2, v1, v2, k, 1a | Sesiuni distincte, versiuni succesive, numărul de răspunsuri salvate și o posibilă clarificare după întrebarea 1. |
| ID, i1, i2, m, c | Identificator unic, prima și a doua încercare, maxim rezervat și cost efectiv. Unitățile de cost sunt fictive. |
| CV, PDF, MiB | Curriculum vitae, Portable Document Format și mebibyte. Un MiB are 1 048 576 de octeți. |
| AI, LLM, Mock LLM | Artificial Intelligence, adică inteligență artificială. Large Language Model este un model lingvistic de mari dimensiuni. Mock este înlocuitorul controlabil folosit în teste. |
| SQL, HTTP, HTTPS, TLS | Structured Query Language pentru baze de date. Hypertext Transfer Protocol pentru cereri web. HTTPS este varianta securizată cu Transport Layer Security. |
| HTML, CSS | HyperText Markup Language descrie structura paginii. Cascading Style Sheets definește prezentarea vizuală. |
| API, UI, DB | Application Programming Interface, interfață între programe. User Interface, interfața utilizatorului. Database, bază de date. |
| UML, CI, PR | Unified Modeling Language, limbaj de modelare. Continuous Integration, verificări automate la modificări. Pull Request, propunere de integrare a schimbărilor. |
| Backend, frontend, deployment | Logica serverului, interfața din browser și instalarea componentelor în mediile unde rulează. |
| Gateway, timeout, retry | Modul de acces la furnizor, expirarea timpului de așteptare și reîncercarea apelului. |
| GPT, UTF-8, PORT | Generative Pre-trained Transformer, familia de modele generative. Unicode Transformation Format pe 8 biți, codificarea textului cu diacritice. PORT este numele variabilei care selectează portul local. |
| Codex, Docker, Compose, GitHub Actions | Asistentul folosit în proiect, mediul pentru containere, instrumentul care pornește serviciile definite în proiect și serviciul GitHub care execută verificările. |
| Q1–Q3, K1–K3 în teste | Întrebările fictive 1–3 și criteriile lor fictive. Într-un raport, poziția leagă observația de întrebarea potrivită. |
| s, ms, px | Secunde, milisecunde și pixeli. |
| 0..1, 0..*, 1..*, * | În diagrame, zero sau un element, zero sau mai multe, cel puțin unul, respectiv oricâte. |
| include, extend, loop, alt, break | În UML, pas obligatoriu, extensie condiționată, repetare, ramuri alternative și ieșire din secvență. |

<a id="problema"></a>
## 1. Formularea problemei și cerințe

### Beneficiari, obiective și limite

Un candidat care a folosit SQL într-un proiect vrea să exerseze pentru un post backend. O listă generică de definiții nu îi spune dacă poate explica de ce un index ajută o anumită interogare. Produsul trebuie să facă vizibilă legătura dintre post, experiență, întrebare și observația primită.

**Din descrierea echipei** provin alegerea rolului, seniorității și tipului de job, încărcarea CV-ului, cercetarea cerințelor, întrebările personalizate, interviul interactiv și evaluarea. Sunt prevăzute autentificare, persistență, limite de cost la două niveluri, reîncercări, teste cu model simulat și livrare containerizată cu integrare continuă.

**Propuneri AI pentru prima versiune.** Toate pragurile, politicile și exemplele de mai jos și din proiectare așteaptă validarea echipei. Candidatul este singurul actor uman din aplicație. Furnizorul de limbaj este extern. Nu includem recrutori, selecție automată, execuție de cod, voce sau predicții de angajare.

### Cerințe verificabile și exemple de acceptare

| ID | Regulă propusă | Exemplu de acceptare |
|---|---|---|
| C1 | Un utilizator autentificat salvează rol, nivel, tip de contract și CV PDF cu text, de cel mult 2 MiB. | Backend, junior, full-time și PDF valid produc o versiune. Un PDF scanat fără text ori un câmp gol lasă versiunea anterioară intactă. |
| C2 | Cercetarea consultă un catalog local de fișe datate, cu sursă, filtrat după cele trei opțiuni. Planul conține trei întrebări distincte, fiecare cu referință la fișă și criteriu de evaluare. Cel puțin una folosește o competență comună CV-ului și fișei. | Fișa F7 cere SQL și HTTP. CV-ul menționează SQL. Planul include indexarea, fără să atribuie candidatului experiență HTTP. Fără suprapunere, sistemul explică lipsa și solicită reconfigurare. |
| C3 | Intervievatorul prezintă câte o întrebare și păstrează răspunsul înainte de a avansa. | După reconectare, candidatul vede întrebarea 2 dacă primul răspuns a fost confirmat. Retrimiterea aceluiași răspuns pentru 1 nu consumă poziția 2. |
| C4 | După trei răspunsuri, raportul oferă pentru fiecare criteriul, o observație legată de răspuns și un exercițiu. | Pentru „un index ajută mereu”, observația indică generalizarea, iar exercițiul cere compararea planurilor la selectivități diferite. Un raport cu doar două poziții este respins. |
| C5 | Numai proprietarul citește sau modifică profilul, sesiunea și raportul. | Alt cont primește același rezultat ca pentru un ID inexistent, inclusiv la reluare. O cerere neautentificată se oprește înainte de căutare. |
| C6 | Fiecare încercare respectă simultan plafonul sesiunii și al contului. | La 9 unități din 10 consumate, un apel cu maxim 2 este refuzat chiar dacă sesiunea mai are 4 disponibile. |
| C7 | Candidatul poate abandona orice sesiune neterminată. Erorile de furnizor nu șterg răspunsurile. | O evaluare întârziată după abandon nu publică raport. După eșec definitiv candidatul poate citi răspunsurile și porni o sesiune nouă. |

### Ipoteze și întrebări deschise

- „Tip de job” înseamnă full-time sau part-time. Dacă înseamnă remote/hibrid, schimbăm filtrul și exemplele C1–C2. Cine întreține fișele și cât timp sunt relevante? Catalogul reproductibil sacrifică actualitatea căutării web.
- Presupunem că furnizorul garantează o limită superioară facturabilă și permite aflarea costului final. Fără prima garanție dezactivăm apelurile reale. Fără a doua se poate bloca bugetul.
- Ce perioadă de retenție acceptă candidații și ce date pot părăsi platforma? Până la clarificare, verificările folosesc exclusiv date fictive. Înainte de lansare trebuie stabilite ștergerea, accesul la copii și temeiul prelucrării.
- Validarea structurii nu dovedește calitatea pedagogică. Propunem ca doi evaluatori umani să compare independent întrebările cu fișele și observațiile cu răspunsurile, consemnând orice experiență inventată. N6 propune un prag care necesită confirmare.

La trecerea la [model](#domeniu) fixăm ca ipoteză un plan cu lungime cunoscută. Întrebările suplimentare ar schimba această alegere, după cum arată [analiza schimbării](#decizii).

### Praguri pentru cerințe nefuncționale propuse pentru pilot

| ID | Țintă și metodă de acceptare | Stadiu |
|---|---|---|
| N1 · timp | La 20 de clienți și 1 000 de citiri după 50 de încălzire, a 950-a latență în ordine crescătoare trebuie să fie ≤ 500 ms. Măsurăm de la cerere la răspuns în aceeași regiune, cu zero erori. | Test de încărcare necesar |
| N2 · toleranță la erori | Cel mult două apeluri per operație, la maximum 15 s fiecare, cu 1 s pauză. La două expirări, 31 s virtuale fără timpul cozii. | B.test_dublu și B.test_termen pe ceas virtual |
| N3 · confidențialitate | Zero PDF-uri brute, adrese de contact din profil sau tokenuri în 100 de cereri sintetice de analiză și jurnalele lor. Folosim marcaje unice și căutăm apariții inclusiv în erori. | Necesită API și colectare de loguri |
| N4 · consistență | Pentru 100 de perechi simultane de răspunsuri diferite pe aceeași poziție se cere exact o scriere și un conflict per pereche. Se numără și lucrările de evaluare la poziția 3. | Model serial verificat, concurența reală rămâne deschisă |
| N5 · cost | Zero depășiri la ambele niveluri după fiecare operație din cele 93 312 de trasee finite. O decontare repetată schimbă totalul de zero ori după prima confirmare. | [Model finit](model.py) și B.test_timeout |
| N6 · calitate | Doi evaluatori examinează independent 20 de interviuri fictive. Fiecare trebuie să considere cel puțin 54 din 60 de observații susținute de răspuns și să nu găsească experiențe inventate. Dezacordurile se consemnează separat. | Evaluare umană în așteptare |

Schimbarea cu întrebarea 1a afectează C2–C4, UC3–4, I2–I3 și numitorul N6. Pentru N4 declanșatorul devine ultima întrebare principală. [Analiza completă](#decizii) explică de ce trei răspunsuri nu mai sunt suficiente.

### Efectul schimbării unei cerințe

Dacă după primul răspuns acceptăm o clarificare, al treilea răspuns poate fi abia răspunsul la întrebarea principală 2. Candidatul trebuie să vadă în continuare întrebarea 3. [Capitolul 5](#schimbare) urmărește consecințele asupra componentelor.

<a id="domeniu"></a>
## 2. Modelarea domeniului

### Concepte, identități, relații și reguli

Exemplele sunt fictive. Un **cont** reprezintă candidatul printr-un ID stabil, independent de adresa de e-mail. **Profilul** este configurația lui curentă. Fiecare salvare validă produce o versiune imutabilă cu opțiunile și referința la versiunea CV-ului. Două salvări identice pot avea numere diferite.



**Sesiunea** este o încercare de pregătire cu ID propriu. Două sesiuni pe aceeași versiune pot primi planuri diferite. **Fișa** descrie cerințe pentru o configurație și are cheie (sursă, revizie). Păstrăm revizia consultată pentru a explica ulterior alegerea întrebării. O fișă nouă nu schimbă retrospectiv criteriul.

**Planul** aparține unei singure sesiuni. O întrebare are cheia (sesiune, poziție), text, competență, criteriu și referință la fișă. Eliminăm duplicatele de text după normalizarea spațiilor și a literelor. Reformulările semantic echivalente pot trece. Un **răspuns** are cheia întrebării. Raportul are cheia sesiunii și câte o intrare pentru fiecare poziție. Nu folosim textul ca identitate, fiindcă „Ce este o tranzacție?” poate apărea în două simulări.

**Operația logică** este o sarcină a unui agent într-o sesiune. **Încercarea** este o trimitere individuală către furnizor cu ID unic, maxim rezervat și eventual cost decontat. Două încercări ale aceleiași operații pot fi facturate chiar dacă folosim un singur rezultat.

### Clase și identitate

![Clase și multiplicități](clase.png)

Multiplicitatea 0..2 permite refuzul înainte de trimitere. O a doua încercare nu creează o a doua operație logică. Fiecare observație trebuie să indice un răspuns din aceeași sesiune. Cheile compuse și invarianții sunt detaliați în [modelul domeniului](#domeniu).

### Exemple care verifică distincțiile importante și justificarea alegerilor față de alternative

Fișa Backend rămâne aceeași când Ana își editează CV-ul. Salvarea fișei în profil ar amesteca cerința angajatorului cu experiența declarată. O singură operație de evaluare poate avea două încercări facturabile. Un singur câmp de cost suprascris la reîncercare ar pierde costul primei trimiteri.

<a id="contracte"></a>
## 3. Contracte și invarianți

### Obligații și garanții ale operațiilor importante

Toate comenzile candidatului cer autentificare și verificarea proprietății pe server (C5, I1). O încălcare oprește comanda fără efecte de domeniu. Citirea se face din ultima versiune confirmată. Evenimentele interne provin de la lucrătorul autorizat, cu ID de sesiune, operație și încercare verificate.

| Operație | Obligații | Garanții și refuz |
|---|---|---|
| salvează(date, PDF) | C1, format verificat prin citire, text nevid | Păstrează documentul privat și noua versiune împreună sau niciuna. Extrage doar competențele permise din vocabularul catalogului. |
| pornește(versiune, cheie) | Versiune proprie validă, cheie nouă pentru cont | Creează o sesiune în Pregătire și programează analiza în aceeași tranzacție. Aceeași cheie cu aceleași date întoarce ID-ul inițial, alte date produc conflict. |
| publicăPlan(plan) | Pregătire, generare curentă, C2 verificat pe fișele selectate | Salvează integral și expune doar prima întrebare. Plan invalid duce la Eșuată. |
| răspunde(s, poziție, text) | Text nevid după eliminarea spațiilor marginale, stare Activă și poziție k+1 | Scrie unic sub blocarea sesiunii. Pentru o poziție deja salvată, înainte de verificarea stării, textul identic după curățare primește confirmarea inițială fără scriere, alt text produce conflict. Poziția viitoare este refuzată. |
| publicăRaport(s, rezultat) | Evaluare, încercare curentă, exact pozițiile 1–3 cu criteriile din plan și câmpurile C4 nevide | Salvează raportul și închide atomic. Rezultat curent invalid duce la Eșuată. Un rezultat vechi se ignoră pentru interviu. |
| abandonează(s) | Stare neterminală | Închide și invalidează operația curentă. Repetarea în Abandonată confirmă fără efect, în alte stări terminale produce conflict. |

### Invarianți și reguli care trebuie să rămână adevărate

- I1. Proprietarul sesiunii rezultă din versiunea profilului și rămâne același. Schimbarea profilului curent nu schimbă versiunea sesiunii.
- I2. Un plan publicat este fix și valid conform C2. Pozițiile cu răspuns sunt exact 1…k, cu 0 ≤ k ≤ 3. Fără plan, k = 0.
- I3. Raportul există exact în starea Finalizată și acoperă toate cele trei răspunsuri. Stările terminale nu mai acceptă modificări ale interviului. Decontarea rămâne posibilă.
- I4. Pentru fiecare sesiune și cont, 0 ≤ cheltuit + rezervat ≤ plafon. Totalul contului însumează sesiunile sale, inclusiv cele închise. Propunem un plafon cumulativ fix pentru pilot.
- I5. O încercare se decontează cel mult o dată. Numai rezultatul încercării curente poate avansa operația.

**Probă de distincție.** Ana pornește S1 cu v1 backend, apoi salvează v2 frontend și pornește S2. S1/1 și S2/1 pot avea același text. Un răspuns la S1/1 nu completează S2/1. Citirea profilului curent în evaluarea S1 ar introduce criterii frontend. Referința la v1 previne eroarea, dar obligă la o politică de retenție pentru versiunile vechi.

În proiectarea contractelor alegem sesiunea ca unitate de consistență pentru răspunsuri. I4 depășește această limită când două sesiuni consumă simultan.

### Protocol de cost (I4–I5)

1. Într-o tranzacție blocăm întâi contul, apoi sesiunea. Verificăm operația încă activă și unicitatea perechii (operație, număr încercare). Pentru un maxim pozitiv m calculat din tarif și limitele de intrare și ieșire, cerem cheltuit + rezervat + m ≤ plafon la ambele niveluri. La succes înregistrăm rezervarea o singură dată. La refuz de buget nu trimitem apelul.
2. Lucrătorul trimite după confirmarea tranzacției, folosind ID-ul încercării pentru deduplicare la furnizor. După 15 secunde fără rezultat marchează timeout. Permitem o singură reîncercare per operație, după o secundă, cu rezervare proprie. Un timeout nu dovedește cost zero.
3. La confirmarea costului c între 0 și m, aceeași ordine de blocare permite înlocuirea rezervării cu c. Repetarea confirmării identice nu schimbă totalul. O valoare contradictorie se izolează pentru reconciliere. Rezultatul se aplică separat numai dacă operația și tentativa sunt încă actuale. Un lucrător de reconciliere verifică rezervările fără confirmare la furnizor. Dacă starea e necunoscută, rezervarea rămâne.
4. Presupunem deduplicare externă la retransmiterea tehnică a aceluiași ID. Fără ea, după o cădere între trimitere și confirmare, interzicem retransmiterea automată a aceluiași ID și cerem reconciliere.

**Argument.** Rezervarea este singura operație care crește suma angajată și are gardă comună. Decontarea o modifică prin c − m ≤ 0. Două verificări separate, fiecare citind 6 din 10 înainte să rezerve 3, ar permite 12. O constrângere unică pe răspunsuri nu rezolvă această cursă.

Pentru verificare presupunem tranzacții serializate. O bază de date distribuită fără această garanție cere revizuirea protocolului.

### Verificări și contraexemple legate de cerințe

Pentru C3, o verificare bazată doar pe numărul de răspunsuri ar interpreta o retrimitere drept răspuns nou. Pentru C4, trei intrări cu pozițiile 1, 2, 2 au lungimea corectă și totuși nu acoperă întrebarea 3. Pentru C6, eliberarea sumei rezervate la expirarea timpului poate permite o nouă cheltuială înainte de sosirea primei facturi. [Testele asociate](#probe) disting aceste cazuri.

<a id="stare"></a>
## 4. Stare și comportament

### Comportamente și tranziții permise, condiții și efecte

### Stările interviului

![Tranziții permise](stari.png)

Gărzile folosesc valoarea lui k înainte de scriere. Pentru ultima tranziție din Activă, k trece de la 2 la 3. O citire, o confirmare repetată sau o decontare separată nu schimbă starea interviului. [Tabelul complet](#stare) definește refuzurile.

### Tabel de tranziții pentru C2–C7

| Din | Eveniment și gardă | În | Efect persistent |
|---|---|---|---|
| Pregătire | analiză validă cu potrivire | Pregătire | fixează fișele și programează generarea |
| Pregătire | plan valid | Activă | fixează plan, k=0 |
| Activă | răspuns acceptat, k anterior 0 sau 1 | Activă | k crește, expune poziția următoare |
| Activă | răspuns acceptat, k anterior 2 | Evaluare | k=3, programează o singură evaluare |
| Evaluare | raport valid | Finalizată | raport disponibil |
| Pregătire sau Evaluare | primul timeout sau eroare temporară | aceeași | invalidează tentativa și programează o nouă încercare |
| Pregătire sau Evaluare | lipsă potrivire, rezultat invalid, eroare permanentă, buget insuficient sau a doua eroare temporară | Eșuată | păstrează motivul și istoricul |
| orice neterminală | abandon | Abandonată | oprește lucrările viitoare |

Tranzițiile neenumerate sunt refuzate, cu excepția citirilor și confirmărilor fără efect. Reconectarea citește starea, fără apel AI. Blocarea sesiunii serializează abandonul și publicarea. Dacă raportul câștigă, abandonul primește conflict. În ordinea inversă raportul se ignoră.

### Scenarii normale și excepționale și concordanța cu regulile domeniului

![Cazurile candidatului și interacțiunile cu furnizorul](cazuri.png)

Actorul principal este candidatul autentificat. La fiecare comandă C verifică identitatea și proprietatea. O sesiune străină și un ID inexistent primesc același răspuns public. Furnizorul sprijină pregătirea și evaluarea. Raportul deja publicat se citește fără un nou apel. Cazurile detaliază [C1–C7](#problema) și [contractele](#contracte).

#### UC1 · Configurarea profilului

**Intrare.** Ana are cont și selectează Backend, junior, full-time. Vrea ca experiența SQL din CV să conteze la simulare.

1. Ana trimite opțiunile și un PDF cu text.
2. C verifică prezența câmpurilor, dimensiunea în octeți și citirea PDF-ului. Compară termenii extrași cu vocabularul permis.
3. C persistă versiunea v1 și referința privată, apoi confirmă versiunea.

**Alternative.** Un PDF valid de 2 097 152 octeți trece testul de mărime. Un octet în plus, un document fără text sau o eroare de stocare lasă versiunea veche intactă. O modificare ulterioară creează v2. Sesiunile începute cu v1 continuă pe v1.

#### UC2 · Pornirea simulării

**Intrare.** Ana deține v1. În exemplul fictiv, F7/v1, revizuită la 1 octombrie 2026, cere SQL și HTTP pentru combinația aleasă.

1. D generează o cheie pentru pornire. C persistă S1 și lucrarea de analiză împreună.
2. C filtrează fișele. A compară competențele permise cu cerințele și obține SQL. B verifică costul înaintea fiecărei operații.
3. Generatorul propune trei întrebări. C verifică structura, sursa, criteriile și acoperirea, fixează planul și expune prima întrebare.

**Alternative.** Repetarea cheii cu v1 întoarce S1. Aceeași cheie cu v2 produce conflict. Zero potriviri sau un plan duplicat duc la Eșuată. Ana poate corecta profilul și folosi o cheie nouă. Lipsa bugetului înainte de generare păstrează analiza și costul ei, fără plan parțial.

#### UC3 · Răspuns și reluare

**Intrare.** S1 este Activă, k=0. Ana vede întrebarea despre indexare.

1. Ana trimite „Un index ajută mereu” pentru poziția 1.
2. C persistă răspunsul. La confirmare D citește întrebarea 2. Pentru 2 și 3 se repetă aceiași pași.
3. Salvarea poziției 3 programează evaluarea în aceeași tranzacție. D afișează Evaluare.

**Alternative.** Dacă se pierde prima confirmare, D repetă aceeași poziție și același text. După reîncărcarea paginii, citește direct starea salvată. Două file cu texte diferite la 1 produc o singură scriere. A doua primește conflict și recitește progresul. Spațiile singure sunt refuzate. Un duplicat la 3 nu programează o a doua evaluare.

#### UC4 · Evaluare și consultarea raportului

**Intrare.** S1 are trei răspunsuri. Evaluarea este declanșată de ultimul răspuns chiar dacă Ana închide browserul.

1. Lucrătorul încarcă planul fixat și răspunsurile. B rezervă costul evaluării.
2. A propune câte o observație și un exercițiu pentru fiecare criteriu. C publică numai rezultatul curent complet.
3. Ana deschide S1. În Finalizată poate compara răspunsul 1 cu exercițiul despre selectivitate. Reîmprospătarea citește același raport.

**Alternative.** În Evaluare, Ana vede progresul. La primul timeout B păstrează rezervarea și încearcă încă o dată dacă există buget. La al doilea timeout sau la poziții 1,2,2, C păstrează răspunsurile în Eșuată fără raport. Un rezultat întârziat poate modifica doar registrul costurilor.

#### UC5 · Abandon

**Intrare.** Ana cere oprirea în Pregătire, Activă sau Evaluare.

1. C blochează sesiunea și verifică starea actuală.
2. C înregistrează Abandonată, invalidează operația și împiedică pornirea lucrărilor ulterioare.
3. D afișează istoricul disponibil. Repetarea abandonului este inofensivă.

**Cursă.** Dacă publicarea raportului a fost confirmată prima, abandonul primește conflict și D arată Finalizată. Dacă abandonul câștigă, raportul nu devine vizibil. Costul efectiv rămâne datorat în ambele ordini.

### Secvența interviului

![Pregătire și răspunsuri](interviu.png)

Traseul presupune o potrivire validă. Bucla se încheie după trei poziții confirmate, indiferent de numărul solicitărilor HTTP. Confirmarea și citirea următoarei întrebări sunt operații distincte.

### Secvența evaluării

![Rezultat întârziat și reîncercare](evaluare.png)

Exemplul urmărește succesul direct sau expirarea primei încercări urmată de un rezultat valid la a doua. Dacă ambele expiră, se aplică ramura de eșec definitiv din diagrama de stări. Decontarea nu acordă drept de publicare.

<a id="decizii"></a>
## 5. Responsabilități, coeziune și cuplare

### Cine răspunde de fiecare decizie sau comportament important?

**Coeziunea** descrie cât de strâns se leagă sarcinile unui modul. De exemplu, rezervarea și decontarea împart aceleași reguli, deci aparțin împreună modulului B. **Cuplarea** descrie cât de mult depinde un modul de altul. Dacă D ar interpreta direct răspunsul brut al furnizorului, schimbarea furnizorului ar obliga și echipa interfeței să modifice codul. Interfața stabilă a serverului evită această dependență.

### Justificarea grupării responsabilităților, a dependențelor și a interfețelor

**D1.** Propunem un monolit modular cu bază relațională și lucrător pentru operații lente. O comandă și înregistrarea lucrării viitoare intră în aceeași tranzacție. Lucrătorul citește lucrările persistate. Patru microservicii ar permite lansări independente, dar ar cere coordonarea rezervării și închiderii sesiunii peste rețea. Pentru pilot, costul operațional și riscul de inconsistență cântăresc mai mult decât scalarea independentă.

| Componentă | Decide și garantează | Dependențe permise |
|---|---|---|
| A · Agenți | Analistul selectează competențe din fișele filtrate. Generatorul alcătuiește planul. Intervievatorul prezintă următoarea întrebare din plan prin reguli deterministe. Evaluatorul propune observații. | Primește date minimizate și folosește portul de limbaj B. Nu scrie în baza de date. |
| B · Acces la modele | Calculează plafonul apelului, clasifică erori, aplică timpi și reîncercări, gestionează registrul costurilor. | Adaptor furnizor sau simulator. Folosește tranzacția oferită de C pentru rezervare și verificarea operației. |
| C · Backend și securitate | Autentifică, autorizează, gestionează profilul, validează structura rezultatelor, aplică tranzițiile și persistă. | Invocă A prin lucrător. Leagă porturile la implementări. Nu interpretează calitatea pedagogică. |
| D · Web și livrare | Afișează starea confirmată, păstrează cheia la retrimitere, construiește imaginea și rulează verificările în CI. | Doar API-ul C. Nicio cheie de furnizor în browser sau imagine. |

**D2.** Interfața trimite profilul prin formular, pornește sesiunea cu cheia cererii și citește reprezentarea (ID, stare, k, întrebare curentă sau motiv sau raport). Trimite răspunsul cu ID și poziție. Un cursor local în browser ar devia după reîmprospătare sau în două file. Autoritatea pe server adaugă o citire, dar asigură I2.

**D3.** A cere prin B o operație cu ID, scop, date structurate și schemă de ieșire. B întoarce rezultat sau eroare clasificată. Simulatorul poate reda succes, timeout și rezultat invalid în ordine prestabilită. Un singur prompt pentru tot interviul ar reduce apelurile, dar ar amesteca alegerea criteriilor cu evaluarea răspunsurilor. Fixăm criteriile înainte și folosim apeluri distincte pentru analiză, generare și evaluare. Intervievatorul nu consumă buget suplimentar. CV-ul brut rămâne în C. Răspunsurile pot conține accidental date personale, risc rămas deschis.

**D4.** Registrul comun din [protocolul de cost](#contracte) sacrifică temporar disponibilitatea bugetului în schimbul unei limite stricte. Un contor actualizat doar la răspuns ar omite apelurile în zbor.

<a id="schimbare"></a>
### Alternative și consecințele unei schimbări de cerință

Dacă C3 permite o singură clarificare opțională imediat după primul răspuns, regula „k=3 declanșează evaluarea” devine falsă. Traseul 1, 1a, 2 are trei răspunsuri, dar mai lipsește 3.

- C2 păstrează trei întrebări principale. C4 cere observații și pentru clarificarea adresată. Modelul adaugă cheia (sesiune, poziție principală, tip) și legătura cu părintele. I2 devine prefix al traseului decis, I3 cere acoperirea întregului traseu.
- A decide necesitatea clarificării după 1. C intră în Decizie, persistă alegerea o singură dată și expune 1a sau 2. Un răspuns duplicat la 1 nu repetă decizia. Evaluarea începe după întrebarea principală 3.
- B rezervă separat operația. Propunem ca lipsa de buget pentru pasul opțional să ducă direct la 2, cu motiv păstrat. D arată „clarificare la 1” și elimină progresul calculat din numărul brut de răspunsuri.
- Verificări noi necesare pentru ambele ramuri, reconectare după 1a, refuzul unei a doua clarificări și raportul cu patru poziții. Autorizarea și formula I4 rămân valabile. Modelul executabil actual nu acoperă această extensie.

### Componente și interfețe

![Dependențe statice și portul de furnizor](componente.png)

Săgețile indică utilizarea unei dependențe. A solicită o operație prin B fără a alege furnizorul. Adaptorul real și simulatorul sunt alternative. Datele comune rămân sub controlul tranzacțiilor C. [Deciziile D1–D4](#decizii) explică limitele.

### Deployment propus

![Noduri și conexiuni](deployment.png)

API-ul și lucrătorul sunt două procese ale aceleiași aplicații modulare. Numai API-ul are nevoie de acces la PDF. Lucrătorul primește competențe extrase și răspunsuri. GitHub Actions rulează în izolare. [Dockerfile](Dockerfile) împachetează demonstrația web și verificările, iar nodurile de producție rămân de implementat.

<a id="probe"></a>
## 6. Trasabilitate și verificări

[Specificație C1–C7](#problema) → [cazuri](#stare) → [invarianți](#domeniu) → [contracte](#contracte) → [decizii](#decizii) → [teste](test_simulare.py).

Numele scurte din ultima coloană identifică metode din suitele A, B, C, D și Integrare. De exemplu, pentru C3 se poate rula `python3 -m unittest test_simulare.D.test_retea`. M indică o verificare manuală a proiectării, fără execuție într-o aplicație reală.

| Cerință | Caz | Contract și regulă | Decizie | Probă și rezultat cerut |
|---|---|---|---|---|
| C1 | UC1 | salvează, I1 | D1 | Profil.test_combinatii și Profil.test_format, test_browser.py pentru PDF cu text. M1, PDF la limită acceptat, +1 octet refuzat, v1 intactă |
| C2 | UC2 | pornește și publicăPlan, I1–I2 | D3 | A.test_plan acceptă F7, A.test_duplicat și A.test_inventat refuză. M2 verifică cheia repetată |
| C3 | UC3 | răspunde, I2 | D2 | D.test_retea repetă poziția 2, C.test_conflict păstrează textul inițial |
| C4 | UC4 | publicăRaport, I3 | D3 | C.test_invalid respinge 1,2,2. Integrare.test_flux cere trei observații |
| C5 | UC1–5 | acces, I1 | D1 | C.test_acces refuză șase cereri. M3 compară răspunsul extern pentru ID străin și absent |
| C6 | UC2, UC4 | rezervare și decontare, I4–I5 | D4 | B.test_cont, B.test_sesiune, B.test_timeout, B.test_dublu izolează limitele și rezultatele tardive |
| C7 | UC5 | abandonează, I3 | D2, D4 | C.test_abandon și C.test_final acoperă ambele ordini. D.test_terminal blochează scrierea |

**Parcurgere M1–M3.** Aplicând garda C1 se obține acceptare la egalitate și refuz peste prag. În UC2 cheia deja înregistrată se rezolvă înainte de creare, deci numărul sesiunilor rămâne 1. În cazurile UC1–UC5, la verificarea proprietății, un ID absent și unul străin ies pe aceeași ramură publică. Aceste deducții nu validează un parser, izolarea bazei sau răspunsurile HTTP reale.

### Trasee analizate manual

| Cerință și regulă | Intrare și rezultat dedus din [contracte](#contracte) | Ce rămâne de verificat |
|---|---|---|
| C1, C5 / I1 | După un PDF gol, Ana păstrează v1. Bob nu poate citi S1 nici dacă îi cunoaște ID-ul. Salvarea v2 nu mută S1. | Parserul PDF și autorizarea efectivă în API. |
| C2 / I2 | Pentru F7 și CV cu SQL, întrebările despre indexare, tranzacții SQL și metode HTTP pot forma un plan dacă fiecare are criteriu. Înlocuirea ultimei cu prima scrisă cu majuscule produce Eșuată. | Un paraprazaj poate păcăli filtrul. |
| C3 / I2 | Două file trimit texte diferite la poziția 1. Prima scriere fixează textul, a doua primește conflict. După reconectare se citește poziția 2. | Izolarea tranzacțiilor reale. |
| C4 / I3 | La k=3 un raport cu pozițiile 1, 2, 2 este invalid deși are trei intrări. Nu se publică un raport parțial. | Acuratețea observațiilor. |
| C6 / I4–I5 | Cont 6/10, două cereri de câte 3. Prima duce la 9, a doua este refuzată. După decontare la 1, totalul devine 7 și o nouă cerere de 3 încape exact. | Respectarea tarifului de către furnizor. |
| C7 / I3 | Din Evaluare, abandon apoi raport lasă Abandonată. Ordinea inversă lasă Finalizată. | Livrarea evenimentelor în producție. |

### Rezultate executabile v0.2

Din rădăcina proiectului rulați `python3 model.py` fără opțiunea de optimizare, care ar dezactiva aserțiunile. [Modelul](model.py) nu necesită chei sau biblioteci externe.

- Explorarea până la închiderea mulțimii stărilor a găsit 12 stări abstracte și 96 de perechi stare–eveniment. Verifică prefixul răspunsurilor, raportul, stabilitatea stărilor terminale și lipsa efectului evenimentului străin. Evenimentul „plan” comprimă analiza și generarea. Nu se modelează conținutul textelor sau autentificarea.
- Registrul a trecut 93 312 secvențe, adică două plafoane × 6⁶. A și R rezervă în prima sesiune, B în a doua. Literele mici decontează. Scenariile includ duplicate și ordini imposibile la nivelul agenților pentru a izola contabilitatea. Fiecare rezervare este 3 și fiecare decontare validă 1. Pașii sunt atomici prin ipoteză.
- Scenariile de evaluare au trecut pentru refuzul reîncercării, rezultat vechi repetat urmat de succes și două timeouturi urmate de rezultat tardiv. Evenimentele simulate nu măsoară timpul real. Nu am testat un serviciu AI sau o aplicație web în versiunea 0.2.

### Rezultate ale versiunii 0.4

Comanda de verificare execută acum și cele 22 de teste din [suita Python](test_simulare.py). Suitele A și D folosesc obiecte de test pentru dependențe. B folosește un furnizor programabil. C pornește de la un plan fix. Integrare verifică raportul, iar Web trimite cereri reale unui server temporar, inclusiv un duplicat și o citire fără identificatorul din browser.

Pentru testare separată, de exemplu `python3 -m unittest test_simulare.A`, înlocuiește A cu B, C sau D. [GitHub Actions](https://github.com/mariad765/just_get_a_job/actions) rulează testele standard la fiecare actualizare.

[Testul opțional de browser](test_browser.py) a trecut în Chromium la 1366 × 820 și 375 × 820 px, pentru Backend și Frontend. Verifică încărcarea unui CV fictiv, profilul Frontend Senior Part-time după reîncărcare, refuzul fișierelor invalide, fără text sau prea mari, precum și lipsa unei potriviri, text gol, reîncărcare, tratarea marcajelor HTML ca text, raport și abandon. Cu demonstrația pornită, într-un mediu Python separat, rulează `python -m pip install playwright`, `python -m playwright install chromium` și `python test_browser.py`. Acest test nu face parte din rularea automată standard.

Cele șapte diagrame provin din [sursa PlantUML](diagrame.puml). Pentru regenerare folosește Graphviz și PlantUML 1.2025.4 cu `java -jar plantuml.jar -charset UTF-8 diagrame.puml`.

<a id="revizuiri"></a>
## 7. Revizuiri și decizii asistate de AI

### Revizuirea deciziei D4

Codex, GPT-6, a avut rol de analist pe baza descrierii echipei și a cerințelor AMSS. Un agent evaluator Codex în context separat, fără istoricul conversației, a primit fișierele de cerințe, domeniu, contracte, decizii și [modelul v0.1](model_v01.py). Întrebarea a fost dacă timeoutul și reîncercarea păstrează ambele plafoane și împiedică un rezultat vechi să avanseze interviul. Evaluatorul a verificat și concordanța dintre afirmații și teste.

**Constatare confirmată.** La plafon de cont 10 și minimum 3 în B, sesiunea A nu poate trece de 7. Garda ei de 8 putea lipsi fără ca testele să observe. Analistul a eliminat temporar garda într-o copie v0.1 și toate cele 46 656 de secvențe au trecut. În v0.2, cu plafonul suplimentar 12, aceeași eliminare produce AssertionError. Exemplul minim este 3 deja în A, încă 3 rezervate și încă 3 cerute după timeout. Totalul contului ar fi permis, dar A ar ajunge la 9.

**Decizie propusă după verificare.** Păstrăm protocolul D4, extindem verificarea și precizăm în sinteză limita testului. Evaluatorul a observat și că R putea apărea înaintea lui A. Păstrăm această libertate doar în testul izolat al registrului. În scenariul integrat, prima încercare expiră, R devine curentă și rezultatul vechi reduce costul o singură dată, fără să publice raport. Cu 1 consumat inițial în A, două rezervări de 3 duc la 7, decontarea veche la 5, iar cea curentă la 3.

Revizuirea AI nu consemnează o aprobare umană. Echipa trebuie să confirme pragurile, să examineze rezultatele și să reia revizuirea dacă modifică regulile.

### A doua revizuire, versiunea 0.3

Un evaluator Codex separat, fără istoricul conversației, a primit proiectarea, scenariile, diagramele, matricea, simulatorul și testele. Sarcina a fost să confrunte un rezultat invalid al furnizorului cu garanțiile cazului de utilizare UC4. Criteriul a fost păstrarea motivului și a istoricului, fără raport publicat.

Evaluatorul a observat că testul pentru pozițiile 1, 2, 2 verifica numai starea și absența raportului. Reproducerea pe prototipul anterior corecției a întors `Esuata None`. Am acceptat constatarea. Acum [Sesiune.publica](simulare.py) salvează motivul „poziție duplicată”. [C.test_invalid](test_simulare.py) verifică și păstrarea răspunsurilor și refuzul accesului altui utilizator. În demo, această eroare este injectată numai în teste. Echipa trebuie să valideze decizia înainte de predare.

<a id="echipa"></a>
## 8. Contribuții și evoluție

| Etapa | Dovadă publică | Rol documentat |
|---|---|---|
| Tema | Descrierea furnizată de echipa Job_catchers | Problema, membrii și împărțirea în patru componente |
| Proiectarea inițială | [Dosar](https://github.com/mariad765/just_get_a_job/commit/7c07deb) și [verificări automate](https://github.com/mariad765/just_get_a_job/commit/d20946b) | Redactare și publicare asistate de Codex prin contul mariad765 |
| Extindere | [UML și scenarii](https://github.com/mariad765/just_get_a_job/commit/4839325) și [demo](https://github.com/mariad765/just_get_a_job/commit/d4d1644) | Proiectare, prototip și verificări asistate de Codex |

Contul care a publicat modificările nu dovedește cine a analizat sau acceptat fiecare decizie. Rubricile individuale rămân deschise până la confirmarea membrilor.

### Mesaj propus pentru Teams

Echipa **Job_catchers** îi reunește pe Antonie Chirilus (406), Maracine Constantin-Razvan (406), Turculeț Alexandru-Ioan (408) și Dobre Maria-Adina (408). Propunem **Just Get a Job – Platformă inteligentă de pregătire și simulare a interviurilor tehnice**. Candidatul alege rolul, nivelul de senioritate și tipul de job și încarcă un CV. Agenții AI analizează cerințele rolului, pregătesc întrebări relevante, conduc simularea și oferă feedback pe baza răspunsurilor.

Tema permite patru contribuții de proiectare comparabile. Agenții stabilesc legătura dintre experiență și criterii, stratul de acces la modele controlează costurile și reîncercările, backend-ul protejează datele și menține starea interviului, iar interfața web gestionează reluarea sesiunii și este însoțită de containerizare și integrare continuă. Contractele comune și un furnizor simulat permit verificarea separată a componentelor. Repository public [mariad765/just_get_a_job](https://github.com/mariad765/just_get_a_job/).

### Evidență pentru semestru

Liderul anunță tema până la 31 octombrie 2026. Dosarul se definitivează aproximativ cu o săptămână înaintea laboratorului 7, conform datei anunțate pe Teams. Interviul durează aproximativ 8 minute. Nu sunt necesare diapozitive.

| Membru | Grupă | Decizie asumată, rol și dovadă |
|---|---|---|
| Antonie Chirilus | 406 | de completat |
| Maracine Constantin-Razvan | 406 | de completat |
| Turculeț Alexandru-Ioan | 408 | de completat |
| Dobre Maria-Adina | 408 | de completat |

Propunere de lucru, fără atribuire nominală. Fiecare membru alege o componentă din [tabelul A–D](#decizii) și documentează o decizie, alternativa și verificarea ei.

1. A verifică pe două fișe dacă [C2 și C4](#problema) disting personalizarea de inventarea experienței.
2. B verifică [D4](#contracte) pentru rezultate întârziate și tarife diferite.
3. C justifică [I1–I3](#domeniu) pentru acces străin, două file și abandon.
4. D modelează [D2](#decizii) după pierderea confirmării și verifică rularea modelului într-un mediu curat.

Publicați pe parcurs modificările reale. La fiecare etapă legați în tabel commitul sau PR-ul, alternativa discutată, decizia și autorul verificării. Pentru lucru comun precizați rolul fiecăruia. Actualizați și sinteza. Nu atribuiți retroactiv studenților materialele inițiale generate cu AI.
