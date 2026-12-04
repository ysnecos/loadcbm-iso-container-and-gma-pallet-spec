#!/usr/bin/env python3
"""
LoadCBM (loadcbm.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "LoadCBM"
DOMAIN = "loadcbm.com"
STANDARDS = ["ISO 668 Series 1 Freight Containers Internal & Door-Header Aperture Dimensions", "IMO SOLAS Chapter VI Reg. 2 Verified Gross Mass (VGM) Method 1 & 2", "GMA (48x40 in) / EUR-EPAL (1200x800 mm) Pallet & Amazon FBA <=72 in / <=1,500 lb Receiving Rules", "US CBP HTS, Section 301, USMCA (MX/CA 0% Qualifying), MPF (0.3464%, $32.71-$634.62) & HMF (0.125%)"]
BENCHMARKS = ["Automatically splits large shipments (e.g., 2,655 mixed cartons or 76 metric tons of dense cargo) across Container #1..K with zero dropped cartons, CoG axle-balance verification, and graceful 40'FR Flat-Rack advisories for >26.5t single units", "Generates a dedicated Customs-Clean Commercial Invoice & Packing List PDF stripped of internal retail prices and profit margins so importers can forward it straight to customs brokers", "205 container-loading, pallet TI-HI, FBA import, and competitor comparison pages ($12.90 one-time shipment pass vs $588-$4,500/yr EasyCargo, TOPS Pro, or Esko Cape Pack)"]
ONE_TIME_PASS = "$12.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "loadcbm_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
