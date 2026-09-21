=====================================================================================
Community Teardown: Slashed Monthly GCP Spend by 35% ($45k+/Year) at AdvantageMLS
=====================================================================================

:Author: René Bon Ćirić (Rénich)
:Date: 2026-09-21
:Scope: Cloud FinOps & Infrastructure Architecture Teardown
:Case Study Link: https://contra.com/p/6ZNWPseo-dollar45kyr-cloud-cost-optimization-and-zero-downtime-os-upgrade
:Service Link: https://contra.com/s/rLYsZ2vY-cloud-fin-ops-and-infrastructure-cost-optimization-sprint

Most cloud cost optimization guides give you the same generic advice: "turn off unused instances on weekends" or "buy committed use discounts."

When you're running high-throughput production infrastructure supporting thousands of concurrent North American real estate broker portals and real-time MLS data streams (AdvantageMLS), turning things off on weekends isn't an option.

Here is the exact systems audit and engineering teardown of how we achieved a 35% sustained reduction in monthly GCP spend ($45,000+ in annualized savings) while executing a rolling, zero-downtime OS modernization from CentOS 7/8 directly to CentOS Stream 10.

1. The Zombie Storage & Snapshot Leak
Our billing audit revealed thousands in monthly spend silently absorbed by orphaned persistent SSDs left behind by terminated test instances, alongside un-expiring snapshot chains. We codified automated snapshot lifecycle policies and pruned orphaned disks, reclaiming immediate recurring budget with zero operational impact.

2. Rightsizing via Empirical p99 Telemetry
Instead of arbitrary downsizing, we ingested historical p99 CPU, memory, and disk IOPS metrics across all machine families. Production compute nodes had been oversized to accommodate peak loads that only occurred two hours a day. We rightsized instance classes, introduced ephemeral scheduling for non-production environments, and matched compute envelopes to empirical demand.

3. Edge Caching & Eliminating Cross-Zone Egress Fees
Network egress across cloud zones and origin servers was an invisible financial hemorrhage. By re-architecting Content Delivery Network (CDN) edge cache rules for high-frequency MLS media assets, our cache hit ratio jumped past 85%. Origin compute load dropped dramatically, and expensive cloud network egress fees were slashed.

4. Zero-Downtime OS Modernization
The infrastructure was stranded on End-of-Life (EOL) CentOS 7/8 hosts. Rather than accepting costly extended support or risky rip-and-replace cutovers, we engineered a phased, canary-based rolling migration to CentOS Stream 10. Every cutover validated SELinux Enforcing confinement and health probes before routing production traffic, achieving 100% service uptime throughout the migration.

5. Codifying Everything in OpenTofu IaC
Cost optimization isn't a one-time clean-up; without declarative governance, cloud waste creeps back within quarters. We refactored legacy configurations into clean, modular OpenTofu Infrastructure-as-Code modules with automated drift detection and budget alerting policies.

The Business & Engineering Impact:
- 35% sustained reduction in monthly GCP cloud expenditures ($45,000+/year annualized savings).
- 100% service uptime maintained throughout the major operating system modernization.
- 40% reduction in median broker portal page load times driven by 85%+ CDN edge caching.
- Zero security breaches across multi-year operational management.

Inspect the full architectural postmortem and systems diagrams in our published case study on Contra:
https://contra.com/p/6ZNWPseo-dollar45kyr-cloud-cost-optimization-and-zero-downtime-os-upgrade

Or explore our fixed-scope Cloud FinOps & Infrastructure Optimization Sprint:
https://contra.com/s/rLYsZ2vY-cloud-fin-ops-and-infrastructure-cost-optimization-sprint

Publication Status
==================

* **Contra Community URL**: `https://contra.com/community/rSXUOJZe <https://contra.com/community/rSXUOJZe>`_
* **Relay Entity ID**: ``WyJTb2NpYWxQb3N0IiwxMzc4MDk0XQ==``
* **Post Slug**: ``rSXUOJZe``
* **Image CDN Asset**: ``https://media.contra.com/image/upload/xdnlcgwicvigomrynozf`` (ContraImage ID ``WyJDb250cmFJbWFnZSIsMjQ0MDUzMjU2XQ==``)
* **Publication Pipeline**: Fully automated via ``scripts/contra-community.bash`` utilizing reverse-engineered Relay GraphQL operations and Cloudinary direct multipart upload.
