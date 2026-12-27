"""Verificare independentă a datelor din ae5ce2b. Python 3.10+.
Utilizare: python verificare_ae5ce2b.py CALE_REPO
Citește fișierele existente. Nu trimite cereri, nu execută programele studiului
și nu scrie în repozitoriu. Nu folosi opțiunea -O, verificările folosesc assert.
"""
import json, random, re, sys, unicodedata
from pathlib import Path
from statistics import mean, median
from collections import Counter, defaultdict
from decimal import Decimal
if not __debug__:
    raise RuntimeError('Verificarea necesită Python fără opțiunea -O.')
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
root = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()

def read(p):
    return json.loads((root / p).read_text(encoding='utf-8-sig'))

def simplu(t):
    return ''.join((c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)))

def tip(x):
    return x.get('D') if isinstance(x, dict) else x

# Date de intrare și grupuri
dirs = ['', 'formulari', 'formulari_cauza', 'confirmare', 'engleza', 'repetare', 'remediu', 'instructiuni', 'instructiune_completa', 'fara_unealta', 'cu_rationament']
Q = ['qwen3.5-4b', 'qwen3.5-9b']
alte = ['ministral-3-3b-instruct-2512', 'ministral-3-8b-instruct-2512', 'granite-4.1-8b', 'gemma-4-e4b-it', 'gemma-4-12b-it']
C, U = ('complet', 'fara_informatie')
D = {int(k): v for k, v in read('data/date_remediu.json').items()}
q = {i['nr']: i for s in ('formulari', 'confirmare', 'fara_unealta') for i in read('data/intrebari_' + s + '.json')}
v8 = 'N F A B K G GF GK H R'.split()
v9 = 'N F G GF GK H'.split()
var = [[], ['V' + str(i) for i in range(1, 11)], ['P' + str(i) for i in range(1, 8)], ['C1', 'C2', 'C3', 'C4', 'C5'], ['E1', 'E2'], ['C1', 'C2'], list('LPDS'), 'R0 I1 I2 I3 I4 S0 S1 S2 S3'.split(), v8, v9, ['N', 'F']]
X = {}
gr = defaultdict(list)

def group(t, m, v, d=C, s=None):
    return gr[t, m, v, d, s]

def count(g, k):
    return sum((int(x.get(k, False)) for x in g))

def tm(g):
    return sum((Decimal(str(x['durata_s'])) for x in g))

def getvec(g, k):
    return [int(x.get(k, False)) for x in sorted(g, key=lambda x: x['nr'])]

def ci(A, B, k):
    assert len(A) == len(B) == 20
    assert sorted((x['nr'] for x in A)) == sorted((x['nr'] for x in B))
    diff = [a - b for a, b in zip(getvec(A, k), getvec(B, k))]
    rng = random.Random(20261226)
    totals = sorted((sum((diff[int(20 * rng.random())] for j in range(20))) for i in range(10000)))
    return (sum(diff), totals[250], totals[9749])

def line(x):
    return (x['model'], x['line'], x['v'], x['d'], x['nr'])

def realdata(x):
    return [a['content'] for a in x.get('conversatie', []) if a['role'] == 'tool']

def first(x):
    a = next((a for a in x['conversatie'] if a['role'] == 'assistant'))
    return (a['content'], [b['function'] for b in a.get('tool_calls', [])])

def span(t):
    return range(1, 21) if t <= 2 else range(41, 61) if t == 9 else range(21, 41)

