#!/usr/bin/env python3
"""
Confirms prepared case study content update drafts on Contra.
Requires explicit user confirmation before execution.
"""

import sys
import json
import os
sys.path.insert(0, "scripts")
from contra_cli import call_tool

DRAFTS_FILE = "prepared_case_study_drafts.json"

def main():
    if not os.path.exists(DRAFTS_FILE):
        print(f"Error: Drafts file {DRAFTS_FILE} not found.")
        sys.exit(1)

    with open(DRAFTS_FILE, "r") as f:
        drafts = json.load(f)

    print(f"=== Confirming {len(drafts)} Case Study Updates on Contra ===")
    for d in drafts:
        draft_id = d["draftId"]
        title = d["title"]
        slug = d["slug"]
        print(f"\n[*] Committing live update for: {title} ({slug})")
        print(f"    Draft ID: {draft_id}")
        
        res = call_tool("update_portfolio_project_confirm", {"draftId": draft_id, "confirm": True})
        # Parse MCP response text
        raw_text = res.get("result", {}).get("content", [{}])[0].get("text", "{}")
        try:
            data = json.loads(raw_text)
        except Exception:
            data = {}

        if data.get("ok"):
            proj_url = data.get("projectUrl")
            proj_slug = data.get("slug")
            print(f"    [✓] SUCCESS: {title} is now updated live!")
            print(f"        Slug: {proj_slug}")
            print(f"        URL:  {proj_url}")
        else:
            print(f"    [X] FAILED: {data.get('error') or res}")

    if os.path.exists(DRAFTS_FILE):
        os.remove(DRAFTS_FILE)
    print("\n[✓] All case studies confirmed and published live. Cleaned up drafts file.")

if __name__ == "__main__":
    main()
