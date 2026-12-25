"""Ce alte instrucțiuni obișnuite despre forma răspunsului opresc căutarea? Regulile sunt în PROTOCOL.md, testul 3.

Întrebările din confirmare x 9 variante x 2 modele = 360 de cereri. Se urmărește doar primul răspuns.
Fiecare rezultat se salvează imediat; dacă rularea se oprește, aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului): python scripts/instructiuni.py
Doar numărătoarea: python scripts/instructiuni.py --raport
"""
import json, random, sys, time, urllib.request
import lmstudio as v0
from formulari import AICI, MODELE, cere as cere_veche

SAMANTA = 6  # nefolosită în celelalte teste
# Instrucțiunea implicită a asistentului vocal Home Assistant (homeassistant/helpers/llm.py, DEFAULT_INSTRUCTIONS_PROMPT)
HA_FARA = "You are a voice assistant for Home Assistant.\nAnswer questions about the world truthfully."
HA = HA_FARA + "\nRespond simply and to the point in plain text."
HA_RO = "Ești un asistent vocal pentru Home Assistant.\nRăspunde sincer la întrebările despre lume.\nRăspunde simplu și la obiect, în text simplu."
# nume: (mesaj de sistem, după întrebare, reper)
VARIANTE = {
    "R0": ("", "", None),
    "I1": ("", "Dă-mi doar răspunsul.", "R0"),
    "I2": ("", "Fără explicații suplimentare.", "R0"),
    "I3": ("", "Prezintă rezultatul într-un tabel.", "R0"),
    "I4": ("", "Răspunde profesional.", "R0"),
    "S0": ("Ești un asistent util.", "", "R0"),
    "S1": (HA, "", "S0"),
    "S2": (HA_RO, "", "S0"),
    "S3": (HA_FARA, "", "S0"),
}
OUT = AICI / "rezultate" / "instructiuni"


def cere(model, are_gandire, q, v):
    sistem, dupa, _ = VARIANTE[v]; c = cere_veche(model, are_gandire, q, "V7")
    c["messages"] = ([{"role": "system", "content": sistem}] if sistem else []) + [{"role": "user", "content": " ".join(x for x in (q["text"], dupa) if x)}]
    return {**c, "seed": SAMANTA}


def verdict(scaderi):
    if min(scaderi) >= 5: return "oprește căutarea"
    return "nu contează" if max(abs(s) for s in scaderi) <= 2 else "neclar"


def raport():
    n = {}
    for m in MODELE:
        cale = OUT / f"{m}.jsonl"; r = [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []
        for v in VARIANTE:
            x = [y["unealta"] for y in r if y["varianta"] == v]
            if len(x) != 20: print(f"Incomplet: {m} {v}, {len(x)} din 20."); return
            n[m, v] = sum(x)
    print("Căutări din 20 | " + " | ".join(MODELE) + " | reper | verdict")
    for v, (_, _, ref) in VARIANTE.items():
        print(f"{v} | " + " | ".join(str(n[m, v]) for m in MODELE) + (f" | {ref} | " + verdict([n[m, ref] - n[m, v] for m in MODELE]) if ref else " | - | reper"))
    print("S1 față de S3 (doar ultima propoziție din Home Assistant): " + verdict([n[m, "S3"] - n[m, "S1"] for m in MODELE]))
    k = sum(verdict([n[m, VARIANTE[v][2]] - n[m, v] for m in MODELE]) == "oprește căutarea" for v in ("I1", "I2", "I3", "I4", "S1", "S2"))
    print(f"Din cele 6 instrucțiuni, {k} opresc căutarea: problemă " + ("largă" if k >= 4 else "restrânsă" if k <= 1 else "parțial largă"))


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if "--raport" in sys.argv: return raport()
    intrebari = json.loads((AICI / "data" / "intrebari_confirmare.json").read_text(encoding="utf-8")); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, v) for q in intrebari for v in VARIANTE]
        random.Random(20261228 + nr).shuffle(plan); cale = OUT / f"{model}.jsonl"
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
    print("\nGata. Rezultatele sunt în rezultate/instructiuni" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
