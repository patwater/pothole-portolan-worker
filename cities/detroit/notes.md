# Detroit: working notes

Behavior: Scout, 2026-12-14. Nothing here is a claim. Every statement below is a hypothesis drawn from background knowledge, not from a fetched page, and no search or fetch was made in this run. No figure below may be used until Fetch archives its source and Extract writes a claim. Names of agencies, datasets, programmes and reports are leads for Discover to confirm, not facts.

The supervisor asked on 2026-12-14 for more cities, and open data cities have been preferred since the batch of 2026-12-12; Detroit is one of them.

## Data regime (appears to be)

A US open data regime. Detroit appears to publish requests from its Improve Detroit app, potholes among them, on its open data portal, and may report pavement condition or road bond work. If that holds, Detroit tests a city where an app's request data and a road funding programme are both public.

| Strand | What appears to exist | Kind when extracted |
|--------|-----------------------|---------------------|
| Demand | Improve Detroit requests with a pothole issue type | `reported_demand` |
| Repair performance | Close dates in the request data | `response_time` |
| Condition | Any pavement rating from asset management reporting | `measured_condition` |
| Spending | Road funding, possibly from the state road fund and bonds | `spending` |

## Things to watch for in later behaviors

- **State ratings.** Michigan agencies may report condition on the PASER scale to the state; record the scale and the network rated.
- **Demand is not condition.** Any count of reports stays `reported_demand`, is never placed beside a condition figure as a measure of the road, and is never used to rank this city against another.
- **Record-level data.** Request and repair datasets can hold addresses and free text. Rule 7 applies: aggregates only, never rows that point to a person or a private address.
- **Index.** Do not assume a PCI. Record the index name, scale, survey year, share of the network surveyed and method as the source gives them, and never convert without a cited crosswalk.
- **Identifiers.** Any dataset id or page name in this file is a guess until Discover confirms it; Fetch must not build a URL from one.

## Open questions for Discover and Fetch

1. Does the Improve Detroit dataset code potholes separately?
2. Is there a PASER or other rating for Detroit's streets?

## Scout result (2026-12-14)

No sources listed, none fetched, no claims written. `claims.yaml` and `sources.yaml` are empty lists, as the content checks require from this stage. The next behavior is Discover.

## Discover result (2026-12-14)

5 sources listed, found by web search only; no page was opened. Detroit has a request dataset from its Improve Detroit app on the city's open data portal, a 2025 transportation asset management plan that Michigan requires and that should carry PASER ratings, and a department page on pothole repair and a council budget response. The regional council of governments publishes pavement ratings too. Open after this run: whether the plan breaks condition out for local streets as well as major roads.

## Extract result (2026-12-24)

One claim written, provisional and `policy`, by `scripts/extract_detroit.py`. Detroit's archive is the thinnest yet.

- **Unavailable:** the 2025 Transportation Asset Management Plan (which should carry PASER condition by road class), the pothole repair page and the DPW FY2024 budget answers to a council member. All three are on detroitmi.gov, whose robots.txt answered HTTP 403.
- **Improve Detroit Issues dataset page** (DetroitData, updated 13 November 2026): describes the request data (one row per issue, with type, description, status and opened, acknowledged and closed times; SeeClickFix platform) and names ten departments that use the app, public works among them. Written as the one claim. It links CSV, GeoJSON and ArcGIS downloads, but none was archived, so no request count or close time exists here. The page also says addresses are withheld for seven sensitive request types; potholes are not among them, so any later use of the data must aggregate.
- **SEMCOG pavement page:** not used for figures. Its poor-condition shares (2004, 2012 and a later summer) are for the whole SEMCOG region; the page names Detroit only in SEMCOG's own address. Its PASER description (1 to 10, good 8 to 10, fair 5 to 7, poor 1 to 4, visual inspection, collected each summer and fall) is the regional rating system and is mentioned in prose only. The script stops if the page later names Detroit elsewhere.

**Sources wished for:** the 2025 TAMP PDF; the city's pothole repair page; the DPW FY2024 budget response; the Improve Detroit CSV or ArcGIS layer (aggregate pothole requests by year and median days to close); SEMCOG's PASER data for roads within Detroit (available on request, or through the Michigan Transportation Asset Management Council's dashboards); the city budget's street fund and road bond figures.

## Assess result (2026-12-24)

`scripts/assess_detroit.py` re-derived the one claim from the page's JSON-LD dataset description, a separate copy of the text: ten departments, supported.

## Draft result (2026-12-24)

`dossier.md` written from the one claim. Each strand (condition, demand, repair, spending) states that nothing was archived and why; SEMCOG's PASER system is described as the regional rating system with no figures carried over.
