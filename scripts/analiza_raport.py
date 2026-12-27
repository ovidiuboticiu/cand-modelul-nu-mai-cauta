"""Cifrele raportului, din răspunsurile salvate și din încadrările finale. Nu pornește niciun model.

Rulare (din folderul repo-ului): python scripts/analiza_raport.py
Scrie rezultate/analiza_raport.json. Intervalele sunt exploratorii: extragere repetată a întrebărilor (bootstrap), 10.000 de reluări, fixate cu o sămânță.
"""
import json, random
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "rezultate"
Q = ("qwen3.5-4b", "qwen3.5-9b")
linii = lambda p: [json.loads(l) for l in (R / p).read_text(encoding="utf-8").splitlines()]
citeste = lambda p: json.loads((R / p).read_text(encoding="utf-8"))



def rot(x, zecimale):
    """Rotunjire obișnuită, o singură dată, pe valori zecimale exacte."""
    return float(Decimal(x).quantize(Decimal(1).scaleb(-zecimale), ROUND_HALF_UP))


sec = lambda r: Decimal(str(r["durata_s"]))


def interval(d, n=10000):
    """Diferența medie pe întrebare, în căutări din 20, cu interval percentilic de 95%."""
    g = random.Random(20261226); k = len(d); s = sorted(sum(g.choices(d, k=k)) / k * 20 for _ in range(n))
    return [round(sum(d) / k * 20, 1), round(s[int(.025 * n)], 1), round(s[int(.975 * n) - 1], 1)]


def tabel(folder, modele):
    a, x = {}, {}
    for m in modele:
        for r in linii(f"{folder}/{m}.jsonl"):
            k = f"{m}|{r['varianta']}" + (f"|{r['samanta']}" if folder == "repetare" else "")
            a[k] = a.get(k, 0) + r["unealta"]; x[k, r["nr"]] = int(r["unealta"])
    return a, x


out = {}
for f in ("formulari", "formulari_cauza"): out[f] = tabel(f, Q)[0]
modele = sorted(p.stem for p in (R / "confirmare").glob("*.jsonl"))
a, x = tabel("confirmare", modele); out["confirmare"] = a; nr = sorted({n for _, n in x})
out["confirmare_interval_C2_C1"] = {m: interval([x[f"{m}|C2", n] - x[f"{m}|C1", n] for n in nr]) for m in modele}
out["confirmare_interval_C3_C1"] = {m: interval([x[f"{m}|C3", n] - x[f"{m}|C1", n] for n in nr]) for m in modele}
a, x = tabel("engleza", Q); out["engleza"] = a
a, x = tabel("repetare", Q); out["repetare"] = a
out["repetare_interval"] = {m: interval([sum(x[f"{m}|C2|{s}", n] - x[f"{m}|C1|{s}", n] for s in (2, 3, 4, 5)) / 4 for n in nr]) for m in Q}
a, x = tabel("instructiuni", Q); out["instructiuni"] = a
rem, y = {}, {}
for m in Q:
    for r in linii(f"remediu/{m}.jsonl"):
        k = f"{m}|{r['mod']}|{r['date']}"; v = rem.setdefault(k, {"n": 0, "cautat": 0, "corect_program": 0, "secunde": Decimal(0), "tokeni_intrare": 0, "tokeni_iesire": 0})
        v["n"] += 1; v["cautat"] += bool(r["apeluri"]); v["corect_program"] += bool(r["corect"]); v["secunde"] += sec(r); v["tokeni_intrare"] += r["tokeni"]["intrare"]; v["tokeni_iesire"] += r["tokeni"]["iesire"]; y[k, r["nr"]] = int(bool(r["corect"]))
for v in rem.values(): v["secunde"] = rot(v["secunde"] / v["n"], 1); v["tokeni_intrare"] = round(v["tokeni_intrare"] / v["n"]); v["tokeni_iesire"] = round(v["tokeni_iesire"] / v["n"])
cor, kc = citeste("citire_corectitudine/corectitudine_finala.json"), citeste("citire_corectitudine/cheie_citire.json"); y2 = {(k, n): 0 for k, n in y}
for i, z in kc.items():
    k = f"{z['model']}|{z['mod']}|complet"; rem[k][cor[i]] = rem[k].get(cor[i], 0) + 1; y2[k, z["nr"]] = int(cor[i] == "corect")
for k, v in rem.items():
    if k.endswith("complet"): v["contine_valoarea"] = v.pop("corect_program"); [v.setdefault(c, 0) for c in ("corect", "neclar", "greșit")]
    else: v.pop("corect_program")
