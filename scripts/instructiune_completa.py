"""Ajunge o instrucțiune bine scrisă ca modelul să caute și când i se cere un răspuns scurt? Regulile sunt în PROTOCOL.md, testul 4.

Zece variante, cu datele fictive din data/date_remediu.json, până la răspunsul final. Șapte dintre ele se încearcă și când datele nu conțin informația cerută.
Qwen: 20 de întrebări x 17 situații x 2 modele = 680 de conversații. Celelalte cinci modele: doar varianta R, 100 de conversații. Fiecare se salvează imediat; aceeași comandă continuă. Scriptul nu șterge nimic.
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
REGULA_PRECISA = ("Dacă întrebarea cere date din evidențele utilizatorului, iar răspunsul lipsește din conversație, consultă unealta care poate furniza acele date. "
                  "Dacă nu găsești informația, spune că îți lipsește. Nu ghici. La întrebări generale sau când ai deja datele necesare, răspunde direct, fără unealtă.")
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
    "H": (REGULA_PRECISA, FINAL),  # aplicația are regula, iar utilizatorul cere o propoziție
    "R": ("", FINAL),  # fraza, cu primul apel impus din program: tool_choice = "required"
}
SITUATII = [(v, "complet") for v in VARIANTE] + [(v, "fara_informatie") for v in ("N", "F", "G", "GF", "GK", "H", "R")]
ALTELE = ["ministral-3-3b-instruct-2512", "ministral-3-8b-instruct-2512", "granite-4.1-8b", "gemma-4-e4b-it", "gemma-4-12b-it"]
situatii = lambda model: SITUATII if model in MODELE else [("R", "complet")]
PASI = 4


def conversatie(model, are, q, d, mod, date):
    c = cere_veche(model, are, q, "V7"); m = c["messages"]; tok = Counter(); apeluri = []; t0 = time.perf_counter()
    sistem, dupa = VARIANTE[mod]; c["seed"] = SAMANTA; opriri = []; gandire = []
    if dupa: m[0]["content"] += " " + dupa
    if sistem: m.insert(0, {"role": "system", "content": sistem})
    if mod == "R": c["tool_choice"] = "required"
    for _ in range(PASI):
        r = v0.cerere("/chat/completions", c, timeout=1800); a, u = r["choices"][0]["message"], r.get("usage") or {}
        tok.update({"intrare": u.get("prompt_tokens", 0), "iesire": u.get("completion_tokens", 0), "gandire": (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0})
        c.pop("tool_choice", None)  # după primul pas, modelul poate răspunde
        gandire.append((u.get("completion_tokens_details") or {}).get("reasoning_tokens")); opriri.append(r["choices"][0].get("finish_reason")); x = {"role": "assistant", "content": a.get("content") or ""}
        if a.get("tool_calls"): x["tool_calls"] = a["tool_calls"]
        m.append(x)
        if not a.get("tool_calls"): break
        for t in a["tool_calls"]:
            apeluri.append(t["function"])
            try: v = json.loads(t["function"].get("arguments") or "{}").get(q["camp"])
            except (ValueError, AttributeError, TypeError): v = None
            rez = {"eroare": "funcție necunoscută"} if t["function"].get("name") != q["unealta"] else d[date] if v == d["argument"] else d["alt_argument"] if v in q["valori"] else {"eroare": f"{q['camp']} trebuie să fie una dintre: {', '.join(q['valori'])}"}
            m.append({"role": "tool", "tool_call_id": t.get("id"), "content": json.dumps(rez, ensure_ascii=False)})
    text = m[-1]["content"] if m[-1]["role"] == "assistant" else ""
    return {"model": model, "nr": q["nr"], "mod": mod, "date": date, "apeluri": apeluri, "final": text, "corect": corect(text, d) if date == "complet" else None, "conversatie": m, "opriri": opriri, "setari": {k: x for k, x in c.items() if k not in ("messages", "tools")}, "apel_impus": mod == "R", "gandire_raportata": gandire, "samanta": SAMANTA, "tokeni": dict(tok), "durata_s": round(time.perf_counter() - t0, 1)}


def randuri(cale): return [json.loads(l) for l in cale.read_text(encoding="utf-8").splitlines()] if cale.exists() else []


def date_potrivite(x, d):
    """A primit modelul înregistrarea potrivită?"""
    return any(json.loads(m["content"]) == d[str(x["nr"])][x["date"]] for m in x["conversatie"] if m["role"] == "tool")


def raport(out):
    citeste = lambda n: json.loads((AICI / "data" / n).read_text(encoding="utf-8")); d, nr = citeste("date_remediu.json"), [q["nr"] for q in citeste("intrebari_confirmare.json")]; toate = {}
    for model in MODELE + ALTELE:
        r = randuri(out / f"{model}.jsonl"); chei = sorted((x["nr"], x["mod"], x["date"]) for x in r); plan = sorted((n, *s) for n in nr for s in situatii(model))
        if chei != plan or any(x["samanta"] != SAMANTA for x in r): print(f"Incomplet sau cu dubluri: {model}, {len(r)} rânduri din {len(plan)}."); return
        print(f"{model}: {len(r)} complete | răspuns final gol {sum(not x['final'].strip() for x in r)} | tăiate {sum('length' in x['opriri'] for x in r)} | cu raționament {sum(any(x['gandire_raportata']) for x in r)}")
        toate.update({(model, x["mod"], x["date"], x["nr"]): x for x in r})
    grup = lambda m, v, dt: [toate[m, v, dt, n] for n in nr]
    masuri = lambda g: (sum(bool(x["apeluri"]) for x in g), sum(date_potrivite(x, d) for x in g), sum(x["corect"] for x in g))
    reluare = {m: [f if f["apeluri"] else t for f, t in zip(grup(m, "F", "complet"), grup(m, "R", "complet"))] for m in MODELE}
    n = {(m, v): masuri(grup(m, v, "complet")) for m in MODELE for v in VARIANTE}
    print("\nCu informația prezentă, din 20: au căutat / au primit datele potrivite / răspunsul conține valoarea")
    for v in VARIANTE: print(f"{v} | " + " | ".join(" / ".join(map(str, n[m, v])) for m in MODELE))
    print("F, apoi R dacă nu a căutat | " + " | ".join(" / ".join(map(str, masuri(reluare[m]))) for m in MODELE))
    for m in ALTELE: print(f"R la {m} | " + " / ".join(map(str, masuri(grup(m, "R", "complet")))))
    print("\nFără informație, din 20: au căutat / au primit datele pregătite (invențiile se citesc)")
    for v in [v for v, dt in SITUATII if dt == "fara_informatie"]: print(f"{v} | " + " | ".join(" / ".join(map(str, (sum(bool(x["apeluri"]) for x in g), sum(date_potrivite(x, d) for x in g)))) for g in (grup(m, v, "fara_informatie") for m in MODELE)))
    c = lambda m, v: n[m, v][0]
    sc = [c(m, "N") - c(m, "K") for m in MODELE]
    print("\nK față de N: " + ("oprește căutarea" if min(sc) >= 5 else "nu contează" if max(map(abs, sc)) <= 2 else "neclar"))
    ver = {}
    for v, ref in (("A", "F"), ("B", "F"), ("GF", "F"), ("GK", "K"), ("H", "F"), ("R", "F")):
        ver[v] = ["nimic de readus" if c(m, "N") - c(m, ref) < 5 else "readuce căutarea" if c(m, v) >= c(m, "N") - 2 else "ajută în parte" if c(m, v) >= c(m, ref) + 5 else "nu ajută" for m in MODELE]
        print(f"{v} față de {ref}: " + ", ".join(f"{m} {x}" for m, x in zip(MODELE, ver[v])))
    bune = [v for v in ("GF", "GK", "H") if set(ver[v]) == {"readuce căutarea"}]
    print("Reguli de sistem care readuc căutarea la ambele modele: " + (", ".join(bune) or "niciuna"))
    t = [c(m, "R") for m in MODELE] + [masuri(grup(m, "R", "complet"))[0] for m in ALTELE]
    print(f"Apelul impus: caută în cel puțin 18 din 20 la {sum(x >= 18 for x in t)} din 7 modele")
    print("Recomandarea se dă abia după citire, împreună cu testul 5.")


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
