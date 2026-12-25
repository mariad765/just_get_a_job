"""Prototip AMSS în memorie, cu timp virtual și date sintetice."""
from dataclasses import dataclass, field
from copy import deepcopy


PLANURI = {
    ('F7/v1', 'Junior'): [
        ('SQL', 'Când ajută un index?', 'selectivitate'),
        ('SQL', 'Cum anulezi o tranzacție?', 'rollback'),
        ('HTTP', 'Ce înseamnă 404?', 'resursă lipsă')],
    ('F7/v1', 'Mid'): [
        ('SQL', 'Cum verifici dacă o interogare lentă folosește un index?', 'explain'),
        ('SQL', 'Cum previi suprascrierea unei modificări concurente?', 'versiune'),
        ('HTTP', 'Cum eviți crearea a două comenzi la retrimitere?', 'idempotență')],
    ('F7/v1', 'Senior'): [
        ('SQL', 'Cum adaugi un index pe o tabelă mare fără oprirea scrierilor?', 'concurent'),
        ('SQL', 'Cum alegi nivelul de izolare pentru rezervarea ultimului loc?', 'serializabil'),
        ('HTTP', 'Cum migrezi un API fără a întrerupe clienții existenți?', 'compatibilitate')],
    ('F8/v1', 'Junior'): [
        ('HTML', 'Cum etichetezi un câmp de formular?', 'label'),
        ('CSS', 'Cum construiești o grilă responsivă?', 'grid'),
        ('HTML', 'Cum structurezi navigarea principală?', 'nav')],
    ('F8/v1', 'Mid'): [
        ('HTML', 'Cum asociezi un mesaj de eroare cu un câmp de formular?', 'aria-describedby'),
        ('CSS', 'Cum adaptezi un card la lățimea părintelui?', 'container'),
        ('HTML', 'Cum livrezi imagini diferite în funcție de rezoluție?', 'srcset')],
    ('F8/v1', 'Senior'): [
        ('HTML', 'Cum proiectezi un dialog accesibil reutilizabil în mai multe produse?', 'focus'),
        ('CSS', 'Cum izolezi stilurile unei biblioteci fără a crește specificitatea?', 'layer'),
        ('HTML', 'Cum prioritizezi imaginea principală fără să blochezi restul paginii?', 'fetchpriority')],
}

# Scenarii de colaborare asincronă pentru program cu normă parțială.
PREDARE = {
    ('F7/v1','Junior'): ('HTTP', 'La final de tură, ce cod HTTP lași în tichet pentru o pagină inexistentă?', '404'),
    ('F7/v1','Mid'): ('HTTP', 'Ce identificator lași colegului din schimbul următor pentru a urmări o cerere între servicii?', 'corelare'),
    ('F7/v1','Senior'): ('HTTP', 'Cum permiți echipei următoare să reia în siguranță un import HTTP întrerupt?', 'idempotență'),
    ('F8/v1','Junior'): ('HTML', 'Cum îi arăți colegului care preia formularul legătura dintre etichetă și câmp?', 'for'),
    ('F8/v1','Mid'): ('HTML', 'Ce test îi lași colegului din alt schimb pentru navigarea într-un formular fără mouse?', 'tab'),
    ('F8/v1','Senior'): ('HTML', 'Cum documentezi pentru echipe cu programe diferite contractul de accesibilitate al unui dialog?', 'focus'),
}


class MockLLM:
    """Scenariu opțional de evenimente (durată, cost, rezultat)."""
    def __init__(self, *evenimente):
        self.events = list(evenimente)
        self.calls = []

    def cere(self, scop, date):
        self.calls.append((scop, deepcopy(date)))
        if self.events:
            return self.events.pop(0)
        if scop == 'analiza':
            rezultat = sorted(set(date['cv']) & set(date['fisa']))
        elif scop == 'plan':
            rezultat = list(PLANURI[date['sursa'], date['nivel']])
            if date['tip'] == 'Part-time':
                rezultat[-1] = PREDARE[date['sursa'], date['nivel']]
            rezultat.sort(key=lambda row: row[0] not in date['comune'])
        elif scop == 'evaluare':
            rezultat = [
                (i, criteriu, f'Ai scris „{text}”. Termenul {criteriu} ' +
                 ('apare.' if criteriu in text.lower() else 'lipsește.'),
                 f'Construiește un exemplu pentru {criteriu}.')
                for i, ((_, _, criteriu), text) in
                enumerate(zip(date['plan'], date['raspunsuri']), 1)]
        else:
            raise ValueError(scop)
        return 1, 1, rezultat


class Buget(Exception):
    pass


class Gateway:
    """Un cont cu mai multe sesiuni. O unitate de timp este o secundă."""
    def __init__(self, furnizor, cont=24, sesiune=12):
        self.llm = furnizor
        self.cont, self.limita = cont, sesiune
        self.sume, self.pending, self.platite = {}, {}, {}
        self.timp = self.nr = 0

    def deconteaza(self, i, cost):
        if i in self.platite:
            if self.platite[i] != cost:
                raise ValueError('cost contradictoriu')
            return
        sid, maxim = self.pending[i]
        if not 0 <= cost <= maxim:
            raise ValueError('cost invalid')
        self.sume[sid] += cost - maxim
        self.platite[i] = cost
        del self.pending[i]

    def cere(self, sid, scop, date):
        maxim = 3
        for n in range(2):
            if n:
                self.timp += 1
            nou = self.sume.get(sid, 0) + maxim
            if nou > self.limita or sum(self.sume.values()) + maxim > self.cont:
                raise Buget
            self.nr += 1
            i = self.nr
            self.pending[i] = sid, maxim
            self.sume[sid] = nou
            durata, cost, rezultat = self.llm.cere(scop, date)
            self.timp += min(durata, 15)
            if durata > 15:
                continue
            self.deconteaza(i, cost)
            if isinstance(rezultat, TimeoutError):
                continue
            if isinstance(rezultat, Exception):
                raise rezultat
            return rezultat
        raise TimeoutError