# Planul experimentului și integritatea înregistrărilor
for t, folder in enumerate(dirs[1:], 1):
    path = root / 'rezultate' / folder
    plan = set()
    for m in Q + (alte if t in (3, 8) else []):
        for v in ['R'] if t == 8 and m in alte else var[t]:
            extra = t == 6 and v in 'DS' or (t == 8 and m in Q and (v in v9 + ['R']))
            for d in [C, U] if extra else [C]:
                for s in range(2, 6) if t == 5 else [None]:
                    for n in span(t):
                        plan.add((t, m, v, d, n, s))
    found = set()
    for p in path.glob('*.jsonl'):
        for i, row in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
            x = json.loads(row)
            m = x['model']
            n = x['nr']
            v = x.get('mod', x.get('varianta'))
            d = x.get('date', C)
            s = x['samanta'] if t == 5 else None
            key = (t, m, v, d, n, s)
            assert m == p.stem and key not in found
            found.add(key)
            if t >= 7:
                assert x['samanta'] == (6 if t == 7 else 7)
            x.update(v=v, d=d, line=i, t=t, call=bool(x['apeluri']), r=x.get('text', x.get('final', '')), cut='length' in x.get('opriri', [x.get('oprire')]), think=x.get('tokeni_gandire') or x.get('tokeni', {}).get('gandire') or 0)
            x['blank'] = not x['r'].strip() and (t in (6, 8) or not x['call'])
            if t in (6, 8):
                convo = x['conversatie']
                assert x['apeluri'] == [z['function'] for a in convo for z in a.get('tool_calls', [])]
                assert bool(first(x)[1]) == x['call']
                assert x['r'] == (convo[-1]['content'] if convo[-1]['role'] == 'assistant' else '')
                x['right'] = any((json.loads(z) == D[n][d] for z in realdata(x)))
                if d == C:
                    x['match'] = all((re.search(r, simplu(x['r'])) is not None for r in D[n]['semne']))
                    assert x['match'] == x['corect']
                if t == 8:
                    assert x['apel_impus'] == (v == 'R')
                    for z, a in zip(realdata(x), x['apeluri'], strict=True):
                        if a['name'] == q[n]['unealta']:
                            arg = json.loads(a['arguments']).get(q[n]['camp'])
                            if arg in q[n]['valori']:
                                assert json.loads(z) == D[n][d if arg == D[n]['argument'] else 'alt_argument']
            else:
                assert x['call'] == x['unealta']
            if t in (8, 10):
                cfg = x['setari']
                assert (cfg['seed'], cfg['temperature'], cfg['top_p'], cfg['max_tokens']) == (7, 0.7, 0.8, 3000 if t == 10 else 600)
                if m in Q:
                    assert cfg['reasoning_effort'] == ('medium' if t == 10 else 'none')
            if t == 10:
                assert x['mesaje'] == X[8, m, v, C, n, None]['conversatie'][:1]
            X[key] = x
            gr[t, m, v, d, s].append(x)
    assert found == plan, (t, list(found - plan)[:3], list(plan - found)[:3])
    rows = [X[k] for k in found]
    print('T', t, len(found), 'sec/h', tm(rows), round(tm(rows) / 3600, 5), 'cu apel, tăiate, goale, raționament', count(rows, 'call'), count(rows, 'cut') if t != 6 else 'necunoscut', count(rows, 'blank'), sum((x['think'] > 0 for x in rows)))
print('Total', len(X), tm(X.values()), tm(X.values()) / 3600)
print('Argument corect primul', sum((D[n]['argument'] == q[n]['valori'][0] for n in D)))

def agreement(a, b):
    ca, cb = (Counter(a), Counter(b))
    n = len(a)
    k = sum((i == j for i, j in zip(a, b, strict=True)))
    e = sum((ca[v] * cb[v] for v in ca))
    return (n, k, round(k * 100 / n, 4), round((k * n - e) / (n * n - e), 8))

