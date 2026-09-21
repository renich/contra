#!/usr/bin/env python3
"""
scripts/apply-portfolio-metadata.py
Applies verified taxonomy roles, industries, and date ranges across the 4 flagship
portfolio projects on Contra to populate derived profile skills and SEO tags.
"""

import sys
import json

sys.path.insert(0, "scripts")
from contra_cli import call_tool

UPDATES = [
    {
        "slug": "2YFqb7UL-scaling-global-virtualization-to-150k-v-ms-and-s3-storage",
        "title": "Scaling Global Virtualization to 150k+ VMs & S3 Storage",
        "roles": ["Cloud Infrastructure Architect", "DevOps Engineer", "Systems Engineer"],
        "industries": ["IT Infrastructure", "Telecommunications"],
        "startedAt": "2015-04-01",
        "endedAt": "2021-07-31"
    },
    {
        "slug": "MlPbONqF-enterprise-cloud-migration-4500-instances-to-open-stack",
        "title": "Enterprise Cloud Migration: 4,500 Instances to OpenStack",
        "roles": ["Cloud Infrastructure Architect", "DevOps Engineer", "Technical Lead"],
        "industries": ["Government & Public Administration"],
        "startedAt": "2025-12-01",
        "endedAt": "2026-04-30"
    },
    {
        "slug": "6ZNWPseo-dollar45kyr-cloud-cost-optimization-and-zero-downtime-os-upgrade",
        "title": "$45k/Yr Cloud Cost Optimization & Zero-Downtime OS Upgrade",
        "roles": ["Cloud Infrastructure Architect", "DevOps Engineer", "Platform Engineer"],
        "industries": ["Real Estate"],
        "startedAt": "2018-01-01",
        "endedAt": "2026-09-01"
    },
    {
        "slug": "YMEcRWYm-ha-open-stack-control-plane-on-google-cloud-platform",
        "title": "HA OpenStack Control Plane on Google Cloud Platform",
        "roles": ["Cloud Infrastructure Architect", "Systems Engineer", "Consultant"],
        "industries": ["IT Infrastructure", "Computer Software"],
        "startedAt": "2025-11-01",
        "endedAt": "2025-12-31"
    }
]

def main():
    print("=== Applying Portfolio Project Metadata Updates on Contra ===")
    for item in UPDATES:
        slug = item["slug"]
        title = item["title"]
        print(f"\n[*] Processing: {title}")
        print(f"    Slug:       {slug}")
        print(f"    Roles:      {item['roles']}")
        print(f"    Industries: {item['industries']}")
        print(f"    Dates:      {item['startedAt']} -> {item['endedAt']}")

        args = {
            "slug": slug,
            "roles": item["roles"],
            "industries": item["industries"],
            "startedAt": item["startedAt"],
            "endedAt": item["endedAt"]
        }

        # Step 1: Prepare
        p_res = call_tool("update_portfolio_project_prepare", args)
        sc = p_res.get("result", {}).get("structuredContent", {})
        draft_id = sc.get("draftId")
        if not draft_id:
            print(f"    [X] ERROR: Failed to prepare draft: {p_res}")
            sys.exit(1)
        print(f"    [+] Draft ID: {draft_id}")

        # Step 2: Confirm
        c_res = call_tool("update_portfolio_project_confirm", {"draftId": draft_id, "confirm": True})
        c_sc = c_res.get("result", {}).get("structuredContent", {})
        if not c_sc.get("ok"):
            print(f"    [X] ERROR: Confirmation failed: {c_res}")
            sys.exit(1)
        print("    [✓] Update confirmed successfully live!")

    # Verify all 4
    print("\n=== Verifying All Portfolio Projects Live State ===")
    v_res = call_tool("list_portfolio_projects", {"username": "evalinux"})
    projects = v_res.get("result", {}).get("structuredContent", {}).get("projects", [])
    for p in projects:
        print(f"\n* Title:      {p.get('title')}")
        print(f"  Slug:       {p.get('slug')}")
        print(f"  Roles:      {p.get('roles')}")
        print(f"  Industries: {p.get('industries')}")
        print(f"  Dates:      {p.get('startedAt')} to {p.get('endedAt')}")

if __name__ == "__main__":
    main()
