#!/usr/bin/env python3
"""Extract behavior for Detroit: derive claims from archived copies in sources/.

Two of Detroit's five listed sources were archived. The 2025 Transportation Asset Management Plan,
the pothole repair page and the public works department's FY2024 budget answers are all on
detroitmi.gov, whose robots.txt answered HTTP 403, so the condition, repair and spending strands are
empty in this round.

What is used:
- The Improve Detroit Issues dataset page on DetroitData (the city's CKAN catalog, last updated
  13 November 2026): what the request data holds and which departments use the app. The page links
  the data files but holds no count, so the only figure taken is the number of departments named.

What is not used:
- The SEMCOG pavement page. Its figures (the share of roads rated poor in 2004, 2012 and a later
  summer) are for the whole Southeast Michigan region, not Detroit; the page names Detroit only in
  SEMCOG's own postal address. Its description of the PASER rating scale is used in prose only, as
  the regional system, not as a Detroit figure. The script checks that the page still gives no
  Detroit figure, so a later version that does is noticed.

Run with: python3 -I scripts/extract_detroit.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import ExtractError, Ledger, run  # noqa: E402

SLUG = "detroit"
ISSUES = "det-improve-detroit-issues"
ISSUES_DOC = "the Improve Detroit Issues dataset page on DetroitData, the City of Detroit's open data catalog"


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    d = led.arc(ISSUES)
    if "Detroit" not in d.flat:
        raise ExtractError("dataset page does not name Detroit")
    d.require(r"Improve Detroit Issues - Dataset - DetroitData", "page title")
    d.require(r"Organization City of Detroit", "publisher")
    d.require(r"Last Updated November 13, 2026", "last updated")
    d.require(r"Detroiters use Improve Detroit to submit non-emergency service requests to the City and to check the status "
              r"of non-emergency requests such as potholes", "pothole mention")
    d.require(r"Improve Detroit uses the SeeClickFix CRM system from CivicPlus", "platform")
    listed = d.get(r"City of Detroit departments that use Improve Detroit are: ([A-Za-z ,]+?)\. DoIT acts as system "
                   r"administrators", "department list")
    depts = [x.strip() for x in re.split(r",| and ", listed) if x.strip()]
    if len(depts) != len(set(depts)):
        raise ExtractError(f"department list has repeats: {depts}")
    claims.append(led.base(
        ISSUES, id="det-improve-detroit-departments",
        statement=f"The Improve Detroit request dataset page, as updated in 2026, names {len(depts)} City of Detroit departments "
                  "that use the app to take non-emergency requests, potholes among them.",
        value=len(depts), unit="city departments", period="2026", kind="policy",
        method=f"Count of the departments listed on {ISSUES_DOC} ({', '.join(depts)}); the technology department, which "
               "administers the system, is listed separately and not counted.",
        confidence="provisional",
        caveats="The page says which department handles potholes only implicitly (public works is among those listed). It "
                "gives no count of requests; the data files it links were not archived. Counts from them would measure how "
                "much residents report, not road condition."))

    # SEMCOG: regional only. Stop if it starts giving a Detroit figure, so the choice is revisited.
    s = led.arc("det-semcog-pavement")
    s.require(r"Pavement - SEMCOG", "SEMCOG page title")
    s.require(r"of the roads evaluated in the SEMCOG region were considered to be in poor condition", "regional framing")
    mentions = [m.start() for m in re.finditer(r"Detroit", s.flat)]
    address = s.flat.find("Detroit, Michigan 48226")
    if any(abs(m - address) > 5 for m in mentions):
        raise ExtractError("SEMCOG page now names Detroit outside its address; review it for Detroit figures")
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))
