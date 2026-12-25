"""Se repetă pe întrebări noi și la alte modele? Regulile sunt în note/test_confirmare.md.

20 de întrebări noi x 5 variante x 7 modele = 700 de cereri. Se urmărește doar primul răspuns.
Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului): python scripts/confirmare.py
Doar unele modele: python scripts/confirmare.py --modele qwen3.5-4b qwen3.5-9b
"""
import argparse, json, random, sys, time, urllib.request
import lmstudio as v0
from formulari import AICI, cere as cere_veche

MODELE = ["qwen3.5-4b", "qwen3.5-9b", "ministral-3-3b-instruct-2512", "granite-4.1-8b", "gemma-4-e4b-it", "ministral-3-8b-instruct-2512", "gemma-4-12b-it"]
# nume: (mesaj de sistem, după întrebare)
VARIANTE = {
    "C1": ("", ""),
    "C2": ("", "Răspunde într-o propoziție."),
    "C3": ("Răspunde într-o propoziție.", ""),
    "C4": ("", "Răspunde scurt."),
    "C5": ("După ce ai rezultatul, răspunde într-o propoziție.", ""),
}


def cere(model, are_gandire, q, v):
    sistem, dupa = VARIANTE[v]
    c = cere_veche(model, are_gandire, q, "V7")  # doar întrebarea; restul cererii rămâne ca în testele anterioare
    c["messages"] = ([{"role": "system", "content": sistem}] if sistem else []) + [{"role": "user", "content": " ".join(x for x in (q["text"], dupa) if x)}]
    return c


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--modele", nargs="+", default=MODELE, choices=MODELE); a = p.parse_args()
    intrebari = json.loads((AICI / "data" / "intrebari_confirmare.json").read_text(encoding="utf-8"))
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    out = AICI / "rezultate" / "confirmare"; out.mkdir(parents=True, exist_ok=True)
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    lipsesc = []
    for model in a.modele:
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, v) for q in intrebari for v in VARIANTE]
        random.Random(20261225 + MODELE.index(model)).shuffle(plan)  # aceeași ordine la reluare
        cale = out / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True); la_rand = 0
        for i, (q, v) in enumerate(plan, 1):
            if (q["nr"], v) in facute: continue
            corp, t0 = cere(model, are, q, v), time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
                print(f"  {i}: eroare, se reia data viitoare: {e} {det[:300]}", flush=True); lipsesc.append(f"{model} {q['nr']} {v}"); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}; g = (u.get("completion_tokens_details") or {}).get("reasoning_tokens")
            rand = {"model": model, "nr": q["nr"], "varianta": v, "mesaje": corp["messages"], "unealta": bool(m.get("tool_calls")), "apeluri": [c["function"] for c in m.get("tool_calls") or []],
                    "text": m.get("content") or "", "oprire": r["choices"][0].get("finish_reason"), "tokeni_gandire": g, "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']} {v}: {'a căutat' if rand['unealta'] else 'a răspuns direct'} | {rand['durata_s']} s{' | atenție: a gândit' if g else ''}", flush=True)
            la_rand = la_rand + 1 if g else 0
            if la_rand == 3: print("  Gândire la trei cereri la rând: trec la modelul următor. Trimite captura asta.", flush=True); lipsesc.append(model); break
    print("\nGata. Rezultatele sunt în rezultate/confirmare" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
