#!/usr/bin/env python3
"""
scripts/publish-finops-post.py
Publishes the AdvantageMLS FinOps Teardown post to Contra Community.
"""

import sys
import os
import importlib.util

spec = importlib.util.spec_from_file_location("contra_community", "scripts/contra-community.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

post_text = """📉 Engineering Teardown: Cutting 35% ($45k+/Year) Off Monthly GCP Cloud Spend Without Degrading p99 Latency

Most cloud cost optimization guides offer the same generic advice: "turn off unused instances on weekends" or "buy committed use discounts." When you operate high-throughput production infrastructure supporting thousands of concurrent North American real estate broker portals and real-time MLS data streams (AdvantageMLS), shutting down workloads is not an option.

Escalating tenant demand had driven up monthly Google Cloud Platform bills across compute, unmanaged storage, and network egress. Compounding the challenge, the infrastructure ran on End-of-Life (EOL) CentOS 7 and 8 hosts, requiring an operating system overhaul without risking transactional database inconsistency or downtime.

Here is the exact systems audit and engineering teardown of how we achieved a 35% sustained reduction in monthly GCP spend ($45,000+ in annualized savings) while executing a rolling, zero-downtime OS modernization from CentOS 7/8 directly to CentOS Stream 10.

🔍 1. Zombie Storage & Snapshot Leak: Our billing audit uncovered thousands in monthly spend quietly absorbed by orphaned persistent SSDs left behind by terminated test instances, along with un-expiring snapshot chains. We codified automated snapshot lifecycle policies and pruned orphaned disks, reclaiming immediate recurring budget with zero operational impact.

⚖️ 2. Sizing via Empirical p99 Telemetry: Instead of arbitrary downsizing, we ingested historical p99 CPU, memory, and disk IOPS metrics across all machine families. Production nodes had been oversized to accommodate traffic spikes that only occurred two hours a day. We rightsized instance families, introduced ephemeral scheduling for non-production environments, and matched compute envelopes to empirical demand.

⚡ 3. Edge Caching & Slashing Egress Fees: Network egress across cloud zones and origin servers was an invisible financial drain. By re-architecting Cloud CDN edge cache rules for high-frequency MLS media assets, our cache hit ratio jumped past 85%. Origin compute load dropped dramatically, and expensive cross-zone network egress fees were eliminated.

🛡️ 4. Zero-Downtime OS Modernization: Rather than accepting costly extended support or risky rip-and-replace cutovers, we engineered a phased, canary-based rolling migration to CentOS Stream 10. Every cutover validated SELinux Enforcing confinement and health probes before routing production traffic, achieving 100% service uptime throughout the migration.

🏗️ 5. Codifying Everything in OpenTofu IaC: Cost optimization isn't a one-time clean-up; without declarative governance, cloud waste creeps back within quarters. We refactored legacy configurations into clean, modular OpenTofu Infrastructure-as-Code modules with automated drift detection and budget alerting policies.

🎯 Verifiable Production Outcomes:
• 35% sustained reduction in monthly GCP expenditures ($45,000+/year annualized savings)
• 100% service uptime maintained throughout the major operating system modernization
• 40% reduction in median broker portal page load times driven by 85%+ CDN edge caching
• Flawless security track record with zero incidents across multi-year operational management

Explore the complete architectural breakdown and systems diagrams in our published case study on Contra:
https://contra.com/p/6ZNWPseo-dollar45kyr-cloud-cost-optimization-and-zero-downtime-os-upgrade

Looking to audit and optimize your cloud footprint? Check out our 2-week Cloud FinOps & Cost Optimization Sprint:
https://contra.com/s/rLYsZ2vY-cloud-fin-ops-and-infrastructure-cost-optimization-sprint

#Cloud #FinOps #DevOps #SRE #Infrastructure #GCP #Linux #OpenTofu"""

tags = ["cloud", "finops", "devops", "sre", "infrastructure", "gcp", "linux", "opentofu"]
image_path = "assets/banners/case-advantagemls-gcp.jpg"

print("[*] Publishing AdvantageMLS FinOps teardown to Contra Community...")
res = cc.publish_post(
    text=post_text,
    image_path=image_path,
    tags=tags,
    share_to_feed=True,
    add_to_profile=True
)

post_id = res.get("id")
post_slug = res.get("slug")
print("\n==================================================")
print("🎉 Post Published Successfully!")
print(f"ID:   {post_id}")
print(f"Slug: {post_slug}")
print(f"URL:  https://contra.com/community/{post_slug}")
print("==================================================")
