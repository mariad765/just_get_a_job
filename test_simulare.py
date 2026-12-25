import unittest
from unittest.mock import Mock
from simulare import Agenti, MockLLM, Gateway, Buget, Client, Sesiune, demo

PLAN = (('SQL','Q1','K1'), ('SQL','Q2','K2'), ('HTTP','Q3','K3'))
RAPORT = [(i, f'K{i}', 'observație', 'exercițiu') for i in range(1,4)]


class A(unittest.TestCase):
    def setUp(self):
        self.port = Mock()
        self.a = Agenti(self.port)

    def test_plan(self):
        self.port.cere.side_effect = [['SQL'], PLAN]
        self.assertEqual(self.a.pregateste('S', ['SQL']), PLAN)

    def test_inventat(self):
        self.port.cere.return_value = ['HTTP']
        with self.assertRaises(ValueError):
            self.a.pregateste('S', ['SQL'])
        self.assertEqual(self.port.cere.call_count, 1)

    def test_duplicat(self):
        self.port.cere.side_effect = [['SQL'], PLAN[:2]+(('SQL',' q1 ','K'),)]
        with self.assertRaises(ValueError):
            self.a.pregateste('S', ['SQL'])

    def test_incomplet(self):
        with self.assertRaises(ValueError):
            self.a.evalueaza('S', PLAN, ['unu'])
        self.port.cere.assert_not_called()


class B(unittest.TestCase):
    def test_timeout(self):
        g = Gateway(MockLLM((16,1,'vechi'), (2,1,'nou')))
        self.assertEqual(g.cere('S','x',{}), 'nou')
        self.assertEqual((g.timp, g.sume['S']), (18,4))
        g.deconteaza(1,1)
        g.deconteaza(1,1)
        self.assertEqual(g.sume['S'], 2)
        with self.assertRaises(ValueError):
            g.deconteaza(1,2)

    def test_termen(self):
        g = Gateway(MockLLM((15,3,'ok')), cont=3, sesiune=3)
        self.assertEqual(g.cere('S','x',{}), 'ok')
        self.assertEqual(g.sume['S'], 3)

    def test_cont(self):
        g = Gateway(MockLLM((1,2,'ok')), cont=4)
        g.cere('S','x',{})
        with self.assertRaises(Buget):
            g.cere('T','x',{})
        self.assertEqual(len(g.llm.calls), 1)

    def test_sesiune(self):
        g = Gateway(MockLLM((16,0,None)), sesiune=5)
        with self.assertRaises(Buget):
            g.cere('S','x',{})
        self.assertEqual(g.sume['S'], 3)

    def test_dublu(self):
        g = Gateway(MockLLM(*[(20,1,None)]*2))
        with self.assertRaises(TimeoutError):
            g.cere('S','x',{})
        self.assertEqual((g.timp,len(g.llm.calls)), (31,2))

    def test_permanent(self):
        g = Gateway(MockLLM((1,0,ValueError())))
        with self.assertRaises(ValueError):
            g.cere('S','x',{})
        self.assertEqual(len(g.llm.calls), 1)


class C(unittest.TestCase):
    def setUp(self):
        self.s = Sesiune('Ana', PLAN)

    def complet(self):
        for i in range(1,4):
            self.s.raspunde('Ana', i, 'x')

    def test_acces(self):
        for u in ('Bob', None):
            for op, args in [(self.s.raspunde,(1,'x')), (self.s.citeste,()),
                             (self.s.abandoneaza,())]:
                with self.assertRaises(PermissionError):
                    op(u,*args)
        self.assertEqual(self.s.citeste('Ana'), ('Activa',0,'Q1'))

    def test_conflict(self):
        self.s.raspunde('Ana',1,'x')
        for poz, text in [(1,'y'), (2,' '), (3,'x')]:
            with self.assertRaises(ValueError):
                self.s.raspunde('Ana',poz,text)
        self.assertEqual(self.s.raspunsuri, ['x'])

    def test_invalid(self):
        self.complet()
        initial = tuple(self.s.raspunsuri)
        self.s.publica(RAPORT[:2]+[RAPORT[1]])
        self.assertEqual((self.s.stare,self.s.raport), ('Esuata',()))

        self.assertEqual(self.s.istoric('Ana'), (initial, 'poziție duplicată'))
        with self.assertRaises(PermissionError):
            self.s.istoric('Bob')

    def test_abandon(self):
        self.complet()
        self.s.abandoneaza('Ana')
        self.s.publica(RAPORT)
        self.assertEqual((self.s.stare,self.s.raport), ('Abandonata',()))

    def test_final(self):
        self.complet()
        self.s.publica(RAPORT)
        with self.assertRaises(ValueError):
            self.s.abandoneaza('Ana')
        self.assertEqual(self.s.raspunde('Ana',3,' x '),3)
        self.assertEqual(self.s.raport, tuple(RAPORT))


