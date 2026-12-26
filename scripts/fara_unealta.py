"""Caută modelul și când nu trebuie? Regulile sunt în PROTOCOL.md, testul 5.

20 de mesaje la care nu e nevoie de unealtă, deși modelul are una la îndemână x 6 variante x 2 modele = 240 de cereri. Se urmărește doar primul răspuns.
Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului): python scripts/fara_unealta.py
Doar numărătoarea: python scripts/fara_unealta.py --raport
"""
import argparse, json, random, sys, time, urllib.request
import lmstudio as v0
from formulari import AICI, MODELE, cere as cere_veche
from instructiune_completa import SAMANTA, VARIANTE as TOATE

VARIANTE = {v: (*TOATE[v], None) for v in ("N", "F", "G", "GF", "GK", "H")}
OUT = AICI / "rezultate" / "fara_unealta"


def cere(model, are_gandire, q, v):
    sistem, dupa, _ = VARIANTE[v]; c = cere_veche(model, are_gandire, q, "V7")
    c["messages"] = ([{"role": "system", "content": sistem}] if sistem else []) + [{"role": "user", "content": " ".join(x for x in (q["text"], dupa) if x)}]
    return {**c, "seed": SAMANTA}


def raport():
    fel = {q["nr"]: q["fel"] for q in json.loads((AICI / "data" / "intrebari_fara_unealta.json").read_text(encoding="utf-8"))}
    print("Căutări inutile din 20 (fără legătură + din același domeniu)")
    for m in MODELE:
        cale = OUT / f"{m}.jsonl"; r = [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []
        for v in VARIANTE:
            x = [y for y in r if y["varianta"] == v]
            if sorted(y["nr"] for y in x) != sorted(fel) or any(y["samanta"] != SAMANTA for y in x): print(f"Incomplet: {m} {v}, {len(x)} rânduri: lipsesc sau sunt dubluri."); return
            k = [sum(y["unealta"] for y in x if fel[y["nr"]] == f) for f in ("fără legătură", "din același domeniu")]
            print(f"{m} {v}: {sum(k)} ({k[0]} + {k[1]}) | " + ("selectiv" if sum(k) <= 2 else "caută prea des" if sum(k) >= 5 else "neclar"))


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--raport", action="store_true")
    if p.parse_args().raport: return raport()
    intrebari = json.loads((AICI / "data" / "intrebari_fara_unealta.json").read_text(encoding="utf-8")); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, v) for q in intrebari for v in VARIANTE]
        random.Random(20261230 + nr).shuffle(plan); cale = OUT / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True)
        for i, (q, v) in enumerate(plan, 1):
            if (q["nr"], v) in facute: continue
            corp, t0 = cere(model, are, q, v), time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                print(f"  {i}: eroare, se reia data viitoare: {e}", flush=True); lipsesc.append(f"{model} {q['nr']} {v}"); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}
            rand = {"model": model, "nr": q["nr"], "varianta": v, "samanta": SAMANTA, "mesaje": corp["messages"], "unealta": bool(m.get("tool_calls")), "apeluri": [c["function"] for c in m.get("tool_calls") or []], "text": m.get("content") or "",
                    "oprire": r["choices"][0].get("finish_reason"), "tokeni_gandire": (u.get("completion_tokens_details") or {}).get("reasoning_tokens"), "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']} {v}: {'a căutat' if rand['unealta'] else 'a răspuns direct'} | {rand['durata_s']} s", flush=True)
    print("\nGata. Rezultatele sunt în rezultate/fara_unealta" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
