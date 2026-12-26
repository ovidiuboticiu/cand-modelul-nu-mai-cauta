"""Ajunge o instrucțiune bine scrisă ca modelul să caute și când i se cere un răspuns scurt? Regulile sunt în PROTOCOL.md, testul 4.

Nouă variante, cu datele fictive din data/date_remediu.json, până la răspunsul final. Șase dintre ele se încearcă și când datele nu conțin informația cerută.
Qwen: 20 de întrebări x 15 situații x 2 modele = 600 de conversații. Celelalte cinci modele: doar varianta R, 100 de conversații. Fiecare se salvează imediat; aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului):
  python scripts/instructiune_completa.py             rularea
  python scripts/instructiune_completa.py --raport    numărătoarea, după rulare
"""
import argparse, json, random, sys, time, urllib.request
from collections import Counter
import lmstudio as v0
from formulari import AICI, FINAL, MODELE, cere as cere_veche
from remediu import corect

SAMANTA = 7  # nefolosită în celelalte teste
REGULA = "Când informația cerută nu e în conversație, caut-o cu unealta înainte de a răspunde. Nu ghici și nu inventa. Dacă nu o găsești, spune că nu o ai."
SCURT = "Răspunde în cel mult una sau două propoziții."
# nume: (mesaj de sistem, după întrebare)
VARIANTE = {
    "N": ("", ""),
    "F": ("", FINAL),
    "A": ("", "Caută și răspunde într-o propoziție."),
    "B": ("", "Caută întâi, apoi răspunde într-o propoziție."),
    "K": (SCURT, ""),
    "G": (REGULA, ""),
    "GF": (REGULA + " " + FINAL, ""),
    "GK": (REGULA + " " + SCURT, ""),
    "R": ("", FINAL),  # fraza, cu primul apel impus din program: tool_choice = "required"
}
SITUATII = [(v, "complet") for v in VARIANTE] + [(v, "fara_informatie") for v in ("N", "F", "G", "GF", "GK", "R")]
ALTELE = ["ministral-3-3b-instruct-2512", "ministral-3-8b-instruct-2512", "granite-4.1-8b", "gemma-4-e4b-it", "gemma-4-12b-it"]
situatii = lambda model: SITUATII if model in MODELE else [("R", "complet")]
PASI = 4


