"""Build passenger journeys on Great Britain's railways each year since 1872, from the Office of Rail and Road (ORR)
data portal, table 1220 (Passenger journeys, Great Britain).

The table gives calendar years from 1872 to 1983 and financial years (April to March) from 1984-85. Period labels
carry note and flag markers: [b] break in time series, [p] provisional, [x] not available. The ODS is read with the
standard library (zip + content.xml). Writes data/gb-rail-passenger-journeys.csv. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://dataportal.orr.gov.uk/media/1652/table-1220-passenger-journeys.ods"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
CAL = re.compile(r"^Jan to Dec (\d{4})\b")
FIN = re.compile(r"^Apr (\d{4}) to Mar (\d{4})\b")


def rows(ods):
    root = ET.fromstring(zipfile.ZipFile(io.BytesIO(ods)).read("content.xml"))
    sheet = next(t for t in root.iter(T + "table") if t.get(T + "name") == "1220_Passenger_journeys")
    for row in sheet.iter(T + "table-row"):
        cells = []
        for c in row.iter(T + "table-cell"):
            n = min(int(c.get(T + "number-columns-repeated", "1")), 5)
            cells += [c.get(O + "value") or "".join(c.itertext())] * n
        yield cells


def main():
    ods = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read()
    out = []
    for cells in rows(ods):
        if len(cells) < 2:
            continue
        label, value = cells[0].strip(), cells[1].strip()
        m, f = CAL.match(label), FIN.match(label)
        if not (m or f):
            continue
        if m:
            period, start, kind = m.group(1), int(m.group(1)), "calendar"
        else:
            a, b = int(f.group(1)), int(f.group(2))
            assert b == a + 1, label
            period, start, kind = f"{a}-{str(b)[2:]}", a, "financial"
        journeys = "" if value in ("[x]", "") else f"{round(float(value), 1):g}"
        out.append([period, start, kind, journeys, "true" if "[p]" in label else "", "true" if "[b]" in label else ""])
    assert out[0][:2] == ["1872", 1872] and len({o[1] for o in out}) == len(out), out[:2]
    with open(ROOT / "data" / "gb-rail-passenger-journeys.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["period", "year", "period_type", "journeys_millions", "provisional", "break_in_series"])
        w.writerows(out)
    print(f"{len(out)} rows, {out[0][0]}..{out[-1][0]}")


if __name__ == "__main__":
    main()
