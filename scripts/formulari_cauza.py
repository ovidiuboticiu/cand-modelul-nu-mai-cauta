"""De ce o frază ca „Răspunde într-o propoziție” oprește căutarea? Regulile sunt în note/test_cauza.md.

Aceleași 20 de întrebări și aceleași setări ca în scripts/formulari.py, cu șapte variante noi x 2 modele = 280 de cereri.
Se urmărește doar primul răspuns. Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă.
Scriptul nu șterge nimic. Rulare (din folderul repo-ului): python scripts/formulari_cauza.py
"""
import json, random, sys, time, urllib.request
import lmstudio as v0
from formulari import AICI, MODELE, cere as cere_veche

# nume: (mesaj de sistem, înaintea întrebării, după întrebare)
VARIANTE = {
    "P1": ("", "", "Răspunde în română."),
    "P2": ("", "", "Vreau o singură propoziție."),
    "P3": ("", "", "Mulțumesc."),
    "P4": ("", "Răspunde într-o propoziție.", ""),
    "P5": ("", "", "Răspunde pe larg."),
    "P6": ("", "", "Caută întâi, apoi răspunde într-o propoziție."),
    "P7": ("Răspunde într-o propoziție.", "", ""),
}


def cere(model, are_gandire, q, v):
    sistem, inainte, dupa = VARIANTE[v]
    c = cere_veche(model, are_gandire, q, "V7")  # doar întrebarea; restul cererii rămâne identic
    c["messages"] = ([{"role": "system", "content": sistem}] if sistem else []) + [{"role": "user", "content": " ".join(x for x in (inainte, q["text"], dupa) if x)}]
    return c


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    intrebari = json.loads((AICI / "data" / "intrebari_formulari.json").read_text(encoding="utf-8"))
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    out = AICI / "rezultate" / "formulari_cauza"; out.mkdir(parents=True, exist_ok=True)
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, v) for q in intrebari for v in VARIANTE]
        random.Random(20261224 + nr).shuffle(plan)  # aceeași ordine la reluare
        cale = out / f"{model}.jsonl"
        facute = {(r["nr"], r["varianta"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True); la_rand = 0
        for i, (q, v) in enumerate(plan, 1):
            if (q["nr"], v) in facute: continue
            corp, t0 = cere(model, are, q, v), time.perf_counter()
            try: r = v0.cerere("/chat/completions", corp, timeout=1800)
            except Exception as e:  # noqa: BLE001
                det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
                print(f"  {i}: eroare, se reia data viitoare: {e} {det[:300]}", flush=True); continue
            m, u = r["choices"][0]["message"], r.get("usage") or {}; g = (u.get("completion_tokens_details") or {}).get("reasoning_tokens")
            rand = {"model": model, "nr": q["nr"], "varianta": v, "mesaje": corp["messages"], "unealta": bool(m.get("tool_calls")), "apeluri": [c["function"] for c in m.get("tool_calls") or []],
                    "text": m.get("content") or "", "oprire": r["choices"][0].get("finish_reason"), "tokeni_gandire": g, "utilizare": u, "durata_s": round(time.perf_counter() - t0, 1)}
            with cale.open("a", encoding="utf-8") as f: f.write(json.dumps(rand, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']:>2} {v}: {'a căutat' if rand['unealta'] else 'a răspuns direct'} | {rand['durata_s']} s{' | atenție: a gândit' if g else ''}", flush=True)
            la_rand = la_rand + 1 if g else 0
            if la_rand == 3: print("  OPRIT: gândire la trei cereri la rând. Trimite captura asta.", flush=True); return
    print("\nGata. Rezultatele sunt în rezultate/formulari_cauza")


if __name__ == "__main__": main()