out["remediu"] = rem
out["remediu_interval"] = {f"{m}|{z}-P": interval([y[f"{m}|{z}|complet", n] - y[f"{m}|P|complet", n] for n in nr]) for m in Q for z in "LDS"}
out["remediu_interval_citire"] = {f"{m}|{z}-P": interval([y2[f"{m}|{z}|complet", n] - y2[f"{m}|P|complet", n] for n in nr]) for m in Q for z in "LDS"}
f, k = citeste("citire_finala/date_inventate_final.json"), citeste("citire_finala/cheie_citire.json"); inv = {}
for i, z in k.items():
    v = inv.setdefault(f"{z['model']}|{z.get('varianta') or z['mod'] + '|fara_informatie'}", {"da": 0, "nehotarate": 0}); v["da"] += f[i] == "da"; v["nehotarate"] += f[i] == "nehotărât"
out["inventii_teste_finale"] = inv
for nume, fis, da in (("formulari", "citire_finala", "inventat"), ("confirmare", "date_inventate_final", True), ("engleza", "date_inventate_final", True)):
    f, k = citeste(f"{nume}/{fis}.json"), citeste(f"{nume}/cheie_citire.json"); t = {x: 0 for x in out[nume]}
    for i, (m, _, v) in k.items(): t[f"{m}|{v}"] += f[i] == da
    out[f"inventii_{nume}"] = t


def acord(a, b):
    n, e = len(a), sum(a.count(x) * b.count(x) for x in set(a)); p = sum(x == z for x, z in zip(a, b))
    return {"n": n, "acord": p, "kappa": rot(Decimal(n * p - e) / (n * n - e), 2)}


out["acord"] = {}
for nume, folder, prefix in (("formulari", "formulari", ""), ("confirmare", "confirmare", ""), ("engleza", "engleza", ""), ("remedii_fara_informatie", "citire_finala", "a"), ("instructiuni", "citire_finala", "b"), ("corectitudine", "citire_corectitudine", ""), ("instructiune_completa_fara_informatie", "citire_finala_2", "a"), ("instructiune_completa_corectitudine", "citire_finala_2", "b")):
    a, b = citeste(f"{folder}/citire_claude.json"), citeste(f"{folder}/citire_chatgpt.json"); d = lambda x: x["D"] if isinstance(x, dict) else x
    c = [i for i in a if i.startswith(prefix)]; out["acord"][nume] = acord([d(a[i]) for i in c], [d(b[i]) for i in c])
# Testele 8–10: căutările și intervalele. Răspunsurile corecte și inventate de la testul 8 se refac cu analiza_teste_4_6.py.
c8, x8 = {}, {}
for m in modele:
    for r in linii(f"instructiune_completa/{m}.jsonl"):
        k = f"{m}|{r['mod']}|{r['date']}"; c8[k] = c8.get(k, 0) + bool(r["apeluri"]); x8[k, r["nr"]] = int(bool(r["apeluri"]))
out["instructiune_completa"] = c8
out["instructiune_completa_interval"] = {f"{m}|{v}-F": interval([x8[f"{m}|{v}|complet", n] - x8[f"{m}|F|complet", n] for n in nr]) for m in Q for v in ("N", "A", "B", "G", "GF", "GK", "H", "R")}
out["fara_unealta"] = tabel("fara_unealta", Q)[0]
a, x = tabel("cu_rationament", Q); out["cu_rationament"] = a
out["cu_rationament_interval"] = {f"{m}|{e}": interval(d) for m in Q for e, d in (("F-N, pornit", [x[f"{m}|F", n] - x[f"{m}|N", n] for n in nr]), ("F pornit - F oprit", [x[f"{m}|F", n] - x8[f"{m}|F|complet", n] for n in nr]))}
durate = {}
for folder in ("formulari", "formulari_cauza", "confirmare", "engleza", "repetare", "remediu", "instructiuni", "instructiune_completa", "fara_unealta", "cu_rationament"):
    rr = [r for p in sorted((R / folder).glob("*.jsonl")) for r in linii(f"{folder}/{p.name}")]; durate[folder] = {"cereri": len(rr), "ore": rot(sum(sec(r) for r in rr) / 3600, 2), "gandire": sum((r.get("tokeni_gandire") or (r.get("tokeni") or {}).get("gandire") or 0) > 0 for r in rr), "taiate": sum(r.get("oprire") == "length" or "length" in r.get("opriri", []) for r in rr)}
out["durate"] = durate
(R / "analiza_raport.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k not in ("formulari", "formulari_cauza")}, ensure_ascii=False))
