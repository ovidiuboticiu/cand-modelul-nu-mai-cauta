"""Se repetă rezultatul la alte generări? Regulile sunt în PROTOCOL.md, testul 1.

Întrebările din confirmare, doar cu întrebarea (C1) și cu „Răspunde într-o propoziție.” la final (C2), x 2 modele x 4 semințe noi = 320 de cereri.
Se urmărește doar primul răspuns. Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului): python scripts/repetare.py
"""
import json, random, sys, time, urllib.request
import lmstudio as v0
from confirmare import cere
from formulari import AICI, MODELE

SEMINTE = [2, 3, 4, 5]  # la confirmare a fost 1


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    intrebari = json.loads((AICI / "data" / "intrebari_confirmare.json").read_text(encoding="utf-8")); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    out = AICI / "rezultate" / "repetare"; out.mkdir(parents=True, exist_ok=True)
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps(v0.mediu(), ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, v, s) for q in intrebari for v in ("C1", "C2") for s in SEMINTE]
        random.Random(20261227 + nr).shuffle(plan); cale = out / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"], r["samanta"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True)
        for i, (q, v, s) in enumerate(plan, 1):
            if (q["nr"], v, s) in facute: continue
            corp, t0 = {**cere(model, are, q, v), "seed": s}, time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                print(f"  {i}: eroare, se reia data viitoare: {e}", flush=True); lipsesc.append(f"{model} {q['nr']} {v} {s}"); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}
            rand = {"model": model, "nr": q["nr"], "varianta": v, "samanta": s, "mesaje": corp["messages"], "unealta": bool(m.get("tool_calls")), "apeluri": [c["function"] for c in m.get("tool_calls") or []], "text": m.get("content") or "",
                    "oprire": r["choices"][0].get("finish_reason"), "tokeni_gandire": (u.get("completion_tokens_details") or {}).get("reasoning_tokens"), "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']} {v}, sămânța {s}: {'a căutat' if rand['unealta'] else 'a răspuns direct'} | {rand['durata_s']} s", flush=True)
    print("\nGata. Rezultatele sunt în rezultate/repetare" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
