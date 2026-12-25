# 1 · Ce înseamnă o simulare utilă?

Un candidat care a folosit SQL într-un proiect vrea să exerseze pentru un post backend. O listă generică de definiții nu îi spune dacă poate explica de ce un index ajută o anumită interogare. Produsul trebuie să facă vizibilă legătura dintre post, experiență, întrebare și observația primită.

**Din descrierea echipei** provin alegerea rolului, seniorității și tipului de job, încărcarea CV-ului, cercetarea cerințelor, întrebările personalizate, interviul interactiv și evaluarea. Sunt prevăzute autentificare, persistență, limite de cost la două niveluri, reîncercări, teste cu model simulat și livrare containerizată cu integrare continuă.

**Propuneri AI pentru prima versiune.** Toate pragurile, politicile și exemplele de mai jos și din proiectare așteaptă validarea echipei. Candidatul este singurul actor uman din aplicație. Furnizorul de limbaj este extern. Nu includem recrutori, selecție automată, execuție de cod, voce sau predicții de angajare.

| ID | Regulă propusă | Exemplu de acceptare |
|---|---|---|
| C1 | Un utilizator autentificat salvează rol, nivel, tip de contract și CV PDF cu text, de cel mult 2 MiB. | Backend, junior, full-time și PDF valid produc o versiune. Un PDF scanat fără text ori un câmp gol lasă versiunea anterioară intactă. |
| C2 | Cercetarea consultă un catalog local de fișe datate, cu sursă, filtrat după cele trei opțiuni. Planul conține trei întrebări distincte, fiecare cu referință la fișă și criteriu de evaluare. Cel puțin una folosește o competență comună CV-ului și fișei. | Fișa F7 cere SQL și HTTP. CV-ul menționează SQL. Planul include indexarea, fără să atribuie candidatului experiență HTTP. Fără suprapunere, sistemul explică lipsa și solicită reconfigurare. |
| C3 | Intervievatorul prezintă câte o întrebare și păstrează răspunsul înainte de a avansa. | După reconectare, candidatul vede întrebarea 2 dacă primul răspuns a fost confirmat. Retrimiterea aceluiași răspuns pentru 1 nu consumă poziția 2. |
| C4 | După trei răspunsuri, raportul oferă pentru fiecare criteriul, o observație legată de răspuns și un exercițiu. | Pentru „un index ajută mereu”, observația indică generalizarea, iar exercițiul cere compararea planurilor la selectivități diferite. Un raport cu doar două poziții este respins. |
| C5 | Numai proprietarul citește sau modifică profilul, sesiunea și raportul. | Alt cont primește același rezultat ca pentru un ID inexistent, inclusiv la reluare. O cerere neautentificată se oprește înainte de căutare. |
| C6 | Fiecare încercare respectă simultan plafonul sesiunii și al contului. | La 9 unități din 10 consumate, un apel cu maxim 2 este refuzat chiar dacă sesiunea mai are 4 disponibile. |
| C7 | Candidatul poate abandona orice sesiune neterminată. Erorile de furnizor nu șterg răspunsurile. | O evaluare întârziată după abandon nu publică raport. După eșec definitiv candidatul poate citi răspunsurile și porni o sesiune nouă. |

### Ipoteze care pot schimba soluția

- „Tip de job” înseamnă full-time sau part-time. Dacă înseamnă remote/hibrid, schimbăm filtrul și exemplele C1–C2. Cine întreține fișele și cât timp sunt relevante? Catalogul reproductibil sacrifică actualitatea căutării web.
- Presupunem că furnizorul garantează o limită superioară facturabilă și permite aflarea costului final. Fără prima garanție dezactivăm apelurile reale. Fără a doua se poate bloca bugetul.
- Ce perioadă de retenție acceptă candidații și ce date pot părăsi platforma? Până la clarificare, verificările folosesc exclusiv date fictive. Înainte de lansare trebuie stabilite ștergerea, accesul la copii și temeiul prelucrării.
- Validarea structurii nu dovedește calitatea pedagogică. Propunem ca doi evaluatori umani să compare independent întrebările cu fișele și observațiile cu răspunsurile, consemnând orice experiență inventată. Pragul de acceptare rămâne deschis.

La trecerea la [model](domeniu.md) fixăm ca ipoteză un plan cu lungime cunoscută. Întrebările suplimentare ar schimba această alegere, după cum arată [analiza schimbării](decizii.md).
