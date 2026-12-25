"""Demonstrație locală. Nu expuneți acest server pe internet."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie
from pathlib import Path
from secrets import token_urlsafe
from time import monotonic
import json
import re
from threading import Lock
from simulare import Agenti, Gateway, MockLLM, Sesiune


class Demo:
    def __init__(self, rol, cv):
        self.activ = monotonic()
        self.id = token_urlsafe(16)
        self.gateway = Gateway(MockLLM())
        self.agenti = Agenti(self.gateway)
        termeni = re.findall(r'\b(?:SQL|HTTP|CSS|HTML)\b', cv.upper())
        plan = self.agenti.pregateste(self.id, termeni, rol)
        self.s = Sesiune(self.id, plan)
        self.rol = rol

    def comanda(self, data):
        if data['id'] != self.id:
            raise ValueError
        if data['op'] == 'stop':
            self.s.abandoneaza(self.id)
        elif data['op'] == 'raspuns':
            if type(data['poz']) is not int or not isinstance(data['text'], str) or len(data['text']) > 2000:
                raise ValueError
            self.s.raspunde(self.id, data['poz'], data['text'])
            if self.s.stare == 'Evaluare':
                self.s.publica(self.agenti.evalueaza(self.id, self.s.plan, self.s.raspunsuri))
        else:
            raise ValueError

    def date(self):
        self.activ = monotonic()
        stare, k, q = self.s.citeste(self.id)
        return dict(id=self.id, stare=stare, k=k, q=q, rol=self.rol,
                    cost=self.gateway.sume[self.id], raport=self.s.raport,
                    intrebari=[r[1] for r in self.s.plan[:k]],
                    istoric=self.s.raspunsuri, motiv=self.s.motiv)


sesiuni = {}
mutex = Lock()


class Handler(BaseHTTPRequestHandler):
    def raspuns(self, date, status=200, cookie=None):
        html = isinstance(date, bytes)
        body = date if html else json.dumps(date).encode()
        self.send_response(status)
        self.send_header('Content-Type', ('text/html' if html else 'application/json')+'; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'")
        if cookie:
            self.send_header('Set-Cookie', f'job={cookie}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/':
            return self.raspuns(Path(__file__).with_name('index.html').read_bytes())
        self.raspuns({}, 404)

    def do_POST(self):
        with mutex:
            self.connection.settimeout(5)
            self.post()
    def post(self):
        if self.path != '/api' or self.headers.get('Content-Type') != 'application/json':
            return self.raspuns({}, 400)
        for key in list(sesiuni):
            if monotonic()-sesiuni[key].activ > 1800:
                del sesiuni[key]
        try:
            n = int(self.headers.get('Content-Length', '0'))
            if not 0 < n <= 32000:
                raise ValueError
            data = json.loads(self.rfile.read(n))
            cookie = SimpleCookie(self.headers.get('Cookie','')).get('job')
            key = cookie.value if cookie else ''
            item = sesiuni.get(key)
            if data['op'] == 'start':
                if item and item.s.stare == 'Activa':
                    return self.raspuns(item.date())
                if len(sesiuni) >= 500:
                    return self.raspuns(dict(eroare='Demo ocupat.'),503)
                nou = Demo(data['rol'], data['cv'])
                sesiuni.pop(key, None)
                key = token_urlsafe(32)
                sesiuni[key] = nou
                return self.raspuns(nou.date(), cookie=key)
            if not item:
                return self.raspuns({})
            if data['op'] != 'citeste':
                item.comanda(data)
            self.raspuns(item.date())
        except (ValueError, KeyError, TypeError, RecursionError):
            self.raspuns(dict(eroare='Verifică datele și competențele pentru rol sau reîncarcă pagina.'),400)


if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
