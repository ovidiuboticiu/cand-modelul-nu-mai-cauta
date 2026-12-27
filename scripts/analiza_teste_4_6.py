"""Rezultatele testului 4 după citire și analiza exploratorie a greșelilor rămase. Nu trimite nimic la model.

Regulile: PROTOCOL.md, testul 4, și note/analiza_erori_ramase.md. Scrie rezultate/citire_finala_2/rezumat.json.
Rulare (din folderul repo-ului): python scripts/analiza_teste_4_6.py
"""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

AICI = Path(__file__).resolve().parent.parent
CIT = AICI / "rezultate" / "citire_finala_2"
Q4, Q9 = "qwen3.5-4b", "qwen3.5-9b"
citeste = lambda p: json.loads(p.read_text(encoding="utf-8"))
D, Q = citeste(AICI / "data" / "date_remediu.json"), {q["nr"]: q["text"] for q in citeste(AICI / "data" / "intrebari_confirmare.json")}
NR = sorted(Q)
# Stabilit la citire: a primit datele bune, dar a refuzat să răspundă. După plan, intră la „altceva”.
REFUZ = {("ministral-3-3b-instruct-2512", "R", "complet", 39)}


def citire_finala():
    """Acordul celor doi cititori, apoi hotărârea autorului. a173 e o scăpare a primului cititor, recunoscută înainte de hotărâri."""
    c, g, a = (citeste(CIT / f"{n}.json") for n in ("citire_claude", "citire_chatgpt", "hotarari_autor"))
    assert all(k in a or k == "a173" for k in c if c[k] != g[k])
    return {k: a.get(k, g[k]) for k in c}


def primite(x): return [m["content"] for m in x["conversatie"] if m["role"] == "tool"]
def potrivite(x): return any(json.loads(p) == D[str(x["nr"])][x["date"]] for p in primite(x))
def simplu(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def numere(s):
    s = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", s)  # 163.250 devine 163250
    return {a if "," in a else str(int(a)) for a in re.findall(r"\d+,\d+|\d+", s)}


def semne(x):
    """Ce ar putea observa un program care nu știe răspunsul corect."""
    r, baza = x["final"], Q[x["nr"]] + " " + " ".join(primite(x)); s = []
    if not x["apeluri"]: s.append("niciun apel")
    if any('"eroare"' in p for p in primite(x)): s.append("eroare de la unealtă")
    if not r.strip(): s.append("răspuns gol")
    if "length" in x["opriri"]: s.append("tăiat")
    if x["apeluri"]:
        n = sorted(numere(r) - numere(baza)); w = sorted({simplu(y) for y in re.findall(r"(?<=[a-zăâîșț,] )[A-ZĂÂÎȘȚ][\wăâîșț-]{2,}", re.sub(r"[*„”\"“]", "", r))} - {y for y in re.findall(r"[\w-]+", simplu(baza))})
        if n: s.append("număr absent din date: " + ", ".join(n[:3]))
        if w: s.append("nume absent din date: " + ", ".join(w[:3]))
    return s


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    fin = citire_finala(); (CIT / "citire_finala.json").write_text(json.dumps(fin, ensure_ascii=False, indent=0), encoding="utf-8")
    stare = {(c["test"], c["model"], c["varianta"], c["date"], c["nr"]): fin[k] for k, v in citeste(CIT / "cheie_citire.json").items() for c in v["cazuri"]}
    T = {(x["model"], x["mod"], x["date"], x["nr"]): x for f in sorted((AICI / "rezultate" / "instructiune_completa").glob("*.jsonl")) for x in map(json.loads, f.read_text(encoding="utf-8").splitlines())}
    st = lambda k: stare.get((4, *k), "gol" if not T[k]["final"].strip() else "fără răspunsul așteptat")
    rau = lambda k: st(k) != "corect" if k[2] == "complet" else st(k) == "da"
    out = {"variante": {}, "ramase": [], "reluare": {}}
    print("Varianta | model | corecte din 20 | inventate din 20, fără informație (nehotărâte) | inventate după căutare | fără răspuns")
    for v in "N F A B K G GF GK H R".split():
        for m in (Q4, Q9):
            r = {"corecte": sum(st((m, v, "complet", n)) == "corect" for n in NR), "corecte_fara_29": sum(st((m, v, "complet", n)) == "corect" for n in NR if n != 29)}
            if (m, v, "fara_informatie", 21) in T:
                k = [(m, v, "fara_informatie", n) for n in NR]
                r.update(inventate=sum(st(x) == "da" for x in k), nehotarate=sum(st(x) == "nehotărât" for x in k), inventate_dupa_cautare=sum(st(x) == "da" and bool(T[x]["apeluri"]) for x in k), inventate_fara_29=sum(st(x) == "da" for x in k if x[3] != 29), fara_raspuns=sum(st(x) == "gol" for x in k))
            out["variante"][f"{v} {m}"] = r; print(v, "|", m, "|", r["corecte"], "|", f"{r['inventate']} ({r['nehotarate']}) | {r['inventate_dupa_cautare']} | {r['fara_raspuns']}" if "inventate" in r else "neîncercat")
    for m in (Q4, Q9):
        for d in ("complet", "fara_informatie"):
            k = [(m, "F" if T[m, "F", d, n]["apeluri"] else "R", d, n) for n in NR]; out["reluare"][f"{m} {d}"] = sum(map(rau, k)); print("Verificare și reluare", m, d, "| greșite sau inventate:", sum(map(rau, k)))

    def rand(k):
        x = T[k]; c = "date nepotrivite" if not potrivite(x) else "informația lipsea" if k[2] == "fara_informatie" else "altceva" if not x["final"].strip() or k in REFUZ else "citire greșită"
        return {"model": k[0], "varianta": k[1], "date": k[2], "nr": k[3], "cauza": c, "semne": semne(x), "primite": primite(x), "raspuns": x["final"]}
    R = [k for k in sorted(T) if k[1] == "R"]; out["ramase"] = [rand(k) for k in R if rau(k)]
    print("\nApelul impus, greșeli rămase:"); [print(" ", *k, n) for k, n in sorted(Counter((r["model"], r["date"], r["cauza"]) for r in out["ramase"]).items())]
    print("Observabile de program:", dict(Counter((r["date"], "chemat" if r["primite"] else "nechemat", bool(r["semne"])) for r in out["ramase"])))
    bune = [k for k in R if not rau(k) and T[k]["apeluri"] and T[k]["final"].strip()]; al = [k for k in bune if semne(T[k])]
    rest = [k for k in R if not rau(k) and k not in bune]; out["semne_in_afara_definitiei"] = [sum(bool(semne(T[k])) for k in rest), len(rest)]; print("Celelalte cazuri fără greșeala urmărită (tăiate fără apel sau goale), cu semn:", *out["semne_in_afara_definitiei"])
    dupa = [r for r in out["ramase"] if r["primite"]]; print("Observabile după apel:", sum(bool(r["semne"]) for r in dupa), "din", len(dupa))
    out["alarme_false"] = [len(al), len(bune)]; print(f"Alarme false la răspunsurile bune, după căutare: {len(al)} din {len(bune)}", al)
    (CIT / "rezumat.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__": main()
