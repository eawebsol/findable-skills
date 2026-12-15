#!/usr/bin/env python3
"""Build JSON-LD for a clinic, its doctors and optional pharmacy or lab from a JSON file.

Usage: python make_clinic_schema.py clinic.json > schema.json
Paste the output inside <script type="application/ld+json"> ... </script>.
Only include facts that are visible on the page. Validate at validator.schema.org.
"""
import json, sys

DAYS = {"mon": "Monday", "tue": "Tuesday", "wed": "Wednesday", "thu": "Thursday", "fri": "Friday", "sat": "Saturday", "sun": "Sunday"}


def hours(spec):
    out = []
    for h in spec or []:
        days = [DAYS[d.strip().lower()[:3]] for d in h["days"]]
        out.append({"@type": "OpeningHoursSpecification", "dayOfWeek": days, "opens": h["opens"], "closes": h["closes"]})
    return out


def address(a):
    return {"@type": "PostalAddress", **{k: a[k] for k in ("streetAddress", "addressLocality", "addressRegion", "postalCode", "addressCountry") if a.get(k)}}


def build(cfg):
    c = cfg["clinic"]
    cid = c["url"].rstrip("/") + "/#clinic"
    clinic = {"@type": "MedicalClinic", "@id": cid, "name": c["name"], "url": c["url"], "telephone": c["telephone"],
              "address": address(c["address"])}
    if c.get("geo"): clinic["geo"] = {"@type": "GeoCoordinates", "latitude": c["geo"][0], "longitude": c["geo"][1]}
    if c.get("image"): clinic["image"] = c["image"]
    if c.get("sameAs"): clinic["sameAs"] = c["sameAs"]
    if c.get("specialties"): clinic["medicalSpecialty"] = c["specialties"]
    if c.get("hours"): clinic["openingHoursSpecification"] = hours(c["hours"])
    graph = [clinic]
    for i, d in enumerate(cfg.get("doctors", []), 1):
        n = {"@type": ["Physician", "MedicalBusiness"], "@id": f"{c['url'].rstrip('/')}/#doctor-{i}", "name": d["name"],
             "parentOrganization": {"@id": cid}, "address": address(c["address"]), "telephone": c["telephone"]}
        if d.get("specialty"): n["medicalSpecialty"] = d["specialty"]
        if d.get("qualifications"): n["description"] = d["qualifications"]
        if d.get("url"): n["url"] = d["url"]
        if d.get("hours"): n["openingHoursSpecification"] = hours(d["hours"])
        graph.append(n)
    for j, e in enumerate(cfg.get("extras", []), 1):  # e.g. Pharmacy, DiagnosticLab
        n = {"@type": e["type"], "@id": f"{c['url'].rstrip('/')}/#extra-{j}", "name": e["name"], "parentOrganization": {"@id": cid},
             "address": address(c["address"]), "telephone": e.get("telephone", c["telephone"])}
        if e.get("hours"): n["openingHoursSpecification"] = hours(e["hours"])
        graph.append(n)
    return {"@context": "https://schema.org", "@graph": graph}


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    json.dump(build(json.load(open(sys.argv[1], encoding="utf-8"))), sys.stdout, indent=2, ensure_ascii=False)
    print()
