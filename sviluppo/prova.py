"""Prova l'app in un browser vero. Uso, dalla cartella del repository: python3 sviluppo/prova.py
Serve playwright e Chrome. Le schermate finiscono in /tmp/prova-*.png"""
import functools, http.server, os, shutil, threading
from playwright.sync_api import sync_playwright
RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=RADICE))
threading.Thread(target=srv.serve_forever, daemon=True).start()
err = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'), args=['--no-sandbox'])
    for nome, w, h in (('computer', 1280, 900), ('telefono', 390, 844)):
        pg = br.new_context(viewport={'width': w, 'height': h}, locale='it-IT', timezone_id='Europe/Rome').new_page()
        pg.on('pageerror', lambda e: err.append(str(e)))
        pg.route('**raw.githubusercontent**', lambda r: r.fulfill(status=404))  # usa i dati locali
        pg.goto(f'http://127.0.0.1:{srv.server_port}/'); pg.wait_for_selector('[data-altra]')
        pg.click('[data-altra]'); pg.select_option('#ac', index=1); pg.select_option('#at', index=2); pg.click('#falt .btn.p')
        for k in ('gol', 'corner', 'cartellini', 'tiri', 'sot'):
            pg.click(f'[data-k={k}]')
            for lato in ('tot', 'casa', 'trasf') + (() if k in ('gol', 'cartellini') else ('chi',)):
                pg.click(f'[data-lato={lato}]'); pg.fill('#q', '2,5'); pg.fill('#o1', '3')
                if lato == 'chi': pg.fill('#o2', '4')
                t = pg.inner_text('#ver')
                assert 'Value bet' in t and 'Margine' in t, (k, lato, t)
        v = pg.evaluate("[valuta(.7,2).no===''&&valuta(.7,2).stake>=.01, valuta(.3,2).no!=='', valuta(.9,1.5).no!=='', valuta(.99,2).stake<=.2]")
        assert all(v), v
        f = pg.evaluate("[[.53,2],[.58,2],[.65,2]].map(([p,q])=>{const v=valuta(p,q);return [v.fascia,+(v.pieno*100).toFixed(2),+(v.stake*100).toFixed(2)]})")
        assert [x[0] for x in f] == ['basso', 'medio', 'alto'] and all(abs(x[2] - x[1] / 2) < .011 for x in f), f
        s = pg.evaluate("[['corner',6,4],['tiri',14,10],['sot',5,4]].map(([k,a,b])=>confronto(a,b,PARAMS[k].phiT).reduce((x,y)=>x+y,0))")
        assert all(abs(x - 1) < 1e-6 for x in s), s
        pg.screenshot(path=f'/tmp/prova-{nome}.png', full_page=True)
        for t in ('reg', 'ris', 'met'): pg.click(f'nav [data-t={t}]')
        assert pg.evaluate('document.documentElement.scrollWidth') <= w, 'pagina piu larga dello schermo'
    br.close()
assert not err, err
print('Tutto a posto')
