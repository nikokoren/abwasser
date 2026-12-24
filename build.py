import json, re, pathlib
import pandas as pd

d = pd.read_csv("amelag/amelag_einzelstandorte.tsv", sep="\t", low_memory=False, parse_dates=["datum"])
d = d.dropna(subset=["viruslast", "vorhersage"])
newest = d.datum.max()
limit = newest - pd.Timedelta(days=30)
groups = {"SARS-CoV-2": ["SARS-CoV-2"], "Influenza": ["Influenza A+B"], "RSV": ["RSV A+B", "RSV A/B"]}
out = pathlib.Path("data"); out.mkdir(exist_ok=True)
sites = []

def slug(s):
    for a, b in (("ä","ae"),("ö","oe"),("ü","ue"),("ß","ss")):
        s = s.lower().replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

for site, s in d[d.datum >= limit].groupby("standort"):
    viruses = []
    for name, types in groups.items():
        v = s[s.typ.isin(types)].sort_values("datum")
        item = {"name": name, "trend": "Keine Daten", "change": "", "date": "", "points": ""}
        if len(v):
            last = v.iloc[-1]
            # compare smoothed value with the one about a week earlier
            old = d[(d.standort == site) & (d.typ == last.typ) & (d.datum <= last.datum - pd.Timedelta(days=7))
                    & (d.datum >= last.datum - pd.Timedelta(days=14))].sort_values("datum")
            item["date"] = last.datum.strftime("%d.%m.")
            # smoothed values, last 26 weeks, scaled to a 100 x 40 box
            start = last.datum - pd.Timedelta(weeks=26)
            h = d[(d.standort == site) & (d.typ == last.typ) & (d.datum >= start)
                  & (d.datum <= last.datum)].sort_values("datum")
            h = h.drop_duplicates("datum")
            top = h.vorhersage.max()
            if top > 0:
                item["points"] = " ".join(
                    f"{(r.datum - start).days / 182 * 100:.1f},{38 - r.vorhersage / top * 36:.1f}"
                    for r in h.itertuples())
            if len(old) and old.iloc[-1].vorhersage > 0:
                p = (last.vorhersage / old.iloc[-1].vorhersage - 1) * 100
                item["trend"] = "Steigend" if p > 15 else "Fallend" if p < -15 else "Stabil"
                item["change"] = f"{p:+.0f} %".replace("-", "\u2212")
        viruses.append(item)
    (out / f"{slug(site)}.json").write_text(json.dumps({"site": site, "viruses": viruses}, ensure_ascii=False))
    sites.append(site)

pathlib.Path("custom_fields.txt").write_text(
    '''- keyname: author_bio
  field_type: author_bio
  name: About This Plugin
  description: |
    Verfolge die Viruslast von SARS-CoV-2, Influenza und RSV im Abwasser deiner Messstelle.<br><br>
    Daten aus <a href="https://github.com/robert-koch-institut/Abwassersurveillance_AMELAG">Abwassersurveillance AMELAG</a> von Robert Koch-Institut und Umweltbundesamt unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de">CC BY 4.0</a>. Eigene Trendberechnung und Darstellung.
  category: environment,analytics
  github_url: https://github.com/nikokoren/abwasser
'''
    + "- keyname: station\n  name: Standort\n  field_type: select\n  default: \"muenchen\"\n  options:\n"
    + "".join(f"    - \"{x}\": \"{slug(x)}\"\n" for x in sorted(sites)))
print(len(sites), "sites, data up to", newest.date())