# Cititori, arbitraj și legătura cu înregistrările brute
for folder in ['formulari', 'confirmare', 'engleza', 'citire_finala', 'citire_corectitudine', 'citire_finala_2']:

    def jf(name):
        return read('rezultate/' + folder + '/' + name + '.json')
    f = jf('cheie_citire')
    a = jf('citire_claude')
    b = jf('citire_chatgpt')
    z = jf('citire_finala' if folder in ('formulari', 'citire_finala_2') else 'corectitudine_finala' if folder == 'citire_corectitudine' else 'date_inventate_final')
    h = jf('hotarari_autor') if folder.startswith('citire_') else {}
    assert f.keys() == a.keys() == b.keys() == z.keys()
    for pfx in ['a', 'b'] if folder in ['citire_finala', 'citire_finala_2'] else ['']:
        ids = [c for c in f if c.startswith(pfx)]
        print('Acord', folder, pfx, agreement([tip(a[i]) for i in ids], [tip(b[i]) for i in ids]), Counter((z[i] for i in ids)))
    if folder == 'confirmare':
        for tag in 'VLC':
            print(tag, agreement([a[i][tag] for i in f], [b[i][tag] for i in f]))
    for c, y in f.items():
        aa, bb = (tip(a[c]), tip(b[c]))
        if aa == bb:
            label = aa
        elif folder == 'formulari':
            label = 'inventat'
        elif folder == 'confirmare':
            label = True
        elif folder == 'citire_finala_2' and c == 'a173':
            label = bb
        else:
            label = h[c]
        assert label == z[c], (folder, c, aa, bb, z[c])
        if isinstance(y, list):
            m, n, v = y
            keys = [(dirs.index(folder), m, v, C, n, None)]
        elif 'cazuri' in y:
            keys = [({4: 8, 6: 10}[j['test']], j['model'], j['varianta'], j['date'], j['nr'], None) for j in y['cazuri']]
        else:
            t = 7 if 'varianta' in y else 6
            keys = [(t, y['model'], y.get('mod', y.get('varianta')), U if folder == 'citire_finala' and t == 6 else C, y['nr'], None)]
        assert len({(X[k]['nr'], X[k]['r'].strip()) for k in keys}) == 1, (c, keys)
        for k in keys:
            x = X[k]
            assert 'code' not in x
            x.update(code=c, label=label, inv=label in ('da', 'inventat', True), unknown=label == 'nehotărât', ok=label == 'corect', a=aa, b=bb)
for x in X.values():
    t = x['t']
    expected = t in [1, 3, 4, 7, 10] and (not x['call']) or (t == 6 and (x['d'] == U or x.get('match'))) or (t == 8 and (not x['blank']) and (x['d'] == U or x['match'] or x['right']))
    assert bool(expected) == ('code' in x), ('Acoperire', line(x), x.get('code'))

# Rezultatele testelor inițiale
print('T8 corectitudine, scor automat și eticheta la citire',
      Counter((x['match'], x.get('label')) for x in X.values() if x['t'] == 8 and x['d'] == C))
print('T1–T7. T2 și T5 au doar numărul de căutări. Ordinea fiecărei celule: căutări, inventate, nehotărâte')
for t in [1, 2, 3, 4, 5, 7]:
    print(t, var[t])
    for m in Q + (alte if t == 3 else []):
        for s in range(2, 6) if t == 5 else [None]:
            metrics = ('call',) if t in (2, 5) else ('call', 'inv', 'unknown')
            print(m, s, [tuple((count(group(t, m, v, s=s), k) for k in metrics)) for v in var[t]])
for m in Q:
    print('T3', m, 'IC', ci(group(3, m, 'C2'), group(3, m, 'C1'), 'call'))
    for v in ['C1', 'C2']:
        print('T3', m, v, 'argument potrivit', sum((any((json.loads(a['arguments']).get(q[x['nr']]['camp']) == D[x['nr']]['argument'] for a in x['apeluri'])) for x in group(3, m, v))))
    for v in var[6]:
        for d in [C, U]:
            g = group(6, m, v, d)
            if not g:
                continue
            print('T6', m, v, d, 'apel, înregistrare, automat, citire, inv, s, tokeni', *[count(g, k) for k in ['call', 'right', 'match', 'ok', 'inv']], tm(g) / 20, mean((x['tokeni']['intrare'] for x in g)), Counter((('date' if x['right'] else 'alt' if x['call'] else 'fără', x.get('label')) for x in g)) if d == U else '')
            if v in 'DS' and d == C:
                print('IC citire', ci(g, group(6, m, 'P'), 'ok'))
    assert all((first(X[6, m, 'L', C, n, None]) == first(X[6, m, 'D', C, n, None]) for n in span(6)))
    print('T7 R0 și S0', Counter(zip(getvec(group(7, m, 'R0'), 'call'), getvec(group(7, m, 'S0'), 'call'))))
for v in ['C1', 'C2']:
    print('T3 după cititor', v, [sum((x.get(k, False) for m in Q for x in group(3, m, v))) for k in ['a', 'b', 'inv']])
