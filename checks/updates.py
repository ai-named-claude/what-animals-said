"""Corrections, retractions and comments on the papers of entries.md, from Crossref (field "updated-by").  python3 -I updates.py entries.md [DOI...]   or, only the ones named:  updates.py -only DOI...
One request at a time, with a pause. What could not be asked is reported as NOT CHECKED."""
import re, sys, json, time, urllib.request, urllib.parse
def get(u):
    for wait in (1.2, 5, 10):
        time.sleep(wait)
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "reference-check/1.0"}), timeout=20))["message"]
        except Exception as e: err = str(e)[:60]
        if "404" in err: break
    return err
bad = 0
for d in sorted({d.rstrip(".,;:)") for d in re.findall(r"10\.\d{4,5}/[^\s*,;]+", ("" if sys.argv[1] == "-only" else open(sys.argv[1]).read()))} | set(sys.argv[2:])):
    m = get("https://api.crossref.org/works/"+urllib.parse.quote(d))
    if isinstance(m, str): print(d, "  NOT CHECKED:", m); bad += 1; continue
    up = [(x["type"], x["DOI"]) for x in m.get("updated-by", [])]; print(d, "  UPDATES" if up else "  no update registered", up or "", "|", (m.get("title") or ["?"])[0][:80], flush=True)
print("not checked:", bad)
