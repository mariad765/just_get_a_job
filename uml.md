# Atlas UML · versiunea 0.3

[Surse PlantUML](diagrame.puml) · [Cazuri de utilizare și actori](scenarii.md) · [Matrice de verificare](trasabilitate.md)

Cele șapte figuri se regenerează împreună cu PlantUML 1.2025.4 și Graphviz prin comanda `java -jar plantuml.jar -charset UTF-8 diagrame.puml`. Modelele descriu proiectarea țintă. [Prototipul](simulare.py) acoperă un subset.

## Clase și identitate

![Clase și multiplicități](clase.png)

Multiplicitatea 0..2 permite refuzul înainte de trimitere. O a doua încercare nu creează o a doua operație logică. Fiecare observație trebuie să indice un răspuns din aceeași sesiune. Cheile compuse și invarianții sunt detaliați în [modelul domeniului](domeniu.md).

## Stările interviului

![Tranziții permise](stari.png)

Gărzile folosesc valoarea lui k înainte de scriere. Pentru ultima tranziție din Activă, k trece de la 2 la 3. O citire, o confirmare repetată sau o decontare separată nu schimbă starea interviului. [Tabelul complet](contracte.md) definește refuzurile.

## Secvența interviului

![Pregătire și răspunsuri](interviu.png)

Traseul presupune o potrivire validă. Bucla se încheie după trei poziții confirmate, indiferent de numărul solicitărilor HTTP. Confirmarea și citirea următoarei întrebări sunt operații distincte.

## Secvența evaluării

![Rezultat întârziat și reîncercare](evaluare.png)

Exemplul urmărește succesul direct sau expirarea primei încercări urmată de un rezultat valid la a doua. Dacă ambele expiră, se aplică ramura de eșec definitiv din diagrama de stări. Decontarea nu acordă drept de publicare.

## Componente și interfețe

![Dependențe statice și portul de furnizor](componente.png)

Săgețile indică utilizarea unei dependențe. A solicită o operație prin B fără a alege furnizorul. Adaptorul real și simulatorul sunt alternative. Datele comune rămân sub controlul tranzacțiilor C. [Deciziile D1–D4](decizii.md) explică limitele.

## Deployment propus

![Noduri și conexiuni](deployment.png)

API-ul și lucrătorul sunt două procese ale aceleiași aplicații modulare. Numai API-ul are nevoie de acces la PDF. Lucrătorul primește competențe extrase și răspunsuri. GitHub Actions rulează în izolare. [Dockerfile](Dockerfile) împachetează verificările, iar nodurile de producție rămân de implementat.