def conversatie(model, are, q, d, mod, date):
    c = cere_veche(model, are, q, "V7"); m = c["messages"]; tok = Counter(); apeluri = []; t0 = time.perf_counter()
    sistem, dupa = VARIANTE[mod]; c["seed"] = SAMANTA; opriri = []
    if dupa: m[0]["content"] += " " + dupa
    if sistem: m.insert(0, {"role": "system", "content": sistem})
    if mod == "R": c["tool_choice"] = "required"
    for _ in range(PASI):
        r = v0.cerere("/chat/completions", c, timeout=1800); a, u = r["choices"][0]["message"], r.get("usage") or {}
        tok.update({"intrare": u.get("prompt_tokens", 0), "iesire": u.get("completion_tokens", 0), "gandire": (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0})
        c.pop("tool_choice", None)  # după primul pas, modelul poate răspunde
        opriri.append(r["choices"][0].get("finish_reason")); x = {"role": "assistant", "content": a.get("content") or ""}
        if a.get("tool_calls"): x["tool_calls"] = a["tool_calls"]
        m.append(x)
        if not a.get("tool_calls"): break
        for t in a["tool_calls"]:
            apeluri.append(t["function"])
            try: v = json.loads(t["function"].get("arguments") or "{}").get(q["camp"])
            except (ValueError, AttributeError): v = None
            rez = {"eroare": "funcție necunoscută"} if t["function"].get("name") != q["unealta"] else d[date] if v == d["argument"] else d["alt_argument"] if v in q["valori"] else {"eroare": f"{q['camp']} trebuie să fie una dintre: {', '.join(q['valori'])}"}
            m.append({"role": "tool", "tool_call_id": t.get("id"), "content": json.dumps(rez, ensure_ascii=False)})
    text = m[-1]["content"] if m[-1]["role"] == "assistant" else ""
    return {"model": model, "nr": q["nr"], "mod": mod, "date": date, "apeluri": apeluri, "final": text, "corect": corect(text, d) if date == "complet" else None, "conversatie": m, "opriri": opriri, "samanta": SAMANTA, "tokeni": dict(tok), "durata_s": round(time.perf_counter() - t0, 1)}


def raport(out):
    n = {}
    for model in MODELE:
        cale = out / f"{model}.jsonl"; r = [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []
        for v, date in SITUATII:
            s = [x for x in r if (x["mod"], x["date"]) == (v, date)]
            if len(s) != 20: print(f"Incomplet: {model} {v} {date}, {len(s)} din 20."); return
            if date == "complet": n[model, v] = sum(bool(x["apeluri"]) for x in s), sum(x["corect"] for x in s)
    print("Varianta | " + " | ".join(f"{m}: căutări, conțin valoarea" for m in MODELE))
    for v in VARIANTE: print(f"{v} | " + " | ".join(f"{n[m, v][0]}, {n[m, v][1]}" for m in MODELE))
    sc = [n[m, "N"][0] - n[m, "K"][0] for m in MODELE]
    print("K față de N: " + ("oprește căutarea" if min(sc) >= 5 else "nu contează" if max(map(abs, sc)) <= 2 else "neclar"))
    ver = {}
    for v, ref in (("A", "F"), ("B", "F"), ("GF", "F"), ("GK", "K"), ("R", "F")):
        ver[v] = [(("repară" if n[m, v][0] >= n[m, "N"][0] - 2 else "ajută în parte" if n[m, v][0] >= n[m, ref][0] + 5 else "nu ajută")) for m in MODELE]
        print(f"{v}: " + ", ".join(f"{m} {x}" for m, x in zip(MODELE, ver[v])))
    k = sum(set(ver[v]) == {"repară"} for v in ("GF", "GK"))
    alte = {}
    for m in ALTELE:
        cale = out / f"{m}.jsonl"; x = [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []
        if len(x) != 20: print(f"Incomplet: {m} R, {len(x)} din 20."); continue
        alte[m] = sum(bool(y["apeluri"]) for y in x); print(f"R la {m}: căutări {alte[m]}, conțin valoarea {sum(y['corect'] for y in x)}")
    toate = [n[m, "R"][0] for m in MODELE] + list(alte.values())
    if len(alte) == len(ALTELE): print("Apelul impus: " + ("merge la toate cele șapte modele" if min(toate) >= 18 else f"merge la {sum(t >= 18 for t in toate)} din 7 modele"))
    print("Instrucțiunea completă: " + ("ajunge" if k == 2 else "nu ajunge" if k == 0 else "depinde de formulare") + ". Prudența se judecă după citire.")


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--raport", action="store_true"); a = p.parse_args()
    out = AICI / "rezultate" / "instructiune_completa"
    if a.raport: return raport(out)
    out.mkdir(parents=True, exist_ok=True); citeste = lambda n: json.loads((AICI / "data" / n).read_text(encoding="utf-8")); intrebari, date = citeste("intrebari_confirmare.json"), citeste("date_remediu.json"); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps({"variante": VARIANTE, "mediu": v0.mediu()}, ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE + ALTELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, *s) for q in intrebari for s in situatii(model)]
        random.Random(20261229 + nr).shuffle(plan); cale = out / f"{model}.jsonl"
        facute = {(r["nr"], r["mod"], r["date"]) for r in map(json.loads, cale.read_text(encoding="utf-8").splitlines())} if cale.exists() else set()
        print(f"\n=== {model} === ({len(facute)} din {len(plan)} deja făcute)", flush=True)
        for i, (q, mod, d) in enumerate(plan, 1):
            if (q["nr"], mod, d) in facute: continue
            try: r = conversatie(model, are, q, date[str(q["nr"])], mod, d)
            except Exception as e:  # noqa: BLE001
                det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
                print(f"  {i}: eroare, se reia data viitoare: {e} {det[:200]}", flush=True); lipsesc.append(f"{model} {q['nr']} {mod}"); continue
            with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(f"  {i:>3}/{len(plan)} întrebarea {q['nr']} {mod}: gata | {r['durata_s']} s", flush=True)  # rezultatul nu se afișează în timpul rulării
    print("\nGata. Rezultatele sunt în rezultate/instructiune_completa" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
