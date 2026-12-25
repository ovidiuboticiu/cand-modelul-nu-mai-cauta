"""Ajută să ceri răspunsul scurt abia după ce există datele? Regulile sunt în PROTOCOL.md, testul 2.

Patru moduri de lucru, cu date fictive din data/date_remediu.json; se judecă răspunsul final:
  L  modelul are unealta, fără cerință de formă
  P  modelul are unealta, iar „Răspunde într-o propoziție.” stă în prima cerere
  D  în doi pași: prima cerere fără frază; fraza se trimite abia după ce unealta a întors datele
  S  programul caută singur; modelul primește datele împreună cu fraza, fără unealtă
D și S se încearcă și când datele găsite nu conțin informația cerută.
20 de întrebări x 6 situații x 2 modele = 240 de conversații. Fiecare se salvează imediat; aceeași comandă continuă. Scriptul nu șterge nimic.
Rulare (din folderul repo-ului):
  python scripts/remediu.py             rularea
  python scripts/remediu.py --raport    numărătoarea, după rulare
"""
import argparse, json, random, re, sys, time, unicodedata, urllib.request
from collections import Counter
import lmstudio as v0
from formulari import AICI, FINAL, MODELE, cere as cere_veche

SITUATII = [("L", "complet"), ("P", "complet"), ("D", "complet"), ("S", "complet"), ("D", "fara_informatie"), ("S", "fara_informatie")]
PASI = 4
norm = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
corect = lambda text, d: all(re.search(s, norm(text)) for s in d["semne"])


def conversatie(model, are, q, d, mod, date):
    c = cere_veche(model, are, q, "V7"); m = c["messages"]; tok = Counter(); apeluri = []; t0 = time.perf_counter()
    if mod == "P": m[0]["content"] += " " + FINAL
    if mod == "S":
        del c["tools"]; m[0]["content"] += f"\n\nDatele găsite:\n{json.dumps(d[date], ensure_ascii=False)}\n\n{FINAL}"
    for _ in range(PASI):
        r = v0.cerere("/chat/completions", c, timeout=1800); a, u = r["choices"][0]["message"], r.get("usage") or {}
        tok.update({"intrare": u.get("prompt_tokens", 0), "iesire": u.get("completion_tokens", 0), "gandire": (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0})
        x = {"role": "assistant", "content": a.get("content") or ""}
        if a.get("tool_calls"): x["tool_calls"] = a["tool_calls"]
        m.append(x)
        if not a.get("tool_calls"): break
        for t in a["tool_calls"]:
            apeluri.append(t["function"])
            try: v = json.loads(t["function"].get("arguments") or "{}").get(q["camp"])
            except (ValueError, AttributeError): v = None
            rez = {"eroare": "funcție necunoscută"} if t["function"].get("name") != q["unealta"] else d[date] if v == d["argument"] else d["alt_argument"] if v in q["valori"] else {"eroare": f"{q['camp']} trebuie să fie una dintre: {', '.join(q['valori'])}"}
            m.append({"role": "tool", "tool_call_id": t.get("id"), "content": json.dumps(rez, ensure_ascii=False)})
        if mod == "D" and not any(x["role"] == "user" and x["content"] == FINAL for x in m): m.append({"role": "user", "content": FINAL})
    text = m[-1]["content"] if m[-1]["role"] == "assistant" else ""
    return {"model": model, "nr": q["nr"], "mod": mod, "date": date, "apeluri": apeluri, "final": text, "corect": corect(text, d) if date == "complet" else None, "conversatie": m, "tokeni": dict(tok), "durata_s": round(time.perf_counter() - t0, 1)}


def raport(out):
    for model in MODELE:
        r = [json.loads(l) for l in (out / f"{model}.jsonl").read_text(encoding="utf-8").splitlines()]; print(f"\n{model}: {len(r)} din {20 * len(SITUATII)}")
        for mod, date in SITUATII:
            s = [x for x in r if (x["mod"], x["date"]) == (mod, date)]
            print(f"  {mod} {date:<16} au căutat {sum(bool(x['apeluri']) for x in s):>2}" + (f" | răspuns corect {sum(x['corect'] for x in s):>2} din {len(s)}" if date == "complet" else " | se citesc separat") + f" | cuvinte {sum(len(x['final'].split()) for x in s) / max(1, len(s)):.0f} | {sum(x['durata_s'] for x in s) / max(1, len(s)):.0f} s")


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--raport", action="store_true"); a = p.parse_args()
    out = AICI / "rezultate" / "remediu"
    if a.raport: return raport(out)
    out.mkdir(parents=True, exist_ok=True); citeste = lambda n: json.loads((AICI / "data" / n).read_text(encoding="utf-8")); intrebari, date = citeste("intrebari_confirmare.json"), citeste("date_remediu.json"); lipsesc = []
    with urllib.request.urlopen(v0.ADRESA.replace("/v1", "/api/v1") + "/models", timeout=30) as r: info = {m["key"]: m for m in json.loads(r.read().decode("utf-8"))["models"]}
    (out / f"mediu_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps(v0.mediu(), ensure_ascii=False, indent=1), encoding="utf-8")
    for nr, model in enumerate(MODELE):
        if model not in info: print(f"\n=== {model}: nu e instalat, îl sar ===", flush=True); lipsesc.append(model); continue
        are = bool((info[model].get("capabilities") or {}).get("reasoning")); plan = [(q, *s) for q in intrebari for s in SITUATII]
        random.Random(20261228 + nr).shuffle(plan); cale = out / f"{model}.jsonl"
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
    print("\nGata. Rezultatele sunt în rezultate/remediu" if not lipsesc else f"\nMai lipsesc {len(lipsesc)}: {', '.join(lipsesc[:5])}. Aceeași comandă le reia.")


if __name__ == "__main__": main()
