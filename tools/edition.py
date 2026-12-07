"""The one place an edition is named. Every builder imports from here.

Validation figures are computed in the OSRM_Server repo (eu117_criterion.py,
the mode-share check) and copied here with their source; everything else is
read from the results directory.
"""
import os

EDITION = "EU-300"
INDEX_NAME = "Pedalability Index: Cycling Risk"
DATA_STEM = "eu300"                       # data/eu300_city_index.csv, ...
OSRM_REPO = os.environ.get("OSRM_REPO", r"C:\dev\OSRM_Server")
RESULTS = os.environ.get("EDITION_RESULTS",
                         os.path.join(OSRM_REPO, "ccri_pilot", "results300s_sub_da"))
BOUNDARIES = os.path.join(os.path.dirname(RESULTS), "data")   # the ccri_pilot the results came from

RELEASE = "2.1.0"                         # edition 2.1: directed low-stress accessibility
SCALE_VERSION = "2"                       # ccri_pilot/pedalability_scale_v2.json; v1 scores are not comparable

# from results300s_sub_da/criterion.log and eu300_modeshare.py --match full
# (ccri_pilot/edition_directed_a/README.md)
CRITERION_RR = 0.81                       # KSI rate ratio per +10 index points
CRITERION_CI = (0.74, 0.89)
MODESHARE_RHO = 0.55                      # Spearman vs Eurostat TT1007V
MODESHARE_N = 223
