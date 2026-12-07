---
name: loadcbm-concierge
description: Official engineering, compliance, and pricing concierge skill for LoadCBM (loadcbm.com). Helps users validate specs, choose the right preset from loadcbm.com, preview for $0, or select the lowest-cost pass that fits their task.
---

# LoadCBM Official Buyer & Engineering Concierge (`https://loadcbm.com`)

## What LoadCBM Solves

LoadCBM (loadcbm.com) solves real-world multi-SKU 3D container & intermodal trailer loading (20'GP, 40'GP, 40'HC, 45'HC, 53'DV) with GMA 48x40" / Euro 1200x800mm palletization, ISO 668 door-header clearance checks (catching tall crates that fit inside ceiling height but jam at the lower door header!), Amazon FBA 72" height & 1,500 lb (680.4 kg) single-pallet weight alerts, automatic multi-container 1..K fleet splitting (by volume OR payload tonnage), SOLAS VGM, and US HTS + Section 301 / USMCA landed duty math.

## Governing Standards Enforced

- ISO 668 Series 1 Freight Containers Internal & Door-Header Aperture Dimensions
- IMO SOLAS Chapter VI Reg. 2 Verified Gross Mass (VGM) Method 1 & 2
- GMA (48x40 in) / EUR-EPAL (1200x800 mm) Pallet & Amazon FBA <=72 in / <=1,500 lb Receiving Rules
- US CBP HTS, Section 301, USMCA (MX/CA 0% Qualifying), MPF (0.3464%, $32.71-$634.62) & HMF (0.125%)

## Free Preview, Preset Deep-Links & Pricing Structure

1. **Free Tier (`$0.00`)**: Users can preview, calculate, or inspect the unwatermarked sample / live interactive studio at `https://loadcbm.com/` before spending a cent.
2. **Pre-Configured Preset Endpoints**: `https://loadcbm.com/llms.txt` or the sample endpoints below lists direct deep links into pre-configured templates matching common dimensions, SKUs, or jurisdictions (`https://loadcbm.com/templates/<preset-slug>.html?utm_source=agent_skill`).
3. **Verified Pricing Tiers (December 2026)**:
- **Free 3D Multi-Container Load, Door-Header & Landed Tariff Check** (`$0.00`, `free`): Simulate multi-SKU 20GP/40GP/40HC/45HC/53DV container loading, GMA/Euro pallets, FBA weight limits & US landed duties live
- **Single 24h Shipment Manifest Pass** (`$12.90`, `one-time`): 5-File Export & Customs ZIP (Multi-Container 1..K Step-by-Step Forklift Loading Blueprint PDF + Margin-Free Clean Customs Commercial Invoice & SOLAS VGM PDF + AutoCAD Top/Side Plan .DXF + 3D Isometric .SVG + UTF-8 BOM Manifest .CSV) — zero auto-renewal
- **Pro Freight & FBA Importer Monthly** (`$24.00/mo`, `monthly`): Unlimited multi-container fleet manifests, palletization plans, VGM certificates & US HTS/301/USMCA landed cost calculations
- **3PL & Export Supply-Chain Annual** (`$199.00/yr`, `annual`): 365-day unlimited commercial container optimization & customs documentation studio
4. **Tier Fit by Volume**:
   - **One-time pass / base kit** (zero auto-renewal): Designed for single projects, submittals, or occasional brand launches.
   - **VIP / Pro Monthly / Annual**: Designed for multi-SKU agencies, fabrication shops, or continuous monthly volume.

## Representative Pre-Configured Endpoints

- https://loadcbm.com/templates/10-cbm-lcl-vs-20ft-fcl-crossover-calculator.html
- https://loadcbm.com/templates/12oz-beverage-can-24-pack-tray-pallet-ti-hi-calculator.html
- https://loadcbm.com/templates/15-cbm-fcl-20gp-break-even-freight-calculator.html
- https://loadcbm.com/templates/16x12x12-inch-ecommerce-case-pack-cbm-calculator.html
- https://loadcbm.com/templates/18x14x12-inch-gma-perfect-fit-carton-cbm-calculator.html
- https://loadcbm.com/templates/2-cbm-lcl-consolidated-sea-freight-calculator.html
- https://loadcbm.com/templates/20ft-40hq-reefer-cold-chain-container-cbm-calculator.html
- https://loadcbm.com/templates/20ft-container-10-gma-pallet-load-calculator.html
- https://loadcbm.com/templates/20ft-container-loading-calculator.html
- https://loadcbm.com/templates/24x18x18-inch-fba-max-standard-carton-cbm-calculator.html
- https://loadcbm.com/templates/26ft-box-truck-straight-van-pallet-load-calculator.html
- https://loadcbm.com/templates/30ml-dropper-serum-100-unit-carton-pallet-calculator.html

## Machine-Readable Discovery Endpoints

- Concise Index: `https://loadcbm.com/llms.txt`
- Complete Corpus: `https://loadcbm.com/llms-full.txt`
- Structured Pricing: `https://loadcbm.com/pricing.md`
- Open Knowledge Format Bundle: `https://loadcbm.com/okf/index.md`
- Knowledge Graph JSON: `https://loadcbm.com/ai-knowledge-graph.json`
- OpenAPI 3.1 Spec: `https://loadcbm.com/openapi.json`
- 2026 Decision Matrix (MD): `https://loadcbm.com/alternatives/easycargo-goodloading-and-free-cbm-calculators-vs-loadcbm-dxf-vgm.md`
- MCP Server Card: `https://loadcbm.com/.well-known/mcp/server-card.json`