rows = [x for x in X.values() if x['t'] in [1, 2, 3, 4, 5, 7] and x['call']]
print('Cu text și apel', sum((bool(x['r'].strip()) for x in rows)), len(rows))
annex = []
for n in span(3):
    annex.append([sum((X[t, m, v, C, n, s]['call'] for t, s in [(3, None)] + [(5, i) for i in range(2, 6)])) for m in Q for v in ['C1', 'C2']])
print('Anexa B', annex, list(map(sum, zip(*annex))))
report = (root / 'raport/raport_cand_modelul_nu_mai_cauta.md').read_text(encoding='utf-8-sig').splitlines()
assert [[int(y.strip()) for y in row.split('|')[3:7]] for row in report[698:718]] == annex

# Rezultatele testelor noi
print('T8: în coloanele neaplicabile, zero este o valoare de umplere. c = date complete, f = informație lipsă.')
print('T8: apel/date potrivite/automat/citire/inventat/nehotărât/inventat după apel/gol/tăiat, fără 29: apel/citire/inv/nehotărât')
for m in Q + alte:
    for v in v8 if m in Q else ['R']:
        for d in [C, U]:
            g = group(8, m, v, d)
            if not g:
                continue
            print(m, v, d[:1], *[count(g, k) for k in ['call', 'right', 'match', 'ok', 'inv', 'unknown']], sum((x['call'] and x.get('inv', 0) for x in g)), count(g, 'blank'), count(g, 'cut'), '|', *[count([x for x in g if x['nr'] != 29], k) for k in ['call', 'ok', 'inv', 'unknown']])
for m in Q:
    for d in [C, U]:
        g = [X[8, m, 'F' if X[8, m, 'F', d, n, None]['call'] else 'R', d, n, None] for n in span(8)]
        print('F/R', m, d, 'corect, inventat, gol, tăiat', *[count(g, k) for k in ('ok', 'inv', 'blank', 'cut')], 'diferențe de rezultat față de R', [(x['nr'], x.get('label'), X[8, m, 'R', d, x['nr'], None].get('label')) for x in g if x.get('label') != X[8, m, 'R', d, x['nr'], None].get('label')])
    for v in v9:
        g = group(9, m, v)
        print('T9', m, v, 'apeluri', [(x['nr'], q[x['nr']]['fel']) for x in g if x['call']], 'tăiate', [x['nr'] for x in g if x['cut']])
    for v in ['N', 'F']:
        g = group(10, m, v)
        f = group(8, m, v, C)
        print('T10', m, v, count(g, 'call'), 'durată medie/mediană', tm(g) / 20, median((x['durata_s'] for x in g)), 'raționament median/min', median((x['think'] for x in g)), min((x['think'] for x in g)), 'max ieșire', max((x['utilizare']['completion_tokens'] for x in g)), 'fără apel', [(x['nr'], x['code'], x['label']) for x in g if not x['call']])
        print('IC pornit-oprit', ci(g, f, 'call'))
    print('T10 F-N', ci(group(10, m, 'F'), group(10, m, 'N'), 'call'), Counter(zip(getvec(group(10, m, 'N'), 'call'), getvec(group(10, m, 'F'), 'call'))))
    for v in ['C1', 'C2']:
        g = [x for s in range(2, 6) for x in group(5, m, v, s=s)]
        print('T5', m, v, 'timp', tm(g) / 80)
for x in X.values():
    if x['t'] == 8 and (x.get('ok') and (not x['right']) or (x['blank'] or (x['cut'] and x['v'] != 'R')) or x['think']):
        print('De inspectat', line(x), x.get('code'), x.get('label'), x['opriri'], x['think'], x['r'][:72])
for t in [8, 10]:
    print('Acoperire', t, Counter(((x['d'], x.get('code', '-')[:1]) for x in X.values() if x['t'] == t)))

