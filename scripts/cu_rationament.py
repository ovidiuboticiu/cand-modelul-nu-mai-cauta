"""Mai oprește fraza căutarea când raționamentul e pornit? Regulile sunt în PROTOCOL.md, testul 6.

20 de întrebări, cu și fără „Răspunde într-o propoziție.”, x 2 modele = 80 de cereri cu raționamentul pornit. Se urmărește doar primul răspuns.
Perechea cu raționamentul oprit vine din testul 4: aceleași mesaje, aceeași sămânță.
Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului), după ce s-au terminat testele 4 și 5:
  python scripts/cu_rationament.py             rularea
  python scripts/cu_rationament.py --raport    numărătoarea, după rulare
"""
import argparse, json, random, sys, time, urllib.request
from statistics import median
import lmstudio as v0
from formulari import AICI, MODELE, cere as cere_veche
from instructiune_completa import SAMANTA, VARIANTE as TOATE

VARIANTE = {v: TOATE[v][1] for v in ("N", "F")}
OUT = AICI / "rezultate" / "cu_rationament"


def cere(model, q, v):
    c = cere_veche(model, True, q, "V7")
    if VARIANTE[v]: c["messages"][0]["content"] += " " + VARIANTE[v]
    # raționamentul consumă din aceeași limită, de aceea limita e mai mare decât în celelalte teste
    return {**c, "seed": SAMANTA, "reasoning_effort": "medium", "max_tokens": 3000}


def randuri(cale): return [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []


def verdict(n_oprit, f_oprit, n_pornit, f_pornit):
    """Întâi dacă fraza mai oprește căutarea, apoi dacă raționamentul o readuce."""
    s = n_pornit - f_pornit
    return ("oprește căutarea" if s >= 5 else "nu contează" if abs(s) <= 2 else "neclar",
            "nimic de readus" if n_oprit - f_oprit < 5 else "readuce căutarea" if f_pornit >= n_oprit - 2 else "ajută în parte" if f_pornit >= f_oprit + 5 else "nu ajută")


def raport():
    nr = sorted(q["nr"] for q in json.loads((AICI / "data" / "intrebari_confirmare.json").read_text(encoding="utf-8")))
    for m in MODELE:
        p, o = randuri(OUT / f"{m}.jsonl"), [x for x in randuri(AICI / "rezultate" / "instructiune_completa" / f"{m}.jsonl") if x["date"] == "complet" and x["mod"] in VARIANTE]
        k, fara = {}, 0
        for v in VARIANTE:
            a, b = [x for x in p if x["varianta"] == v], [x for x in o if x["mod"] == v]
            if any(sorted(x["nr"] for x in g) != nr or any(x["samanta"] != SAMANTA for x in g) for g in (a, b)): print(f"Incomplet sau cu dubluri: {m} {v}, {len(a)} cu raționament, {len(b)} fără."); return
            k[v] = sum(bool(next(y for y in x["conversatie"] if y["role"] == "assistant").get("tool_calls")) for x in b), sum(x["unealta"] for x in a)
            g = sorted(x["tokeni_gandire"] or 0 for x in a); fg = sum(x == 0 for x in g); fara = max(fara, fg)
            print(f"{m} {v}: caută {k[v][0]} din 20 fără raționament, {k[v][1]} din 20 cu | răspunsuri fără raționament, deși era cerut: {fg} | tokeni de raționament, mediana {median(g):.1f} | tăiate {sum(x['oprire'] == 'length' for x in a)} | goale {sum(not x['unealta'] and not x['text'].strip() for x in a)} | durata mediană {median(x['durata_s'] for x in a):.1f} s")
        if fara > 2: print(f"{m}: fără verdict, raționamentul nu a pornit în peste 2 răspunsuri din 20."); continue
        a, b = verdict(k["N"][0], k["F"][0], k["N"][1], k["F"][1])
        print(f"{m}: cu raționamentul pornit, fraza {a}; față de fraza fără raționament: {b}")


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--raport", action="store_true")
    if p.parse_args().raport: return raport()
    intrebari = json.loads((AICI / "data" / "intrebari_confirmare.json").read_text(encoding="utf-8")); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        plan = [(q, v) for q in intrebari for v in VARIANTE]; random.Random(20261231 + nr).shuffle(plan); cale = OUT / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"]) for r in randuri(cale)}
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True)
        for i, (q, v) in enumerate(plan, 1):
            if (q["nr"], v) in facute: continue
            corp, t0 = cere(model, q, v), time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
                print(f"  {i}: eroare, se reia data viitoare: {e} {det[:200]}", flush=True); lipsesc.append(f"{model} {q['nr']} {v}"); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}; g = (u.get("completion_tokens_details") or {}).get("reasoning_tokens")
            rand = {"model": model, "nr": q["nr"], "varianta": v, "samanta": SAMANTA, "mesaje": corp["messages"], "setari": {k: x for k, x in corp.items() if k not in ("messages", "tools")}, "unealta": bool(m.get("tool_calls")), "apeluri": [c["function"] for c in m.get("tool_calls") or []],
                    "text": m.get("content") or "", "rationament": m.get("reasoning_content") or m.get("reasoning") or "", "oprire": r["choices"][0].get("finish_reason"), "tokeni_gandire": g, "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']} {v}: gata | {rand['durata_s']} s{'' if g else ' | atenție: fără raționament'}", flush=True)
    print("\nGata. Rezultatele sunt în rezultate/cu_rationament" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
