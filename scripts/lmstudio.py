"""Legătura cu serverul local LM Studio: o cerere și descrierea mediului de rulare. Doar biblioteca standard Python."""
import json, platform, subprocess, time, urllib.request

ADRESA = "http://localhost:1234/v1"


def cerere(cale, date=None, timeout=900):
    url = ADRESA + cale
    if date is None:
        req = urllib.request.Request(url)
    else:
        req = urllib.request.Request(url, data=json.dumps(date).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def mediu():
    """Ce spune LM Studio despre sine și despre modelele încărcate; lipsa datelor nu oprește testul."""
    info = {"data": time.strftime("%Y-%m-%d %H:%M"), "python": platform.python_version(), "sistem": platform.platform()}
    try:
        with urllib.request.urlopen(ADRESA.replace("/v1", "/api/v0") + "/models", timeout=30) as r:
            info["modele_lmstudio"] = json.loads(r.read().decode("utf-8"))
    except Exception as e:  # noqa: BLE001
        info["modele_lmstudio"] = f"indisponibil: {e}"
    for nume, comanda in (("lms_versiune", ["lms", "version"]), ("lms_runtime", ["lms", "runtime", "ls"])):
        try:
            r = subprocess.run(comanda, capture_output=True, timeout=60)
            info[nume] = (r.stdout + r.stderr).decode("utf-8", "replace").strip()
        except Exception as e:  # noqa: BLE001
            info[nume] = f"indisponibil: {e}"
    return info
