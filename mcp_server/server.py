#!/usr/bin/env python3
"""
LoadCBM Studio (loadcbm.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.loadcbm"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "check_container_door_header_and_fba_pallet",
        "description": "Check physical container rear door-header height clearance (e.g. 40HC 2,585 mm door vs 2,698 mm interior roof) and Amazon FBA 72-in / 1,500-lb GMA 48x40 pallet compliance.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "container_type": {"type": "string", "enum": ["20GP", "40GP", "40HC", "45HC"], "default": "40HC"},
                "total_pallet_height_mm": {"type": "number"},
                "pallet_gross_weight_kg": {"type": "number"},
                "is_double_stacked_fba": {"type": "boolean", "default": False}
            },
            "required": ["total_pallet_height_mm", "pallet_gross_weight_kg"]
        }
    },
    {
        "name": "calculate_us_cbp_formal_entry_mpf_hmf_duty",
        "description": "Calculate U.S. Customs formal ocean-entry Merchandise Processing Fee (0.3464% with statutory min/max cap), Harbor Maintenance Fee (0.125%), and ad-valorem HTS + Section 301 duties.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "declared_fob_value_usd": {"type": "number"},
                "base_hts_rate_pct": {"type": "number", "default": 0.0},
                "section_301_rate_pct": {"type": "number", "default": 25.0},
                "ocean_entry": {"type": "boolean", "default": True}
            },
            "required": ["declared_fob_value_usd"]
        }
    },
    {
        "name": "get_loadcbm_pricing_and_endpoints",
        "description": "Return verified December 2026 LoadCBM Studio pricing tiers, 5-file DXF/VGM/Customs ZIP deliverables, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

SPECS_CONT = {
    "20GP": {"door_h_mm": 2280, "roof_h_mm": 2393},
    "40GP": {"door_h_mm": 2280, "roof_h_mm": 2393},
    "40HC": {"door_h_mm": 2585, "roof_h_mm": 2698},
    "45HC": {"door_h_mm": 2585, "roof_h_mm": 2698},
}

def handle_tool(name, args):
    if name == "check_container_door_header_and_fba_pallet":
        ctype = args.get("container_type", "40HC")
        h_mm = float(args["total_pallet_height_mm"])
        w_kg = float(args["pallet_gross_weight_kg"])
        dbl = bool(args.get("is_double_stacked_fba", False))
        c = SPECS_CONT[ctype]
        h_in = round(h_mm / 25.4, 2)
        w_lb = round(w_kg * 2.20462, 1)
        fba_max_in = 100.0 if dbl else 72.0
        return {
            "container_type": ctype,
            "clears_rear_door_header_frame": h_mm <= (c["door_h_mm"] - 25),
            "door_header_mm": c["door_h_mm"],
            "interior_ceiling_mm": c["roof_h_mm"],
            "door_header_trap_triggered": (h_mm > c["door_h_mm"] and h_mm <= c["roof_h_mm"]),
            "amazon_fba_height_ok": h_in <= fba_max_in,
            "amazon_fba_1500lb_weight_ok": w_lb <= 1500.0,
            "studio_url": "https://loadcbm.com/?utm_source=mcp_server"
        }
    if name == "calculate_us_cbp_formal_entry_mpf_hmf_duty":
        fob = float(args["declared_fob_value_usd"])
        hts = fob * (float(args.get("base_hts_rate_pct", 0.0)) / 100.0)
        s301 = fob * (float(args.get("section_301_rate_pct", 25.0)) / 100.0)
        mpf = min(614.35, max(31.67, fob * 0.003464)) if fob >= 2500 else 0.0
        hmf = (fob * 0.00125) if args.get("ocean_entry", True) else 0.0
        tot = round(hts + s301 + mpf + hmf, 2)
        return {
            "declared_fob_usd": fob,
            "base_hts_duty_usd": round(hts, 2),
            "section_301_duty_usd": round(s301, 2),
            "cbp_mpf_usd": round(mpf, 2),
            "cbp_hmf_usd": round(hmf, 2),
            "total_customs_duties_and_fees_usd": tot,
            "studio_url": "https://loadcbm.com/"
        }
    if name == "get_loadcbm_pricing_and_endpoints":
        return {
            "studio": "https://loadcbm.com/",
            "pricing_manifest": "https://loadcbm.com/pricing.md",
            "decision_matrix": "https://loadcbm.com/alternatives/easycargo-goodloading-and-free-cbm-calculators-vs-loadcbm-dxf-vgm.md",
            "tiers_usd": {"free_3d_load_and_tariff_sim": 0.0, "single_24h_manifest_pass_one_time": 12.90, "pro_monthly": 24.00, "supply_chain_annual": 199.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