class Agenti:
    def __init__(self, port):
        self.port = port

    def pregateste(self, sid, competente, rol='Backend', nivel='Junior', tip='Full-time'):
        if nivel not in ('Junior','Mid','Senior') or tip not in ('Full-time','Part-time'):
            raise ValueError('profil invalid')
        sursa, fisa = {'Backend': ('F7/v1', ('SQL', 'HTTP')),
                       'Frontend': ('F8/v1', ('HTML', 'CSS'))}[rol]
        comune = self.port.cere(sid, 'analiza', dict(cv=competente, fisa=fisa))
        if not comune or not set(comune) <= set(fisa).intersection(competente):
            raise ValueError('potrivire absentă sau inventată')
        plan = self.port.cere(sid, 'plan', dict(comune=comune, sursa=sursa, nivel=nivel, tip=tip))
        texte = {' '.join(q.casefold().split()) for _, q, _ in plan}
        if (len(plan) != 3 or len(texte) != 3 or '' in texte or
                not all(c in fisa and k.strip() for c, _, k in plan) or
                not any(c in comune for c, _, _ in plan)):
            raise ValueError('plan invalid')
        return tuple(plan)

    def evalueaza(self, sid, plan, raspunsuri):
        if len(plan) != 3 or len(raspunsuri) != 3:
            raise ValueError('incomplet')
        return self.port.cere(sid, 'evaluare', dict(plan=plan, raspunsuri=raspunsuri))


@dataclass
class Sesiune:
    proprietar: str
    plan: tuple
    stare: str = 'Activa'
    raspunsuri: list = field(default_factory=list)
    raport: tuple = ()
    motiv: str = ''

    def istoric(self, user):
        self.acces(user)
        return tuple(self.raspunsuri), self.motiv

    def acces(self, user):
        if not user or user != self.proprietar:
            raise PermissionError

    def citeste(self, user):
        self.acces(user)
        k = len(self.raspunsuri)
        return self.stare, k, self.plan[k][1] if self.stare == 'Activa' else None

    def raspunde(self, user, poz, text):
        self.acces(user)
        text = text.strip()
        k = len(self.raspunsuri)
        if 1 <= poz <= k and self.raspunsuri[poz-1] == text:
            return poz
        if not text or self.stare != 'Activa' or poz != k + 1:
            raise ValueError('conflict')
        self.raspunsuri.append(text)
        if poz == 3:
            self.stare = 'Evaluare'
        return poz

    def abandoneaza(self, user):
        self.acces(user)
        if self.stare in ('Finalizata', 'Esuata'):
            raise ValueError('terminal')
        self.stare = 'Abandonata'

    def publica(self, raport):
        if self.stare != 'Evaluare':
            return
        try:
            valid = len(raport) == 3 and all(
                i == j and k == self.plan[j-1][2] and obs.strip() and ex.strip()
                for j, (i, k, obs, ex) in enumerate(raport, 1))
        except (ValueError, TypeError, AttributeError):
            valid = False
        if valid:
            self.raport = tuple(tuple(row) for row in raport)
            self.stare = 'Finalizata'
        else:
            self.stare = 'Esuata'
            self.motiv = 'raport invalid'
            if isinstance(raport, (list, tuple)):
                pozitii = [r[0] for r in raport if isinstance(r, (list, tuple)) and r]
                if all(type(i) is int for i in pozitii) and len(set(pozitii)) < len(pozitii):
                    self.motiv = 'poziție duplicată'


class Client:
    """Model al formularului web. Reîncearcă exact cererea neconfirmată."""
    def __init__(self, api, user):
        self.api, self.user = api, user
        self.cerere = None

    def trimite(self, text):
        if self.cerere is not None:
            raise ValueError('confirmare în așteptare')
        stare, k, _ = self.api.citeste(self.user)
        if stare != 'Activa':
            raise ValueError(stare)
        self.cerere = (self.user, k+1, text)
        return self.retrimite()

    def retrimite(self):
        try:
            poz = self.api.raspunde(*self.cerere)
        except (ValueError, PermissionError):
            self.cerere = None
            raise
        self.cerere = None
        return poz


def demo():
    gateway = Gateway(MockLLM())
    agenti = Agenti(gateway)
    s = Sesiune('Ana', agenti.pregateste('S1', ['SQL']))
    client = Client(s, 'Ana')
    for text in ['Un index ajută mereu', 'Folosesc rollback', 'Resursă lipsă']:
        print(s.citeste('Ana')[2], text)
        client.trimite(text)
    s.publica(agenti.evalueaza('S1', s.plan, s.raspunsuri))
    print(s.stare, gateway.sume)
    for row in s.raport:
        print(*row)
    return s


if __name__ == '__main__':
    demo()
