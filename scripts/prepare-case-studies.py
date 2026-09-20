#!/usr/bin/env python3
"""
Prepares full case study content updates for the 4 flagship portfolio projects on Contra.
Follows prepare-and-confirm safety protocol.
"""

import sys
import json
sys.path.insert(0, "scripts")
from contra_cli import call_tool

CASE_STUDIES = [
    {
        "slug": "MlPbONqF-enterprise-cloud-migration-4500-instances-to-open-stack",
        "title": "Enterprise Cloud Migration: 4,500 Instances to OpenStack",
        "description": "Migrated 4,500+ private cloud instances to OpenStack on OpenShift in 6 weeks with 80% labor hour reduction and zero data loss.",
        "roles": ["Principal Cloud Architect", "Migration Lead"],
        "tools": ["Bash", "Ceph", "OpenShift", "OpenStack", "Python"],
        "organizations": [{"name": "ADIP", "url": "https://adip.cdmx.gob.mx"}],
        "diagram_url": "https://raw.githubusercontent.com/renich/contra/main/assets/diagrams/adip-migration.png",
        "rst_path": "case-studies/adip-openstack-openshift-migration.rst"
    },
    {
        "slug": "6ZNWPseo-dollar45kyr-cloud-cost-optimization-and-zero-downtime-os-upgrade",
        "title": "$45k/Yr Cloud Cost Optimization & Zero-Downtime OS Upgrade",
        "description": "Slashed monthly GCP spend by 35% ($45k+/year savings) and delivered zero-downtime rolling OS upgrade to CentOS Stream 10.",
        "roles": ["Cloud Architect", "Infrastructure Manager"],
        "tools": ["CentOS", "Google Cloud Platform", "Linux", "OpenTofu", "Terraform"],
        "organizations": [{"name": "AdvantageMLS", "url": "https://advantagemls.com"}],
        "diagram_url": "https://raw.githubusercontent.com/renich/contra/main/assets/diagrams/advantagemls-gcp.png",
        "rst_path": "case-studies/advantagemls-gcp-cost-optimization.rst"
    },
    {
        "slug": "YMEcRWYm-ha-open-stack-control-plane-on-google-cloud-platform",
        "title": "HA OpenStack Control Plane on Google Cloud Platform",
        "description": "Solved GCP VPC SDN Layer-2 impedance mismatch to deploy an HA OpenStack control plane in under 3 weeks, saving $80k in team fees.",
        "roles": ["Lead Cloud Consultant", "Systems Architect"],
        "tools": ["CentOS", "Google Cloud Platform", "Linux", "OpenStack", "OpenTofu"],
        "organizations": [{"name": "Modelyo", "url": "https://modelyo.com"}],
        "diagram_url": "https://raw.githubusercontent.com/renich/contra/main/assets/diagrams/modelyo-openstack-gcp.png",
        "rst_path": "case-studies/modelyo-openstack-on-gcp.rst"
    },
    {
        "slug": "2YFqb7UL-scaling-global-virtualization-to-150k-v-ms-and-s3-storage",
        "title": "Scaling Global Virtualization to 150k+ VMs & S3 Storage",
        "description": "Scaled global IaaS fleet to 150,000+ tenant VMs across 10 datacenters at 99.95% uptime and boosted S3 storage throughput by 40%.",
        "roles": ["Infrastructure Engineer", "Systems Administrator"],
        "tools": ["Ceph", "KVM", "Linux", "Podman", "Puppet"],
        "organizations": [{"name": "CloudSigma", "url": "https://cloudsigma.com"}],
        "diagram_url": "https://raw.githubusercontent.com/renich/contra/main/assets/diagrams/cloudsigma-kvm.png",
        "rst_path": "case-studies/cloudsigma-global-kvm-scaling.rst"
    }
]

def rst_to_markdown(rst_path: str, diagram_url: str) -> str:
    with open(rst_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Convert RST headers and image tags to clean Markdown
    lines = text.splitlines()
    md_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        # Skip top document title decorations
        if set(line.strip()) == set("=") and i < 4:
            i += 1
            continue
        # Field lines (:Role: etc)
        if line.startswith(":") and ":" in line[1:]:
            parts = line.strip().split(":", 2)
            if len(parts) >= 3:
                key = parts[1].strip()
                val = parts[2].strip()
                md_lines.append(f"**{key}**: {val}  ")
                i += 1
                continue
        # Image directives
        if line.strip().startswith(".. image::"):
            # skip alt, align, etc
            while i < len(lines) and (lines[i].strip().startswith(".. image::") or lines[i].strip().startswith(":") or lines[i].strip() == ""):
                i += 1
            md_lines.append(f"\n![Systems Architecture]({diagram_url})\n")
            continue
        # Section titles: line followed by === or ---
        if i + 1 < len(lines) and set(lines[i+1].strip()).issubset(set("=-~")) and len(lines[i+1].strip()) >= len(line.strip()) and lines[i+1].strip():
            header_char = lines[i+1].strip()[0]
            if header_char == "=":
                md_lines.append(f"\n## {line.strip()}\n")
            else:
                md_lines.append(f"\n### {line.strip()}\n")
            i += 2
            continue

        # In-line markup conversions
        cleaned = line.replace("``", "`")
        md_lines.append(cleaned)
        i += 1

    return "\n".join(md_lines).strip()

def main():
    drafts = []
    print("=== Preparing Case Study Content Updates on Contra ===")
    for cs in CASE_STUDIES:
        slug = cs["slug"]
        print(f"\n[*] Preparing Case Study for: {cs['title']} ({slug})")
        content_md = rst_to_markdown(cs["rst_path"], cs["diagram_url"])
        
        args = {
            "slug": slug,
            "title": cs["title"],
            "description": cs["description"],
            "content": content_md,
            "roles": cs["roles"],
            "tools": cs["tools"],
            "organizations": cs["organizations"]
        }
        
        res = call_tool("update_portfolio_project_prepare", args)
        sc = res.get("result", {}).get("structuredContent", {})
        draft_id = sc.get("draftId")
        preview = sc.get("preview", {})
        changes = preview.get("changes", [])
        
        print(f"  Draft ID: {draft_id}")
        print(f"  Summary:  {preview.get('summary')}")
        print("  Changes Preview:")
        for c in changes:
            print(f"    - {c.get('field')}: {str(c.get('from'))[:30]} -> {str(c.get('to'))[:30]}")
            
        drafts.append({
            "draftId": draft_id,
            "slug": slug,
            "title": cs["title"],
            "preview": preview
        })
        
    with open("prepared_case_study_drafts.json", "w") as f:
        json.dump(drafts, f, indent=2)
    print("\n[✓] All 4 case study update drafts prepared in prepared_case_study_drafts.json")

if __name__ == "__main__":
    main()
