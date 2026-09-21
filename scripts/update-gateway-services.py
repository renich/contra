#!/usr/bin/env python3
"""
scripts/update-gateway-services.py
Updates the 4 gateway services on Contra with:
- Tightened, calm enterprise openings (calmer VMware opening, qualified FinOps claims anchored to AdvantageMLS).
- Explicit tangible deliverable sections in description text.
- Full structured deliverables array matching Contra's schema.
"""

import sys
import json

sys.path.insert(0, "scripts")
from contra_cli import call_tool

GATEWAY_SERVICES = [
    {
        "slug": "BcYboLNL-fractional-principal-sre-and-platform-architect",
        "title": "Fractional Principal SRE & Platform Architect",
        "description": """Senior technical leadership and high-leverage architectural advisory for startups and scaling technology companies. Get the strategic guidance of a 20+ year Principal Systems Architect without full-time executive overhead.

Direct partner-level engagement with CTOs, VPs of Engineering, and lead developers to eliminate architectural bottlenecks, harden Linux and container infrastructure, and elevate engineering standards.

### Core Capabilities & Focus Areas
* **Architecture & Design Review**: In-depth RFC, ADR, and systems design reviews to prevent over-engineering, premature microservices, and proprietary vendor lock-in.
* **Platform & CI/CD Modernization**: Designing fast, deterministic, reproducible build systems (GitLab CI, GitHub Actions, GNU Make) and zero-downtime deployment pipelines.
* **Reliability & Observability Engineering**: Defining actionable SLIs/SLOs, alerting thresholds, and leading blameless postmortems with systemic remediations.
* **Mentorship & Quality Standards**: Uplifting mid-level engineers through rigorous code reviews, systems thinking, and Infrastructure-as-Code conventions.

### Tangible Ongoing Deliverables
* **Weekly Strategic Engineering Sync**: 30-minute high-bandwidth synchronization with CTO/VP of Engineering to review priorities and unblock platform decisions.
* **Architecture & RFC Reviews**: Rigorous asynchronous reviews of ADRs, systems designs, and critical infrastructure pull requests.
* **Reliability & SRE Telemetry Oversight**: Definition and monitoring of SLIs/SLOs, alerting thresholds, and incident remediations.
* **Tier-3 Escalation Advisory**: Direct guidance and rapid unblocking for high-severity platform and infrastructure incidents.
* **Continuous Cost & Capacity Governance**: Monthly cloud spend tracking, capacity planning, and technical debt prioritization.""",
        "deliverables": [
            {
                "title": "Weekly Strategic Engineering Sync",
                "description": "30-minute high-bandwidth synchronization with CTO/VP of Engineering to review priorities and unblock platform decisions."
            },
            {
                "title": "Architecture & RFC Reviews",
                "description": "Rigorous asynchronous reviews of ADRs, systems designs, and critical infrastructure pull requests."
            },
            {
                "title": "Reliability & SRE Telemetry Oversight",
                "description": "Definition and monitoring of SLIs/SLOs, alerting thresholds, and incident remediations."
            },
            {
                "title": "Tier-3 Escalation Advisory",
                "description": "Direct guidance and rapid unblocking for high-severity platform and infrastructure incidents."
            },
            {
                "title": "Continuous Cost & Capacity Governance",
                "description": "Monthly cloud spend tracking, capacity planning, and technical debt prioritization."
            }
        ]
    },
    {
        "slug": "FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration",
        "title": "VMware Virtualization Rescue: Sovereign KVM & Ceph Migration",
        "description": """Plan and execute a phased migration from VMware to a sovereign KVM-based platform, with pilot validation and documented rollback checkpoints.

We deliver a battle-tested, non-destructive migration pathway from VMware vSphere/ESXi to a sovereign virtualization foundation powered by Enterprise Linux (CentOS Stream 10), KVM/QEMU, and libvirt (backed by Ceph distributed storage for multi-node clusters or Software RAID for lean 1–3 host environments).

### Architecture & Safety Invariants
* **Non-Destructive Methodology**: Source VMware virtual machines remain completely untouched as cold backups until formal operational sign-off.
* **Validated Rollback Checkpoints**: Every cutover milestone includes explicit verification gates and rapid rollback procedures.
* **Substantial Long-Term TCO Reduction**: Eliminate recurring hypervisor license subscriptions, per-core licensing floors, and proprietary vendor lock-in with standard Enterprise Linux and KVM.
* **Zero Software License Fees**: The core KVM/QEMU, libvirt, and Linux platform software carries $0 in recurring software licensing fees forever.
* **Direct Principal Direction**: Every migration is architected and executed directly by Rénich Bon Ćirić (RHCE), with 20+ years of battle-tested virtualization experience running 150,000+ VMs globally (CloudSigma) and federal-scale government cloud migrations (ADIP).

### Turnkey Delivery Workflow
* **Workload Sizing & Discovery**: Review inventory exports to profile CPU/memory utilization, storage IOPS, and network throughput without production intrusion.
* **Target Hypervisor Deployment**: Clean installation of CentOS Stream 10, LACP bonded networking, kernel scheduler tuning, and SELinux Enforcing posture.
* **Storage Architecture**: High-speed Linux Software RAID (mdadm) for 1–3 host clusters or JBOD Ceph distributed storage pools for larger deployments.
* **Pilot & Phased Wave Migration**: Validating VirtIO driver parity on pilot VMs before scheduling non-disruptive wave cutovers.

### Tangible Engineering Deliverables
* **Pre-Migration Workload & Sizing Audit**: Complete VM inventory assessment, sizing matrix, CPU/memory overcommit analysis, and VirtIO compatibility report.
* **Hardened KVM Hypervisor Fleet**: Production-ready CentOS Stream 10 host cluster with bonded 10G/25G networking (LACP), tuned KVM/libvirt, and SELinux Enforcing confinement.
* **Pilot Validation & Non-Destructive Wave Migration**: Differential block sync and migration execution with cold backup preservation and verified rollback procedures.
* **Systems Operations Runbook**: Step-by-step documentation covering VM provisioning, live migration, snapshotting, and disaster recovery.
* **Automated Backup Integration & Admin Workshop**: Retention-policy backup pipelines and a hands-on knowledge transfer session for your systems administrators.""",
        "deliverables": [
            {
                "title": "Pre-Migration Workload & Sizing Audit",
                "description": "Complete VM inventory assessment, sizing matrix, CPU/memory overcommit analysis, and VirtIO compatibility report."
            },
            {
                "title": "Hardened KVM Hypervisor Fleet",
                "description": "Production-ready CentOS Stream 10 host cluster with bonded 10G/25G networking (LACP), tuned KVM/libvirt, and SELinux Enforcing confinement."
            },
            {
                "title": "Pilot Validation & Phased Migration",
                "description": "Differential block sync and wave migration execution with cold backup preservation and verified rollback procedures."
            },
            {
                "title": "Systems Operations Runbook",
                "description": "Step-by-step documentation covering VM provisioning, live migration, snapshotting, and disaster recovery."
            },
            {
                "title": "Automated Backup Integration & Workshop",
                "description": "Retention-policy backup pipelines and a hands-on knowledge transfer session for your internal systems administrators."
            }
        ]
    },
    {
        "slug": "rLYsZ2vY-cloud-fin-ops-and-infrastructure-cost-optimization-sprint",
        "title": "Cloud FinOps & Infrastructure Cost Optimization Sprint",
        "description": """Eliminate cloud infrastructure waste, rightsize overprovisioned workloads, and establish reproducible cost governance without compromising system performance or reliability.

Backed by verified real-world outcomes (including cutting AdvantageMLS's annual Google Cloud Platform spend by $45,000+ as documented in our case study), we execute a targeted 2-week engineering sprint analyzing p99 utilization metrics, eliminating idle resources, and optimizing data egress.

### Targeted Focus Areas
* **Architectural Rightsizing**: We do not merely cut instance sizes blindly; we analyze real-world p99 CPU, memory, and disk IOPS utilization to rightsize machine families safely.
* **Network Egress Optimization**: Network data transfer between cloud zones, regions, and to the public internet is often an invisible financial drain. We redesign CDN edge rules and internal routing to slash egress fees.
* **Declarative OpenTofu IaC Baseline**: Ensure cost savings remain permanent by codifying the optimized infrastructure in clean, modular OpenTofu/Terraform modules with automated drift detection.
* **Targeted Savings Goals**: We establish concrete, data-backed savings targets during the initial audit phase based on actual historical utilization, rather than generic projections.

### Tangible Engineering Deliverables
* **Comprehensive Cloud Spend & Resource Audit**: Complete billing breakdown identifying orphaned disks, unreferenced snapshots, idle load balancers, and unused IPs.
* **Prioritized Savings Opportunity Matrix**: Data-backed roadmap itemizing immediate low-risk reductions and architectural optimizations with projected ROI.
* **CDN Edge & Workload Optimization**: Implemented cache rules, storage lifecycle policies, and compute rightsizing across staging and production environments.
* **Modular OpenTofu IaC Repository**: Clean, drift-controlled OpenTofu modules codifying the optimized infrastructure with automated budget alerting policies.
* **Executive Financial Handover Report**: Verified before-and-after burn-rate verification report, runbook documentation, and 45-minute leadership debrief.""",
        "deliverables": [
            {
                "title": "Cloud Spend & Resource Audit",
                "description": "Complete billing breakdown identifying orphaned disks, unreferenced snapshots, idle load balancers, and unused IPs."
            },
            {
                "title": "Prioritized Savings Opportunity Matrix",
                "description": "Data-backed roadmap itemizing immediate low-risk reductions and architectural optimizations with projected ROI."
            },
            {
                "title": "CDN Edge & Workload Optimization",
                "description": "Implemented cache rules, storage lifecycle policies, and compute rightsizing across staging and production environments."
            },
            {
                "title": "Modular OpenTofu IaC Repository",
                "description": "Clean, drift-controlled OpenTofu modules codifying the optimized infrastructure with automated budget alerting policies."
            },
            {
                "title": "Executive Financial Handover Report",
                "description": "Verified before-and-after burn-rate verification report, runbook documentation, and 45-minute leadership debrief."
            }
        ]
    },
    {
        "slug": "62m2YcOk-infrastructure-and-cloud-architecture-audit",
        "title": "Infrastructure & Cloud Architecture Audit",
        "description": """Forensic, zero-assumption architectural evaluation of your production infrastructure, uncovering reliability bottlenecks, runaway cloud spend, and security gaps before they trigger downtime or compliance failures.

### Scope of Inspection
* **Topology & High Availability**: VPC/network routing, ingress/egress bottlenecks, multi-region resilience, failover mechanics.
* **Container & Compute Orchestration**: Rootless Podman/Docker posture, resource limits, systemd process supervision.
* **Security Posture & Compliance**: Host hardening, SELinux enforcement, secret lifecycle, firewall hygiene, least-privilege IAM.
* **CI/CD Pipeline Health**: Build velocity, test isolation, caching efficiency, supply chain security.
* **Cloud Cost Governance**: Idle resource identification, over-provisioned compute, storage lifecycles, egress drains.

### Tangible Engineering Deliverables
* **Executive Architecture Assessment**: High-level evaluation of infrastructure risks, technical debt score, single points of failure, and cost reduction potential.
* **Prioritized Remediation Roadmap**: Actionable, step-by-step engineering plan categorized by urgency (P0: Outage/Security, P1: Efficiency/Reliability, P2: Polish) with realistic effort estimates.
* **Target Systems Architecture Diagrams**: Declarative D2/Mermaid diagrams documenting current topology vs. recommended target architecture.
* **Strategic Debrief & Leadership Walkthrough**: 45-minute deep-dive video review and interactive Q&A session with your engineering leadership.""",
        "deliverables": [
            {
                "title": "Executive Architecture Assessment",
                "description": "High-level evaluation of infrastructure risks, technical debt scoring, single points of failure, and cost reduction potential."
            },
            {
                "title": "Prioritized Remediation Roadmap",
                "description": "Actionable engineering plan categorized by urgency (P0 Outage/Security, P1 Reliability/Efficiency, P2 Polish) with effort estimates."
            },
            {
                "title": "Target Systems Architecture Diagrams",
                "description": "Declarative diagrams documenting current topology vs. recommended target architecture."
            },
            {
                "title": "Strategic Debrief & Leadership Walkthrough",
                "description": "45-minute deep-dive video session walking through findings and addressing technical questions with your engineering leadership."
            }
        ]
    }
]

def main():
    print("=== Updating 4 Gateway Services on Contra ===")
    for s in GATEWAY_SERVICES:
        slug = s["slug"]
        title = s["title"]
        print(f"\n[*] Processing: {title} ({slug})")
        
        args = {
            "slug": slug,
            "description": s["description"],
            "deliverables": s["deliverables"]
        }
        
        # Step 1: Prepare
        p_res = call_tool("update_productized_service_prepare", args)
        sc = p_res.get("result", {}).get("structuredContent", {})
        draft_id = sc.get("draftId")
        if not draft_id:
            print(f"    [X] Prepare failed: {p_res}")
            sys.exit(1)
        print(f"    [+] Draft ID: {draft_id}")
        
        # Step 2: Confirm
        c_res = call_tool("update_productized_service_confirm", {"draftId": draft_id, "confirm": True})
        c_sc = c_res.get("result", {}).get("structuredContent", {})
        if not c_sc.get("ok"):
            print(f"    [X] Confirm failed: {c_res}")
            sys.exit(1)
        print(f"    [✓] Successfully updated and published live: {title}")

    print("\n[✓] All 4 Gateway Services updated live with deliverables and hardened copy!")

if __name__ == "__main__":
    main()