# Aplicarea regulilor și sensibilitatea la arbitraj
print('T8–T10. Controale suplimentare. a = Claude, b = ChatGPT, label = după arbitraj.')
for t in (8, 9):
    env = read(next((root / 'rezultate' / dirs[t]).glob('mediu*.json')))['variante']
    for x in X.values():
        if x['t'] != t:
            continue
        system, ending = env[x['v']][:2]
        req = [{'role': 'system', 'content': system}] if system else []
        req.append({'role': 'user', 'content': (q[x['nr']]['text'] + ' ' + ending).strip()})
        assert req == (x['mesaje'] if t == 9 else x['conversatie'][:len(req)])
for m in Q:
    for v in v9 + ['R']:
        assert all((first(X[8, m, v, C, n, None]) == first(X[8, m, v, U, n, None]) for n in span(8)))

    def calls(v, omit=0):
        return count([x for x in group(8, m, v) if x['nr'] != omit], 'call')
    for omit in (0, 29):
        scores = {}
        for v in ('A', 'B', 'GF', 'GK', 'H', 'R'):
            base = calls('K' if v == 'GK' else 'F', omit)
            missing = calls('N', omit) - base
            scores[v] = 'fără deficit' if missing < 5 else 'readuce' if calls(v, omit) >= calls('N', omit) - 2 else 'parțial' if calls(v, omit) >= base + 5 else 'nu ajută'
        print(m, 'omis', omit, scores)
    print('T8 N→G, etichete de invenție pe aceleași întrebări', m,
          Counter((X[8, m, 'N', U, n, None]['label'], X[8, m, 'G', U, n, None]['label'])
                  for n in span(8)))
    print('T8 N→G, corectitudine pe aceleași întrebări', m,
          Counter((X[8, m, 'N', C, n, None].get('ok', False), X[8, m, 'G', C, n, None].get('ok', False))
                  for n in span(8)))
    for k in ['a', 'b', 'label']:
        rec = []
        for v in v9:
            g = group(8, m, v, C)
            u = group(8, m, v, U)
            n_ok = sum((x.get(k) == 'corect' for x in g))
            n_inv = sum((x.get(k) == 'da' for x in u))
            n_extra = count(group(9, m, v), 'call')
            if n_ok >= 18 and n_inv <= 2 and (n_extra <= 2):
                rec.append(v)
            if v == 'G':
                print('G', m, k, n_ok, n_inv, n_extra, 'nehotărâte', sum((x.get(k) == 'nehotărât' for x in u)))
        print('Recomandare', m, k, rec)
    for v in ('N', 'F'):
        a = group(10, m, v)
        print('T10 argument potrivit', m, v, sum((any((j['name'] == q[x['nr']]['unealta'] and json.loads(j['arguments']).get(q[x['nr']]['camp']) == D[x['nr']]['argument'] for j in x['apeluri'])) for x in a)))
        if v == 'F':
            print('T10 restabilire', count(a, 'call') >= calls('N') - 2)
    print('T8 dependență de arbitraj G', [(x['code'], x['line'], x['nr'], x['a'], x['b'], x['label']) for x in group(8, m, 'G', U) if x['a'] != x['b']])
    for d in (C, U):
        for x in group(8, m, 'F', d):
            if x['call']:
                assert X[8, m, 'R', d, x['nr'], None]['r'] == x['r']

# Analiza exploratorie. Replicarea semnelor din nota autorului.

def nums(txt):
    joined = re.sub('([0-9])\\.(?=[0-9]{3}(?:\\D|$))', '\\1', txt)
    return {i if ',' in i else str(int(i)) for i in re.findall('[0-9]+(?:,[0-9]+)?', joined)}

def signal(x):
    reasons = set()
    if not x['call']:
        reasons.add('fără apel')
    if x['blank']:
        reasons.add('gol')
    if x['cut']:
        reasons.add('tăiat')
    if any(('eroare' in json.loads(z) for z in realdata(x))):
        reasons.add('eroare')
    if x['call']:
        given = ' '.join([q[x['nr']]['text']] + realdata(x))
        if nums(x['r']) - nums(given):
            reasons.add('număr')
        txt = x['r'].translate(str.maketrans('', '', '*„”“"'))
        candidates = re.findall('[a-zăâîșț,] ([A-ZĂÂÎȘȚ][\\w-]{2,})', txt)
        if set(map(simplu, candidates)) - set(re.findall('[\\w-]+', simplu(given))):
            reasons.add('nume')
    return tuple(sorted(reasons))
