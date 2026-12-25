"""Model finit pentru C3–C7. Fiecare pas reprezintă o tranzacție."""
from itertools import product

def pas(stare, act):
    faza, rasp, raport = stare
    if faza in ('final', 'abandon', 'esec') or act == 'strain':
        return stare
    if act == 'stop':
        return ('abandon', rasp, False)
    if faza == 'preg' and act == 'plan':
        return ('activ', (), False)
    if faza in ('preg', 'eval') and act == 'invalid':
        return ('esec', rasp, False)
    if faza == 'activ' and act == len(rasp)+1:
        return ('eval' if act == 3 else 'activ', rasp+(act,), False)
    if faza == 'eval' and act == 'raport':
        return ('final', rasp, True)
    return stare

initial = ('preg', (), False)
actiuni = ['plan', 1, 2, 3, 'raport', 'invalid', 'stop', 'strain']
vazute = {initial}
coada = [initial]
while coada:
    s = coada.pop()
    for a in actiuni:
        t = pas(s, a)
        f, r, exista = t
        assert r in [(), (1,), (1,2), (1,2,3)]
        assert exista == (f == 'final')
        if f in ('eval','final'):
            assert len(r) == 3
        if s[0] in ('final','abandon','esec') or a == 'strain' or a in s[1]:
            assert t == s
        if t not in vazute:
            vazute.add(t)
            coada.append(t)
print(len(vazute), 'stări,', len(vazute)*len(actiuni), 'perechi stare-eveniment')
s = initial
for a in ['plan',1,1,3,2,3]:
    s = pas(s,a)
assert s == ('eval',(1,2,3),False)
assert pas(pas(s,'stop'),'raport')[0] == 'abandon'
assert pas(pas(s,'raport'),'stop')[0] == 'final'

class Registru:
    """Două sesiuni cu câte 3 unități deja consumate."""
    def __init__(self, total=10):
        self.total = total
        self.baza = 6
        self.sume = {'A':3, 'B':3}
        self.deschise, self.inchise = {}, set()

    def pas(self, eveniment):
        i = eveniment.upper()
        cont = 'A' if i == 'R' else i
        if eveniment.isupper() and i not in self.inchise and i not in self.deschise:
            if self.sume[cont]+3 <= 8 and sum(self.sume.values())+3 <= self.total:
                self.deschise[i] = 3
                self.sume[cont] += 3
        elif eveniment.islower() and i in self.deschise:
            self.sume[cont] += 1-self.deschise.pop(i)
            self.inchise.add(i)
        assert max(self.sume.values()) <= 8 and sum(self.sume.values()) <= self.total
        assert sum(self.sume.values()) == self.baza+sum(self.deschise.values())+len(self.inchise)
        return i in self.deschise

# La nivel de registru, R este doar un al doilea ID din A.
for total in (10,12):
    for ordine in product('ABRabr', repeat=6):
        reg = Registru(total)
        for e in ordine:
            reg.pas(e)
print(2*6**6, 'secvențe de buget verificate')

class Evaluare:
    def __init__(self, total, consum=3):
        self.reg = Registru(total)
        self.reg.sume['A'] = consum
        self.reg.baza = consum+3
        self.stare = s
        self.curent = None
        self.porneste('A')

    def porneste(self, i):
        if self.reg.pas(i):
            self.curent = i
        else:
            self.stare = pas(self.stare,'invalid')

    def timeout(self, i):
        if self.curent != i:
            return
        self.curent = None
        if i == 'A':
            self.porneste('R')
        else:
            self.stare = pas(self.stare,'invalid')

    def rezultat(self, i):
        self.reg.pas(i.lower())
        if self.curent == i:
            self.stare = pas(self.stare,'raport')
            self.curent = None

ev = Evaluare(12)
ev.timeout('A')
assert ev.stare[0] == 'esec' and ev.reg.deschise == {'A':3}
ev = Evaluare(12,1)
ev.timeout('A')
assert ev.curent == 'R'
ev.rezultat('A')
ev.rezultat('A')
assert ev.reg.sume['A'] == 5 and ev.stare == s
ev.rezultat('R')
assert ev.stare[0] == 'final' and ev.reg.sume['A'] == 3
ev = Evaluare(12,1)
ev.timeout('A')
ev.timeout('R')
ev.rezultat('R')
assert ev.stare[0] == 'esec'
print('Scenarii de reîncercare trecute')

# Același punct de intrare pentru GitHub Actions și Docker.
if __name__ == '__main__':
    import unittest
    import test_simulare
    unittest.main(module=test_simulare, verbosity=2)
