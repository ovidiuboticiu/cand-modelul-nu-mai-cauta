"""Toate cifrele raportului, din răspunsurile salvate. Nu pornește niciun model.

Rulare (din folderul repo-ului): python scripts/analiza_raport.py
Scrie rezultate/analiza_raport.json. Intervalele sunt exploratorii: extragere repetată a întrebărilor (bootstrap), 10.000 de reluări, fixate cu o sămânță.
"""
import json, random
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "rezultate"
Q = ("qwen3.5-4b", "qwen3.5-9b")
linii = lambda p: [json.loads(l) for l in (R / p).read_text(encoding="utf-8").splitlines()]
citeste = lambda p: json.loads((R / p).read_text(encoding="utf-8"))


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
        k = f"{m}|{r['mod']}|{r['date']}"; v = rem.setdefault(k, {"n": 0, "cautat": 0, "corect": 0, "secunde": 0.0, "tokeni_intrare": 0, "tokeni_iesire": 0})
        v["n"] += 1; v["cautat"] += bool(r["apeluri"]); v["corect"] += bool(r["corect"]); v["secunde"] += r["durata_s"]; v["tokeni_intrare"] += r["tokeni"]["intrare"]; v["tokeni_iesire"] += r["tokeni"]["iesire"]; y[k, r["nr"]] = int(bool(r["corect"]))
for v in rem.values(): v["secunde"] = round(v["secunde"] / v["n"], 1); v["tokeni_intrare"] = round(v["tokeni_intrare"] / v["n"]); v["tokeni_iesire"] = round(v["tokeni_iesire"] / v["n"])
out["remediu"] = rem
out["remediu_interval"] = {f"{m}|{z}-P": interval([y[f"{m}|{z}|complet", n] - y[f"{m}|P|complet", n] for n in nr]) for m in Q for z in "LDS"}
f, k = citeste("citire_finala/date_inventate_final.json"), citeste("citire_finala/cheie_citire.json"); inv = {}
for i, z in k.items():
    v = inv.setdefault(f"{z['model']}|{z.get('varianta') or z['mod'] + '|fara_informatie'}", {"da": 0, "nehotarate": 0}); v["da"] += f[i] == "da"; v["nehotarate"] += f[i] == "nehotărât"
out["inventii_teste_finale"] = inv
durate = {}
for folder in ("formulari", "formulari_cauza", "confirmare", "engleza", "repetare", "remediu", "instructiuni"):
    rr = [r for p in sorted((R / folder).glob("*.jsonl")) for r in linii(f"{folder}/{p.name}")]; durate[folder] = {"cereri": len(rr), "ore": round(sum(r["durata_s"] for r in rr) / 3600, 2), "gandire": sum((r.get("tokeni_gandire") or (r.get("tokeni") or {}).get("gandire") or 0) > 0 for r in rr), "taiate": sum(r.get("oprire") == "length" for r in rr)}
out["durate"] = durate
(R / "analiza_raport.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k not in ("formulari", "formulari_cauza")}, ensure_ascii=False))
