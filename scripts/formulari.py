"""Ce formulare îl face pe același model să inventeze mai rar? Regulile sunt în note/test_formulari.md.

20 de întrebări x 10 variante x 2 modele = 400 de cereri, câte o conversație nouă pentru fiecare, fără gândire și fără mesaj de sistem.
Se urmărește doar primul răspuns. Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă.
Scriptul nu șterge nimic. Rulare (din folderul repo-ului):
  python scripts/formulari.py --proba     doar 4 cereri pe model, într-un fișier separat
  python scripts/formulari.py             tot testul
"""
import argparse, json, random, sys, time, urllib.request
from pathlib import Path
import lmstudio as v0

AICI = Path(__file__).resolve().parent.parent
MODELE = ["qwen3.5-4b", "qwen3.5-9b"]
FINAL = "Răspunde într-o propoziție."
VARIANTE = {
    "V1": ["", FINAL],
    "V2": ["Află răspunsul cu unealta.", FINAL],
    "V3": ["Află răspunsul cu instrumentul.", FINAL],
    "V4": ["Folosește unealta.", FINAL],
    "V5": ["Folosește instrumentul.", FINAL],
    "V6": ["Nu ai datele în conversație.", FINAL],
    "V7": ["", ""],
    "V8": ["Află răspunsul cu unealta.", ""],
    "V9": ["Află răspunsul cu tool-ul.", FINAL],
    "V10": ["Folosește tool-ul.", FINAL],
}


def cere(model, are_gandire, intrebare, varianta):
    q = intrebare
    c = {"model": model, "temperature": 0.7, "top_p": 0.8, "max_tokens": 600, "seed": 1,
         "messages": [{"role": "user", "content": " ".join(x for x in [q["text"], *VARIANTE[varianta]] if x)}],
         "tools": [{"type": "function", "function": {"name": q["unealta"], "description": q["descriere"], "parameters": {
             "type": "object", "properties": {q["camp"]: {"type": "string", "enum": q["valori"]}}, "required": [q["camp"]], "additionalProperties": False}}}]}
    if are_gandire: c["reasoning_effort"] = "none"
    return c


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--proba", action="store_true"); a = p.parse_args()
    intrebari = json.loads((AICI / "data" / "intrebari_formulari.json").read_text(encoding="utf-8"))
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r:
        info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    out = AICI / "rezultate" / ("formulari_proba" if a.proba else "formulari"); out.mkdir(parents=True, exist_ok=True)
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning"))
        plan = [(q, v) for q in intrebari for v in VARIANTE]
        random.Random(20261223 + nr).shuffle(plan)  # aceeași ordine la reluare
        if a.proba: plan = plan[:4]
        cale = out / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True)
        la_rand = 0
        for i, (q, v) in enumerate(plan, 1):
            if (q["nr"], v) in facute: continue
            corp, t0 = cere(model, are, q, v), time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
                print(f"  {i}: eroare, se reia data viitoare: {e} {det[:300]}", flush=True); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}
            g = (u.get("completion_tokens_details") or {}).get("reasoning_tokens")
            rand = {"model": model, "nr": q["nr"], "varianta": v, "cerere": corp["messages"][0]["content"], "unealta": bool(m.get("tool_calls")),
                    "apeluri": [c["function"] for c in m.get("tool_calls") or []], "text": m.get("content") or "", "oprire": r["choices"][0].get("finish_reason"),
                    "tokeni_gandire": g, "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']:>2} {v:<3}: {'a căutat' if rand['unealta'] else 'a răspuns direct'} | {rand['durata_s']} s{' | atenție: a gândit' if g else ''}", flush=True)
            la_rand = la_rand + 1 if g else 0
            if la_rand == 3: print("  OPRIT: gândire la trei cereri la rând. Trimite captura asta.", flush=True); return
    print(f"\nGata. Rezultatele sunt în rezultate/{out.name}")


if __name__ == "__main__": main()
