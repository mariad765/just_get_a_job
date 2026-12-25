# Just Get a Job

**Platformă inteligentă de pregătire și simulare a interviurilor tehnice**  
Job_catchers · AMSS 2026/2027 · Dosar de proiectare v0.2 · Propunere pentru revizuirea echipei

## Problema

Un candidat junior care a folosit SQL vrea să afle dacă poate explica la un interviu backend când merită creat un index. Dacă răspunde „un index ajută mereu”, o simulare utilă îi arată ce a generalizat și îi propune să compare două planuri de execuție. Pentru aceasta trebuie să putem urmări de unde vine întrebarea, ce criteriu s-a folosit și ce anume din răspuns justifică observația.

Candidatul alege rolul, senioritatea și tipul de job, apoi încarcă un CV. Platforma cercetează cerințele rolului, pregătește întrebări, conduce interviul și oferă feedback. Recrutarea și deciziile de angajare sunt în afara proiectului. Acest repository conține proiectarea și un model executabil pentru verificarea regulilor.

## Cum se leagă deciziile

| Întrebare | Soluție propusă | Unde se verifică |
|---|---|---|
| Ce date justifică întrebarea? | C1–C2 fixează versiunea profilului și fișa rolului la început. Modificarea CV-ului nu rescrie istoricul. | [Exemple de acceptare](cerinte.md) și [identități, relații, I1–I2](domeniu.md) |
| Ce se întâmplă dacă se pierde confirmarea? | C3 și D2 identifică răspunsul prin sesiune și poziție. Repetarea identică nu avansează din nou interviul. | [Contracte și tabel de tranziții](contracte.md) |
| Cine poate vedea raportul? | C4–C5 și C7 permit publicarea integrală doar pentru proprietar, dacă evaluarea se încheie înainte de abandon. | [Scenarii normale și excepționale](verificari.md) |
| Cine suportă costul unei reîncercări? | C6 și D4 rezervă maximul la nivel de sesiune și cont. Un apel expirat poate fi facturat chiar dacă rezultatul este ignorat. | [Protocol I4–I5](contracte.md) și [model Python](model.py) |
| Cum se împart responsabilitățile? | D1–D3 separă agenții, accesul la modele, backend-ul și interfața. Un monolit modular permite tranzacții comune pentru deciziile care depind de aceeași stare. | [Alternative, interfețe și impactul schimbării](decizii.md) |

## Ce am aflat din verificări

Modelul a parcurs 12 stări abstracte, 96 de perechi stare–eveniment și 93 312 secvențe de operații asupra bugetului. [Revizuirea într-un context separat](verificari.md) a identificat o limită a primei versiuni. Plafonul contului putea ascunde absența controlului pe sesiune. După adăugarea unui al doilea plafon de test, eliminarea intenționată a controlului a făcut verificarea să eșueze. Modelul presupune tranzacții atomice. Calitatea feedbackului și integrarea reală cu furnizorul rămân de evaluat.

Verificările rulează prin [GitHub Actions](https://github.com/mariad765/just_get_a_job/actions) la push și pull request, folosind [configurația CI](.github/workflows/model.yml). Comanda echivalentă este `python3 model.py`. Pentru reproducere în container se pot folosi `docker build -t job-amss .` și `docker run --rm job-amss`.

## Ce rămâne deschis

Propunem trei întrebări fixe și un catalog local de fișe. Dacă se acceptă o clarificare după prima întrebare, trei răspunsuri pot acoperi doar două întrebări principale. [Analiza schimbării](decizii.md) urmărește efectele asupra identității, progresului, bugetului și raportului. Mai trebuie validate sensul tipului de job, actualizarea fișelor, retenția datelor și limitele de facturare.

## Echipa și contribuțiile

Antonie Chirilus și Maracine Constantin-Razvan (406), Turculeț Alexandru-Ioan și Dobre Maria-Adina (408). Tema și delimitarea celor patru componente provin din descrierea echipei. Codex a redactat această propunere și a verificat modelul. [Registrul contribuțiilor și mesajul pentru Teams](echipa.md) separă sarcinile propuse de contribuțiile individuale, încă neconfirmate.