class D(unittest.TestCase):
    def test_retea(self):
        api = Mock()
        api.citeste.return_value = ('Activa',1,'Q2')
        api.raspunde.side_effect = [TimeoutError(),2]
        ui = Client(api,'Ana')
        with self.assertRaises(TimeoutError):
            ui.trimite('r')
        with self.assertRaises(ValueError):
            ui.trimite('alt text')
        self.assertEqual(ui.retrimite(), 2)
        self.assertEqual([x.args for x in api.raspunde.call_args_list],
                         [('Ana',2,'r')]*2)

    def test_terminal(self):
        api = Mock()
        api.citeste.return_value = ('Finalizata',3,None)
        with self.assertRaises(ValueError):
            Client(api,'Ana').trimite('r')
        api.raspunde.assert_not_called()


class Integrare(unittest.TestCase):
    def test_flux(self):
        s = demo()
        self.assertEqual((s.stare,len(s.raport)), ('Finalizata',3))
        self.assertIn('mereu',s.raport[0][2])


class Web(unittest.TestCase):
    def test_http(self):
        from server import Handler, ThreadingHTTPServer
        from threading import Thread
        from http.client import HTTPConnection
        import json
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            Thread(target=server.serve_forever,daemon=True).start()
            try:
                http = HTTPConnection(*server.server_address,timeout=4)
                def post(cookie='', **data):
                    http.request('POST','/api',json.dumps(data),
                                 {'Content-Type':'application/json','Cookie':cookie})
                    r = http.getresponse()
                    self.assertEqual(r.status,200)
                    return json.loads(r.read()), r.getheader('Set-Cookie')
                d, key = post(op='start',rol='Frontend',cv='CSS')
                self.assertEqual(d['k'],0)
                self.assertEqual(post(op='citeste')[0],{})
                key = key.split(';')[0]
                for i in [1,1,2,3]:
                    d,_ = post(key,op='raspuns',id=d['id'],poz=i,text='test')
                    self.assertEqual(d['k'],i)
                self.assertEqual((len(d['raport']),d['cost']),(3,3))
                http.close()
            finally:
                server.shutdown()


class Profil(unittest.TestCase):
    def test_combinatii(self):
        from server import Demo
        plans = set()
        for rol in ('Backend', 'Frontend'):
            for nivel in ('Junior','Mid','Senior'):
                for tip in ('Full-time','Part-time'):
                    demo = Demo(rol, 'SQL HTTP HTML CSS', nivel, tip)
                    plans.add(demo.s.plan)
                    for i in range(1,4):
                        demo.comanda(dict(id=demo.id, op='raspuns', poz=i, text='test'))
                    self.assertEqual(demo.date()['stare'],'Finalizata')
                    self.assertEqual(demo.date()['tip'],tip)
                    self.assertEqual(demo.date()['nivel'],nivel)
        self.assertEqual(len(plans),12)

    def test_selectie(self):
        from server import Demo
        for nivel,tip in [('Invalid','Full-time'),('Mid','')]:
            with self.assertRaises(ValueError):
                Demo('Backend','SQL',nivel,tip)
        self.assertEqual(Demo('Frontend','CSS').s.plan[0][0],'CSS')

    def test_format(self):
        from server import competente_pdf, LIMITA_PDF
        for raw in [b'nu este pdf', b'%PDF-'+b' '*LIMITA_PDF]:
            with self.assertRaises(ValueError):
                competente_pdf(raw)
