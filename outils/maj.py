#!/usr/bin/env python3
"""Lit la page « Conditions des pistes » de sommets.com et écrit site/conditions.json.
Usage : python3 maj.py [page.html]   (sans argument, télécharge la page)"""
import re, html, json, sys, os, datetime, urllib.request
URL = "https://www.sommets.com/fr/quoi-faire/ski-et-planche/conditions-des-pistes/"
ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "..", "site", "conditions.json")
STATIONS = {  # nom sur le site : (identifiant, carte)
    "Sommet Saint-Sauveur": ("saint-sauveur", "ss"), "Versant Avila": ("avila", "ss"),
    "Sommet Morin Heights": ("morin-heights", "mh"), "Sommet Olympia": ("olympia", "ol"),
    "Sommet Gabriel": ("gabriel", "ga"), "Sommet Edelweiss": ("edelweiss", "ed")}

if len(sys.argv) > 1:
    page = open(sys.argv[1], encoding="utf8").read()
else:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf8")

def statut(x):  # [jour, soir] : 1 ouvert, 0 fermé, null non offert
    return [int(x["IsDayOpen"]) if x["IsDay"] else None, int(x["IsNightOpen"]) if x["IsNight"] else None]

stations = {}
for m in re.finditer(r'<div data-component="sommets-app-conditions-winter-list"([^>]*)>', page):
    a = {k: html.unescape(v) for k, v in re.findall(r'data-([\w-]+)="([^"]*)"', m[1])}
    nom = json.loads(a["summary"])["Name"].strip()
    if nom not in STATIONS or nom in stations: continue
    ident, carte = STATIONS[nom]
    stations[nom] = {"id": ident, "nom": nom, "carte": carte,
        "pistes": [[t["Name"].strip(), t["Difficulty"], t["Type"], *statut(t)] for t in json.loads(a["trail-items"])],
        "remontees": [[t["Name"].strip(), "", t["Type"], *statut(t)] for t in json.loads(a["lift-items"])]}
if len(stations) != len(STATIONS):
    sys.exit(f"Stations manquantes : {set(STATIONS) - set(stations)}. La page a peut-être changé; rien n'a été écrit.")
d = re.search(r"mises à jour le ([^<]+)", html.unescape(page))
traces = json.load(open(os.path.join(ICI, "..", "site", "traces.json"), encoding="utf8"))
for s in stations.values():
    for g in ("pistes", "remontees"):
        for x in s[g]:
            if x[0] not in traces[s["carte"]][g]: print("Sans tracé :", s["nom"], "/", x[0])
if not d or any(not s["pistes"] for s in stations.values()):
    sys.exit("Date ou pistes introuvables : la page a peut-être changé; rien n'a été écrit.")
verifie = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump({"maj": d[1].strip(), "verifie": verifie, "stations": [stations[n] for n in STATIONS]},
          open(SORTIE, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print("conditions.json à jour :", d[1].strip())
