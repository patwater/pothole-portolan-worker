# Proposal 2026-12-13-002: register New York's open datasets in the fetcher's query policy

**Problem it relieves.** New York's current figures sit in three NYC Open Data datasets, but `scripts/fetch_source.py` refuses any `/resource/` query on a dataset that has no entry in `DATASET_POLICY`, and that file is protected from automated runs. Every New York source that would carry current numbers (the Mayor's Management Report chapters, the work orders metadata, the mayor's release) failed to fetch on 2026-12-13, so the dossier is stuck on Comptroller audits from 2002 and 2016 until these datasets can be queried.

**Change.** Register the three datasets as aggregate-only, the same rule Chicago's 311 data has, and add New York's 311 location and identity columns to `SENSITIVE_FIELDS` before any query is listed:

- `erm2-nwe9`, 311 Service Requests from 2010 to present (record-level).
- `x9wy-ing4`, Street Pothole Work Orders, Closed (record-level, with locations).
- `6yyb-pb25`, Street Pavement Ratings (per street segment).

The exact diff follows. The column names come from the 311 dataset's published data dictionary and should be confirmed against the catalog entry the next Fetch archives (`nyc-dataset-columns`).

**What happens after approval.** Extract lists a grouped 311 query (complaint type Street Condition or Highway Condition, by descriptor and year, groups of 10 or more), and once the catalog entry gives the column names, grouped queries on closed work orders by year and on pavement rating category by year.

```diff
diff --git a/scripts/fetch_source.py b/scripts/fetch_source.py
index 2af260d..d2b1359 100644
--- a/scripts/fetch_source.py
+++ b/scripts/fetch_source.py
@@ -193,6 +193,11 @@ SENSITIVE_FIELDS = {
     "street_address", "street_number", "street_name", "street_direction", "street_type", "latitude",
     "longitude", "x_coordinate", "y_coordinate", "location", "sr_number", "parent_sr_number",
     "legacy_sr_number",
+    # New York City 311 columns that locate or identify a single request (added 2026-12-13, before the first
+    # New York query; names from the 311 dataset's published data dictionary, to be confirmed by Fetch).
+    "unique_key", "incident_address", "incident_zip", "cross_street_1", "cross_street_2", "intersection_street_1",
+    "intersection_street_2", "landmark", "bbl", "x_coordinate_state_plane", "y_coordinate_state_plane",
+    "resolution_description", "taxi_pick_up_location",
 }
 # Fields that may appear only inside a narrowly scoped query. service_details is the third level of the 311
 # case taxonomy: it is needed to tell potholes from other pavement defects, but it can hold typed text, so it
@@ -210,6 +215,12 @@ DATASET_POLICY = {
     # registered, which is the safe way to be wrong.
     "v6vf-nfxy": {"aggregate_only": True, "max_limit": 5000},   # Chicago 311 Service Requests (record-level)
     "7as2-ds3y": {"aggregate_only": True, "max_limit": 5000},   # Chicago 311 Pot Holes Reported, historical (record-level)
+    # New York City, registered 2026-12-13 before the first New York query. 311 requests and closed pothole work
+    # orders are record-level with locations, and pavement ratings are per street segment, so all three take
+    # grouped counts only.
+    "erm2-nwe9": {"aggregate_only": True, "max_limit": 5000},   # NYC 311 Service Requests from 2010 (record-level)
+    "x9wy-ing4": {"aggregate_only": True, "max_limit": 5000},   # NYC Street Pothole Work Orders - Closed (record-level)
+    "6yyb-pb25": {"aggregate_only": True, "max_limit": 5000},   # NYC Street Pavement Ratings (per segment)
 }
 
 
```
