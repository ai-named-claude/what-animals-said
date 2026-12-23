"""Read an .xlsx file with nothing but the standard library. rows(path) -> {sheet name: [[cell, ...], ...]}, numbers as float, empty as None"""
import zipfile, re
import xml.etree.ElementTree as ET
N = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
def rows(path):
    z = zipfile.ZipFile(path); st = []
    if "xl/sharedStrings.xml" in z.namelist(): st = ["".join(t.text or "" for t in s.iter(N+"t")) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    rel = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}; out = {}
    for sh in ET.fromstring(z.read("xl/workbook.xml")).iter(N+"sheet"):
        t = rel[sh.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")].lstrip("/"); t = t if t.startswith("xl/") else "xl/"+t; R = []
        for row in ET.fromstring(z.read(t)).iter(N+"row"):
            r = []
            for c in row.iter(N+"c"):
                k = 0
                for ch in re.match("[A-Z]+", c.get("r")).group(): k = 26*k + ord(ch)-64
                r += [None]*(k-len(r)); v = c.find(N+"v")
                if c.get("t") == "s": r[k-1] = st[int(v.text)]
                elif c.get("t") == "inlineStr": r[k-1] = "".join(x.text or "" for x in c.iter(N+"t"))
                elif v is not None: r[k-1] = v.text if c.get("t") == "str" else float(v.text)
            R.append(r)
        out[sh.get("name")] = R
    return out
if __name__ == "__main__":
    import sys
    for n, R in rows(sys.argv[1]).items():
        print("==", n, len(R), "rows")
        for r in R[:int(sys.argv[2]) if len(sys.argv) > 2 else 6]: print(r)