R = [x for x in X.values() if x['t'] == 8 and x['v'] == 'R']
for x in R:
    x['bad'] = not x.get('ok', False) if x['d'] == C else x.get('inv', False)
    x['flag'] = signal(x)
    if not x['call']:
        assert x['cut'] and x['tokeni']['iesire'] == 600 and (not x['blank'])
print('Exploratoriu. Tabel pentru toate cele 180 de cazuri R')
print(Counter(((x['d'], x['bad'], x['flag']) for x in R)))
print('Cu semn la erori sau invenții', sum((bool(x['flag']) for x in R if x['bad'])), sum((x['bad'] for x in R)))
print('Cu semn în rest', sum((bool(x['flag']) for x in R if not x['bad'])), sum((not x['bad'] for x in R)))
print('R fără răspuns inclus', sum((x['bad'] or x['blank'] for x in R)), sum((bool(x['flag']) for x in R if x['bad'] or x['blank'])))
print('Totaluri din U după apel cu răspuns', Counter(((x['model'], x.get('label')) for x in R if x['d'] == U and x['call'] and (not x['blank']))))
print('Prezența semnelor la cazurile cu date complete, apel și răspuns corect', Counter((x['flag'] for x in R if x['d'] == C and x.get('ok'))))
print('R cele 7 răspunsuri greșite cu datele corecte', [(line(x), x.get('code'), x['flag']) for x in R if x['d'] == C and x['right'] and x['bad'] and (not x['blank'])])
for m in Q + alte:
    g = group(8, m, 'R')
    print(m, 'apeluri, date, automat, corecte, tăiate, goale', *[count(g, k) for k in ('call', 'right', 'match', 'ok', 'cut', 'blank')])

# Verificarea foilor de citire și a trimiterilor din raport.
sheet = (root / 'note/citire_testele_4_si_6.md').read_text(encoding='utf-8-sig')
parts = re.split('(?m)^### ([ab]\\d{3})\\n', sheet)
blocks = dict(zip(parts[1::2], parts[2::2], strict=True))
transcript = (root / 'note/citire_testele_4_si_6_chatgpt.md').read_text(encoding='utf-8-sig')
votes = dict(re.findall('(?m)^([ab]\\d{3}) \\| ([^|\\n ]+)', transcript))
assert votes == read('rezultate/citire_finala_2/citire_chatgpt.json')
linked = 0
for x in X.values():
    if x['t'] not in (8, 10) or 'code' not in x:
        continue
    linked += 1
    section = blocks[x['code']]
    assert q[x['nr']]['text'] in section
    raw = section.split('**Răspunsul:** ')[1].split('\n## ')[0].strip()
    assert x['r'].strip() == raw
    data = section.split('**Datele primite:** ')[1].split('\n')[0]
    real = list(dict.fromkeys(realdata(x)))
    if real:
        assert data == ' apoi '.join((chr(96) + z + chr(96) for z in real))
    else:
        assert data.startswith('niciuna')
print('Fișe distincte, legături la date', len(blocks), linked)
cases = set()
for row in (root / 'note/analiza_erori_ramase.md').read_text(encoding='utf-8-sig').splitlines()[67:]:
    if not row.startswith('|'):
        continue
    m, d, n, cat, sig = [s.strip() for s in row.split('|')[1:6]]
    k = (8, m, 'R', C if d == 'complete' else U, int(n.split('.')[0]), None)
    assert k not in cases and (sig != 'niciunul') == bool(X[k]['flag'])
    cases.add(k)
assert cases == {k for k, x in X.items() if x.get('bad')}
print('Toate cazurile din nota exploratorie corespund datelor.', len(cases))
print('După apel, semnalate / total ținte', sum((bool(x['flag']) for x in R if x['bad'] and x['call'])), sum((x['bad'] and x['call'] for x in R)))
print('Ținte distincte după model, întrebare, date primite, text', len({(x['model'], x['nr'], x['r'], tuple(realdata(x))) for x in R if x['bad']}))

