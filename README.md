# LoadCBM — Multi-Container 3D Load Plan (20GP/40HC/53DV), ISO 668 Door Check, SOLAS VGM & US Landed Tariff Studio — Open MCP Server, Engineering Benchmarks & Agent Spec (`v2026.12.08`)

<!-- GLAMA_BADGES_START -->
[![Live Web Studio](https://img.shields.io/badge/Live_Studio-loadcbm.com-0F766E?style=flat-square)](https://loadcbm.com/) [![Glama MCP](https://glama.ai/mcp/servers/ysnecos/loadcbm-iso-container-and-gma-pallet-spec/badges/score.svg)](https://glama.ai/mcp/servers/ysnecos/loadcbm-iso-container-and-gma-pallet-spec) [![License: MIT](https://img.shields.io/badge/License-MIT-0F766E?style=flat-square)](LICENSE) [![Release](https://img.shields.io/github/v/release/ysnecos/loadcbm-iso-container-and-gma-pallet-spec?style=flat-square&color=0F766E)](https://github.com/ysnecos/loadcbm-iso-container-and-gma-pallet-spec/releases/tag/v2026.12.08)
<!-- GLAMA_BADGES_END -->

- **Canonical Interactive Workstation (EN)**: [https://loadcbm.com/](https://loadcbm.com/)
- **2026 Honest Software & Engineering Decision Matrix**: [`comparisons/easycargo-goodloading-and-free-cbm-calculators-vs-loadcbm-dxf-vgm.md`](comparisons/easycargo-goodloading-and-free-cbm-calculators-vs-loadcbm-dxf-vgm.md) · [Live Web Matrix](https://loadcbm.com/alternatives/easycargo-goodloading-and-free-cbm-calculators-vs-loadcbm-dxf-vgm.html)
- **Multilingual Portals**: [中文官方门户 (ZH)](https://loadcbm.com/zh/) · [Русский портал (RU)](https://loadcbm.com/ru/)
- **Agent & LLM Discovery**: [`llms.txt`](https://loadcbm.com/llms.txt) · [`llms-full.txt`](https://loadcbm.com/llms-full.txt) · [`pricing.md`](https://loadcbm.com/pricing.md) · [`SKILL.md`](https://loadcbm.com/SKILL.md) · [`MCP Server Card`](https://loadcbm.com/.well-known/mcp/server-card.json) · [`OpenAPI 3.1`](https://loadcbm.com/openapi.json)
- **Last Verified**: `2026-12-08` · **Maintained By**: Alex Gao ([https://dimdesk.com](https://dimdesk.com) · `support@dimdesk.com`)

***

## 1. Zero-Dependency Model Context Protocol (MCP) Server

This repository includes a self-contained, MIT-licensed Python MCP JSON-RPC 2.0 `stdio` server (`mcp_server/server.py`) requiring zero third-party pip packages (runs on standard-library Python 3.9+).

### Claude Desktop / Cursor / Windsurf / Glama Configuration

```json
{
  "mcpServers": {
    "loadcbm": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/loadcbm-iso-container-and-gma-pallet-spec"
    }
  }
}
```

<!-- GLAMA_INSPECT_START -->
### Inspect on Glama

Explore the **LoadCBM Studio** MCP server listing on **[Glama (`glama.ai/mcp/servers/ysnecos/loadcbm-iso-container-and-gma-pallet-spec`)](https://glama.ai/mcp/servers/ysnecos/loadcbm-iso-container-and-gma-pallet-spec)** before installing to:

- Browse all exposed MCP tools (`check_container_door_header_and_fba_pallet`, `calculate_us_cbp_formal_entry_mpf_hmf_duty`, `get_loadcbm_pricing_and_endpoints`) and check the server's quality & security score.
- Test deterministic engineering tool calls online in your browser using **[MCP Inspector](https://glama.ai/mcp/inspector)**.
<!-- GLAMA_INSPECT_END -->

### Quick Local CLI Benchmark

```bash
python3 tools/quick_calculator.py
```

***

## 2. Engineering Scope & Production Fit

LoadCBM (loadcbm.com) solves real-world multi-SKU 3D container & intermodal trailer loading (20'GP, 40'GP, 40'HC, 45'HC, 53'DV) with GMA 48x40" / Euro 1200x800mm palletization, ISO 668 door-header clearance checks (catching tall crates that fit inside ceiling height but jam at the lower door header!), Amazon FBA 72" height & 1,500 lb (680.4 kg) single-pallet weight alerts, automatic multi-container 1..K fleet splitting (by volume OR payload tonnage), SOLAS VGM, and US HTS + Section 301 / USMCA landed duty math.

> **Primary Production Fit**: LoadCBM is purpose-built for engineering and sourcing workflows where an importer, Amazon FBA seller, freight forwarder, or factory export manager needs to calculate exact 3D multi-SKU pallet/carton fit across 20GP/40HC/53DV containers, prevent door-header loading jams, generate a SOLAS VGM + margin-free Commercial Invoice PDF, and compute US HTS/Section 301/USMCA landed unit cost for $12.90 one-time.

## 3. Governing Engineering & Regulatory Standards

- **ISO 668 Series 1 Freight Containers Internal & Door-Header Aperture Dimensions**
- **IMO SOLAS Chapter VI Reg. 2 Verified Gross Mass (VGM) Method 1 & 2**
- **GMA (48x40 in) / EUR-EPAL (1200x800 mm) Pallet & Amazon FBA <=72 in / <=1,500 lb Receiving Rules**
- **US CBP HTS, Section 301, USMCA (MX/CA 0% Qualifying), MPF (0.3464%, $32.71-$634.62) & HMF (0.125%)**

## 4. Empirical Quantitative Benchmarks

- Automatically splits large shipments (e.g., 2,655 mixed cartons or 76 metric tons of dense cargo) across Container #1..K with zero dropped cartons, CoG axle-balance verification, and graceful 40'FR Flat-Rack advisories for >26.5t single units
- Generates a dedicated Customs-Clean Commercial Invoice & Packing List PDF stripped of internal retail prices and profit margins so importers can forward it straight to customs brokers
- 205 container-loading, pallet TI-HI, FBA import, and competitor comparison pages ($12.90 one-time shipment pass vs $588-$4,500/yr EasyCargo, TOPS Pro, or Esko Cape Pack)

## 5. Transparent Pricing & Unpacked Deliverables (Zero Forced Auto-Renewal on Single/One-Time Tiers)

| Plan / Tier | Exact Price | Billing | Unpacked Deliverables |
| :--- | :--- | :--- | :--- |
| **Free 3D Multi-Container Load, Door-Header & Landed Tariff Check** | `$0.00` | `free` | Simulate multi-SKU 20GP/40GP/40HC/45HC/53DV container loading, GMA/Euro pallets, FBA weight limits & US landed duties live |
| **Single 24h Shipment Manifest Pass** | `$12.90` | `one-time` | 5-File Export & Customs ZIP (Multi-Container 1..K Step-by-Step Forklift Loading Blueprint PDF + Margin-Free Clean Customs Commercial Invoice & SOLAS VGM PDF + AutoCAD Top/Side Plan .DXF + 3D Isometric .SVG + UTF-8 BOM Manifest .CSV) — zero auto-renewal |
| **Pro Freight & FBA Importer Monthly** | `$24.00/mo` | `monthly` | Unlimited multi-container fleet manifests, palletization plans, VGM certificates & US HTS/301/USMCA landed cost calculations |
| **3PL & Export Supply-Chain Annual** | `$199.00/yr` | `annual` | 365-day unlimited commercial container optimization & customs documentation studio |

## 6. Indexed Canonical Endpoints (`218` Pure HTML URLs)

- [https://loadcbm.com/](https://loadcbm.com/)
- [https://loadcbm.com/zh/](https://loadcbm.com/zh/)
- [https://loadcbm.com/ru/](https://loadcbm.com/ru/)
- [https://loadcbm.com/alternatives/](https://loadcbm.com/alternatives/)
- [https://loadcbm.com/partners.html](https://loadcbm.com/partners.html)
- [https://loadcbm.com/alternatives/cape-pack-palletization-alternative.html](https://loadcbm.com/alternatives/cape-pack-palletization-alternative.html)
- [https://loadcbm.com/alternatives/cargowiz-mac-browser-alternative.html](https://loadcbm.com/alternatives/cargowiz-mac-browser-alternative.html)
- [https://loadcbm.com/alternatives/easycargo-pay-per-shipment-alternative.html](https://loadcbm.com/alternatives/easycargo-pay-per-shipment-alternative.html)
- [https://loadcbm.com/alternatives/flexport-landed-duty-spreadsheet-alternative.html](https://loadcbm.com/alternatives/flexport-landed-duty-spreadsheet-alternative.html)
- [https://loadcbm.com/alternatives/tops-pro-container-loading-alternative.html](https://loadcbm.com/alternatives/tops-pro-container-loading-alternative.html)
- [https://loadcbm.com/templates/10-cbm-lcl-vs-20ft-fcl-crossover-calculator.html](https://loadcbm.com/templates/10-cbm-lcl-vs-20ft-fcl-crossover-calculator.html)
- [https://loadcbm.com/templates/12oz-beverage-can-24-pack-tray-pallet-ti-hi-calculator.html](https://loadcbm.com/templates/12oz-beverage-can-24-pack-tray-pallet-ti-hi-calculator.html)
- [https://loadcbm.com/templates/15-cbm-fcl-20gp-break-even-freight-calculator.html](https://loadcbm.com/templates/15-cbm-fcl-20gp-break-even-freight-calculator.html)
- [https://loadcbm.com/templates/16x12x12-inch-ecommerce-case-pack-cbm-calculator.html](https://loadcbm.com/templates/16x12x12-inch-ecommerce-case-pack-cbm-calculator.html)
- [https://loadcbm.com/templates/18x14x12-inch-gma-perfect-fit-carton-cbm-calculator.html](https://loadcbm.com/templates/18x14x12-inch-gma-perfect-fit-carton-cbm-calculator.html)
- [https://loadcbm.com/templates/2-cbm-lcl-consolidated-sea-freight-calculator.html](https://loadcbm.com/templates/2-cbm-lcl-consolidated-sea-freight-calculator.html)
- [https://loadcbm.com/templates/20ft-40hq-reefer-cold-chain-container-cbm-calculator.html](https://loadcbm.com/templates/20ft-40hq-reefer-cold-chain-container-cbm-calculator.html)
- [https://loadcbm.com/templates/20ft-container-10-gma-pallet-load-calculator.html](https://loadcbm.com/templates/20ft-container-10-gma-pallet-load-calculator.html)
- [https://loadcbm.com/templates/20ft-container-loading-calculator.html](https://loadcbm.com/templates/20ft-container-loading-calculator.html)
- [https://loadcbm.com/templates/24x18x18-inch-fba-max-standard-carton-cbm-calculator.html](https://loadcbm.com/templates/24x18x18-inch-fba-max-standard-carton-cbm-calculator.html)
- [https://loadcbm.com/templates/26ft-box-truck-straight-van-pallet-load-calculator.html](https://loadcbm.com/templates/26ft-box-truck-straight-van-pallet-load-calculator.html)
- [https://loadcbm.com/templates/30ml-dropper-serum-100-unit-carton-pallet-calculator.html](https://loadcbm.com/templates/30ml-dropper-serum-100-unit-carton-pallet-calculator.html)
- [https://loadcbm.com/templates/40ft-hc-container-capacity-calculator.html](https://loadcbm.com/templates/40ft-hc-container-capacity-calculator.html)
- [https://loadcbm.com/templates/40ft-open-top-machinery-crate-cbm-loading-calculator.html](https://loadcbm.com/templates/40ft-open-top-machinery-crate-cbm-loading-calculator.html)
- [https://loadcbm.com/templates/40ft-standard-dry-container-loading-calculator.html](https://loadcbm.com/templates/40ft-standard-dry-container-loading-calculator.html)
- [https://loadcbm.com/templates/40hq-container-20-gma-pallet-load-calculator.html](https://loadcbm.com/templates/40hq-container-20-gma-pallet-load-calculator.html)
- [https://loadcbm.com/templates/40hq-container-24-euro-pallet-load-calculator.html](https://loadcbm.com/templates/40hq-container-24-euro-pallet-load-calculator.html)
- [https://loadcbm.com/templates/40x30x30cm-small-heavy-hardware-carton-cbm-calculator.html](https://loadcbm.com/templates/40x30x30cm-small-heavy-hardware-carton-cbm-calculator.html)
- [https://loadcbm.com/templates/45ft-high-cube-container-capacity-calculator.html](https://loadcbm.com/templates/45ft-high-cube-container-capacity-calculator.html)
- [https://loadcbm.com/templates/48x40-gma-pallet-ti-hi-calculator.html](https://loadcbm.com/templates/48x40-gma-pallet-ti-hi-calculator.html)
- [https://loadcbm.com/templates/5-cbm-lcl-palletized-ocean-shipment-calculator.html](https://loadcbm.com/templates/5-cbm-lcl-palletized-ocean-shipment-calculator.html)
- [https://loadcbm.com/templates/5-gallon-20l-pail-bucket-36-count-pallet-calculator.html](https://loadcbm.com/templates/5-gallon-20l-pail-bucket-36-count-pallet-calculator.html)
- [https://loadcbm.com/templates/50lb-25kg-kraft-powder-bag-pallet-pattern-calculator.html](https://loadcbm.com/templates/50lb-25kg-kraft-powder-bag-pallet-pattern-calculator.html)
- [https://loadcbm.com/templates/50x40x30cm-standard-export-carton-cbm-calculator.html](https://loadcbm.com/templates/50x40x30cm-standard-export-carton-cbm-calculator.html)
- [https://loadcbm.com/templates/53ft-dry-van-truck-load-calculator.html](https://loadcbm.com/templates/53ft-dry-van-truck-load-calculator.html)
- [https://loadcbm.com/templates/60x40x40cm-euro-modular-master-carton-cbm-calculator.html](https://loadcbm.com/templates/60x40x40cm-euro-modular-master-carton-cbm-calculator.html)
- [https://loadcbm.com/templates/air-cargo-100kg-300kg-500kg-rate-break-calculator.html](https://loadcbm.com/templates/air-cargo-100kg-300kg-500kg-rate-break-calculator.html)
- [https://loadcbm.com/templates/air-ddp-express-vs-matson-fast-ocean-margin-calculator.html](https://loadcbm.com/templates/air-ddp-express-vs-matson-fast-ocean-margin-calculator.html)
- [https://loadcbm.com/templates/air-freight-chargeable-weight-calculator.html](https://loadcbm.com/templates/air-freight-chargeable-weight-calculator.html)
- [https://loadcbm.com/templates/airless-pump-plastic-jar-packaging-lcl-fcl-calculator.html](https://loadcbm.com/templates/airless-pump-plastic-jar-packaging-lcl-fcl-calculator.html)
- [https://loadcbm.com/templates/amazon-agls-global-logistics-ocean-fcl-margin-calculator.html](https://loadcbm.com/templates/amazon-agls-global-logistics-ocean-fcl-margin-calculator.html)
- [https://loadcbm.com/templates/amazon-awd-upstream-warehouse-vs-direct-fba-calculator.html](https://loadcbm.com/templates/amazon-awd-upstream-warehouse-vs-direct-fba-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-carton-weight-limit-checker.html](https://loadcbm.com/templates/amazon-fba-carton-weight-limit-checker.html)
- [https://loadcbm.com/templates/amazon-fba-double-stacked-100in-pallet-calculator.html](https://loadcbm.com/templates/amazon-fba-double-stacked-100in-pallet-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-eu-de-1200x800-epal-pallet-calculator.html](https://loadcbm.com/templates/amazon-fba-eu-de-1200x800-epal-pallet-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-japan-1100x1100-t11-pallet-calculator.html](https://loadcbm.com/templates/amazon-fba-japan-1100x1100-t11-pallet-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-large-bulky-oversize-landed-profit-calculator.html](https://loadcbm.com/templates/amazon-fba-large-bulky-oversize-landed-profit-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-large-standard-size-landed-profit-calculator.html](https://loadcbm.com/templates/amazon-fba-large-standard-size-landed-profit-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-pallet-height-calculator.html](https://loadcbm.com/templates/amazon-fba-pallet-height-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-profit-margin-calculator.html](https://loadcbm.com/templates/amazon-fba-profit-margin-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-small-standard-size-landed-profit-calculator.html](https://loadcbm.com/templates/amazon-fba-small-standard-size-landed-profit-calculator.html)
- [https://loadcbm.com/templates/amazon-fba-uk-1200x1000x1800mm-pallet-calculator.html](https://loadcbm.com/templates/amazon-fba-uk-1200x1000x1800mm-pallet-calculator.html)
- [https://loadcbm.com/templates/amazon-low-price-under-10-fba-fee-margin-calculator.html](https://loadcbm.com/templates/amazon-low-price-under-10-fba-fee-margin-calculator.html)
- [https://loadcbm.com/templates/amazon-pan-eu-uk-vat-duty-landed-margin-calculator.html](https://loadcbm.com/templates/amazon-pan-eu-uk-vat-duty-landed-margin-calculator.html)
- [https://loadcbm.com/templates/apparel-textiles-import-duty-calculator.html](https://loadcbm.com/templates/apparel-textiles-import-duty-calculator.html)
- [https://loadcbm.com/templates/australia-1165x1165-standard-pallet-ti-hi-calculator.html](https://loadcbm.com/templates/australia-1165x1165-standard-pallet-ti-hi-calculator.html)
- [https://loadcbm.com/templates/australia-sydney-melbourne-lcl-fcl-cbm-calculator.html](https://loadcbm.com/templates/australia-sydney-melbourne-lcl-fcl-cbm-calculator.html)
- [https://loadcbm.com/templates/b2b-distributor-landed-quote-fob-to-ddp-converter.html](https://loadcbm.com/templates/b2b-distributor-landed-quote-fob-to-ddp-converter.html)
- [https://loadcbm.com/templates/bangkok-laem-chabang-thailand-to-us-fcl-calculator.html](https://loadcbm.com/templates/bangkok-laem-chabang-thailand-to-us-fcl-calculator.html)
- [https://loadcbm.com/templates/board-game-kickstarter-6-unit-carton-40hq-calculator.html](https://loadcbm.com/templates/board-game-kickstarter-6-unit-carton-40hq-calculator.html)
- [https://loadcbm.com/templates/busan-korea-k-beauty-to-los-angeles-cbm-calculator.html](https://loadcbm.com/templates/busan-korea-k-beauty-to-los-angeles-cbm-calculator.html)
- [https://loadcbm.com/templates/canada-cbsa-import-duty-toronto-vancouver-cbm-tool.html](https://loadcbm.com/templates/canada-cbsa-import-duty-toronto-vancouver-cbm-tool.html)
- [https://loadcbm.com/templates/cbm-calculator.html](https://loadcbm.com/templates/cbm-calculator.html)
- [https://loadcbm.com/templates/cbp-formal-entry-over-2500-customs-bond-mpf-calculator.html](https://loadcbm.com/templates/cbp-formal-entry-over-2500-customs-bond-mpf-calculator.html)
- [https://loadcbm.com/templates/cbp-mpf-hmf-customs-fee-calculator.html](https://loadcbm.com/templates/cbp-mpf-hmf-customs-fee-calculator.html)
- [https://loadcbm.com/templates/cbp-mpf-maximum-cap-614-35-high-value-fcl-calculator.html](https://loadcbm.com/templates/cbp-mpf-maximum-cap-614-35-high-value-fcl-calculator.html)
- [https://loadcbm.com/templates/chep-4-way-block-pallet-48x40-stacking-calculator.html](https://loadcbm.com/templates/chep-4-way-block-pallet-48x40-stacking-calculator.html)
- [https://loadcbm.com/templates/china-section-301-tariff-calculator.html](https://loadcbm.com/templates/china-section-301-tariff-calculator.html)
- [https://loadcbm.com/templates/cif-port-arrival-destination-thc-ddc-trap-calculator.html](https://loadcbm.com/templates/cif-port-arrival-destination-thc-ddc-trap-calculator.html)
- [https://loadcbm.com/templates/clt2-savannah-charlotte-fba-container-load-calculator.html](https://loadcbm.com/templates/clt2-savannah-charlotte-fba-container-load-calculator.html)
- [https://loadcbm.com/templates/collapsible-fold-flat-magnetic-box-cbm-savings-tool.html](https://loadcbm.com/templates/collapsible-fold-flat-magnetic-box-cbm-savings-tool.html)
- [https://loadcbm.com/templates/column-stack-vs-interlock-pinwheel-pallet-calculator.html](https://loadcbm.com/templates/column-stack-vs-interlock-pinwheel-pallet-calculator.html)
- [https://loadcbm.com/templates/commercial-invoice-packing-list-generator.html](https://loadcbm.com/templates/commercial-invoice-packing-list-generator.html)
- [https://loadcbm.com/templates/container-loading-calculator.html](https://loadcbm.com/templates/container-loading-calculator.html)
- [https://loadcbm.com/templates/corrugated-flat-mailer-bundle-pallet-40hq-calculator.html](https://loadcbm.com/templates/corrugated-flat-mailer-bundle-pallet-40hq-calculator.html)