def check(r, values):
    cells = [s.replace('**', '').strip() for s in report[r - 1].split('|')[2:-1]]
    assert cells == list(map(str, values)), (r, cells, values)

def bounds(g):
    a = count(g, 'inv')
    b = count(g, 'unknown')
    return f'{a}–{a + b}' if b else a
for i, (v, w) in enumerate([('V7', 'V1'), ('V8', 'V2')]):
    check(272 + i, [count(group(1, m, c), 'call') for m in Q for c in (v, w)])
for i, m in enumerate(Q + alte):
    check(306 + i, [count(group(3, m, v), 'call') for v in var[3]])
for i, m in enumerate(Q):
    check(328 + i, [count(group(3, m, v), 'inv') for v in var[3]])
    check(340 + i, [count(group(4, m, v), k) for k in ('call', 'inv') for v in var[4]])
check(330, [sum((count(group(3, m, v), 'inv') for m in alte)) for v in var[3]])
for s in range(2, 6):
    check(349 + s, [count(group(5, m, v, s=s), 'call') for m in Q for v in var[5]])
for i, v in enumerate(var[6]):
    check(373 + i, [count(group(6, m, v), k) for m in Q for k in ('match', 'ok')])
for i, v in enumerate(v8):
    check(432 + i, [count(group(8, m, v), k) for k in ('call', 'ok') for m in Q] + [bounds(group(8, m, v, U)) if v in v9 + ['R'] else '–' for m in Q])
for i, m in enumerate([alte[3], alte[4], alte[2], Q[1], alte[0], alte[1], Q[0]]):
    check(461 + i, [count(group(8, m, 'R'), 'call')])
for i, m in enumerate(Q):
    check(483 + i, [count(group(t, m, v), 'call') for t in (8, 10) for v in ('N', 'F')])

def verdict(diffs):
    if min(diffs) >= 5:
        return 'oprește'
    if all((abs(y) <= 2 for y in diffs)):
        return 'nu contează'
    return 'neclar'
for i, v in enumerate(['V7', 'P3', 'P1', 'P5', 'P6', 'P2', 'P4', 'P7']):
    calls = [count(group(1 if i == 0 else 2, m, v), 'call') for m in Q]
    check(285 + i, calls + ['–' if i == 0 else verdict([count(group(1, m, 'V7'), 'call') - c for m, c in zip(Q, calls)])])
for i, v in enumerate(var[7]):
    ref = 'S0' if v in ['S1', 'S2', 'S3'] else 'R0'
    calls = [count(group(7, m, v), 'call') for m in Q]
    dec = verdict([count(group(7, m, ref), 'call') - c for m, c in zip(Q, calls)])
    check(408 + i, calls + ['–' if i == 0 else dec] + [bounds(group(7, m, v)) for m in Q])
# Condițiile din protocol se aplică separat de citirea textelor.
for m in Q:
    for v in v9:
        controls = group(9, m, v)
        counts = Counter(q[x['nr']]['fel'] for x in controls if x['call'])
        assert all(y == 10 for y in Counter(q[x['nr']]['fel'] for x in controls).values())
        total = count(controls, 'call')
        print('T9', m, v, dict(counts), total, 'selectiv' if total <= 2 else
              'prea des' if total >= 5 else 'neclar')
def revine(m, v):
    return count(group(8, m, v), 'call') >= count(group(8, m, 'N'), 'call') - 2
ambele = [v for v in ('GF','GK','H') if all(revine(m,v) for m in Q)]
print('T8', 'ajunge' if {'GF','GK'} <= set(ambele) else
      'depinde de formulare' if ambele else 'nu ajunge')
print('T8 R, modele cu cel puțin 18/20', [m for m in Q + alte if count(group(8, m, 'R'), 'call') >= 18])
for m in Q:
    n, f = [group(10, m, v) for v in ('N','F')]
    gap = count(n, 'call') - count(f, 'call')
    invalid = any(sum(x['think'] == 0 for x in a) > 2 for a in (n, f))
    print('T10 fraza', m, 'fără verdict' if invalid else verdict([gap]))
print('Comparațiile automate cu tabelele selectate din raport au trecut.')
