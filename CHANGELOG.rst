=========
Changelog
=========

All notable changes to the Contra consulting and systems engineering operations repository will be documented in this file.

The format is based on `Keep a Changelog <https://keepachangelog.com/en/1.0.0/>`_, and this project adheres to `Semantic Versioning <https://semver.org/spec/v2.0.0.html>`_.

Formatting Standard: All documentation strictly follows Sphinx reStructuredText conventions with zero spaces around forward slashes (``word/word``).

Version 1.4.1 (2026-10-15)
==========================

Fixed (v1.4.1)
--------------

* **Contra Community BlockNote AST Formatting & Link Rendering**:
   * Updated ``parse_content_blocks`` in ``scripts/contra-community.py`` after verifying Contra's frontend BlockNote schema (``textStyles`` disabled, ``paragraph`` blocks with ``link`` inline nodes enabled).
   * Stripped raw reStructuredText inline markup (``**bold**`` and ````code````) so published posts do not display literal asterisks or double backticks.
   * Split body content per line so numbered items and bullet points render as distinct paragraph blocks instead of collapsing into single run-on paragraphs.
   * Converted service and portfolio URLs into native BlockNote ``"type": "link"`` inline nodes so call-to-action links are directly clickable in the Contra feed.
* **Contra MCP CLI Job Feed Null-Safety**:
   * Fixed ``AttributeError`` in ``cmd_feed`` within ``scripts/contra-cli.py`` when open job listings return ``budget: null``.

Version 1.4.0 (2026-10-08)
==========================

Added (v1.4.0)
--------------

* **Contra Community Forensic Post Vault Expansion: VMware-to-KVM Series (72 Posts Total)**:
   * Authored and staged 8 specialized forensic teardowns (Posts 65 through 72) in ``docs/posts/`` focusing on the technical mechanics of migrating VMware workloads to enterprise KVM/QEMU, Libvirt, and Ceph:
     * Post 65: Windows storage controller driver missing VirtIO, ``0x0000007B`` BSOD boot loops, and offline registry injection via ``virt-v2v``.
     * Post 66: VMDK thin-to-thick conversion blowup, unmapped zero blocks, ``-S 4k`` sparse hole-punching, and direct Ceph RBD network streaming.
     * Post 67: Replacing vSphere Distributed Switches (DVS) with wire-speed native Linux Bridge VLAN filtering (``vlan_filtering 1``) and LACP bonding without Open vSwitch daemon complexity.
     * Post 68: Open-source Storage vMotion parity using QEMU drive-mirror and dirty bitmap block tracking over NBD with zero guest downtime.
     * Post 69: Architectural critique of Proxmox cluster state engines (``pmxcfs`` quorum freezes) versus hardened Enterprise Linux KVM with declarative Libvirt XML and GitOps automation.
     * Post 70: Replacing Veeam and proprietary CBT locking with native QEMU dirty bitmap incremental backups and non-blocking external snapshots.
     * Post 71: Resolving KVM database p99 query latency degradation via declarative vNUMA mirroring, strict ``numatune`` memory node binding, and 1:1 vCPU core pinning.
     * Post 72: vSphere HA failover parity using Corosync and Pacemaker with mandatory IPMI/iLO/Redfish hardware fencing (STONITH) to eliminate split-brain data corruption.
   * All posts link directly to the productized sprint `VMware Virtualization Rescue: Sovereign KVM & Ceph Migration <services/vmware-to-kvm-virtualization-rescue.rst>`_ on Contra with banner ``assets/banners/service-vmware-rescue.jpg``.
   * Updated master post index catalog in ``docs/posts/index.rst`` to reflect all 72 posts.

Changed (v1.4.0)
----------------

* **Live Contra Profile Alignment**:
   * Applied live profile draft update via Contra MCP, refreshing public bio copy to highlight enterprise Linux virtualization, Ceph distributed storage, and sovereign infrastructure architecture.
   * Confirmed ``availableForWork`` status actively broadcasted on Contra.

Version 1.3.0 (2026-09-29)
==========================

Added (v1.3.0)
--------------

* **Contra Community Forensic Post Vault Full Expansion (64 Posts Total)**:
   * Authored and staged 32 new problem-aware architectural teardowns (Posts 33 through 64) in ``docs/posts/``, expanding the total vault to 64 posts.
   * Full 64-post pipeline provides 8 daily business-hour dispatches across 8 full business days of unique content before cleanly cycling oldest posts.
   * Batch A (Linux & Systems Hardening): ``/tmp`` mounting without ``noexec/nosuid/nodev``, Linux kernel network sysctls (SYN cookies, ICMP redirects, rp_filter), Systemd service watchdogs & restart rate limiting (``StartLimitBurst``), NVMe multi-queue I/O schedulers (``none`` vs legacy ``bfq``), Auditd kernel syscall auditing with immutable rules (``-e 2``), Compressed RAM swap (``zram-generator``) preventing disk thrashing, PAM stack order privilege escalation vulnerabilities, and Dual-bank A/B immutable OS rollbacks with ``systemd-sysupdate``.
   * Batch B (Database & Ingress Architecture): PostgreSQL connection starvation and PgBouncer pooling, MySQL/MariaDB ``innodb_buffer_pool_size`` default trap, Read-after-write replication lag mitigation via ProxySQL, Redis single-threaded blocking (``KEYS *`` and large ``FLUSHALL`` freezes), HAProxy stick-tables wire-speed rate-limiting, Caddy automatic ACME 429 lockout traps during staging, BIND9 open recursion 50x UDP amplification DDoS, and TCP Keepalive vs firewall conntrack timeouts.
   * Batch C (Virtualization, Storage & Cloud FinOps): Dual-stack IPv6 routing black holes & Happy Eyeballs, TLS 1.3 0-RTT replay vulnerabilities on non-idempotent endpoints, Ceph BlueStore RocksDB write amplification and dedicated NVMe WAL/DB partitions, VirtIO memory ballooning latency spikes vs static guest allocations, Live KVM migration network saturation & dedicated 25GbE VLANs, Cloud NAT gateway bill shock and VPC Gateway Endpoints, Unattached Elastic IPs & orphan cloud resource cost leaks, and Multi-cloud network egress penalties on cross-cloud database connectivity.
   * Batch D (Identity, Security, Observability & AI): FreeIPA Kerberos cross-realm trust and missing DNS SRV records, SSH host key fingerprint pinning vs ``StrictHostKeyChecking=accept-new`` risks, Deprecated 1024-bit DKIM keys and automated 2048-bit rotation, Sovereign email PTR/rDNS mismatch causing spam folder placement, CI/CD runner Docker socket mounting and cloud IAM metadata theft, Air-gapped package caching (PyPI/npm/DNF) preventing upstream build outages, Grafana dashboard query storms causing self-inflicted Prometheus DDoS, and Deterministic AI agent harnesses with Model Context Protocol (MCP) typed schemas vs probabilistic wrappers.
   * Updated master post index catalog in ``docs/posts/index.rst`` to reflect all 64 posts.

Version 1.2.0 (2026-09-29)
==========================

Added (v1.2.0)
--------------

* **Contra Community Forensic Post Vault Expansion (Batch 2: Posts 25–32)**:
   * Authored and staged Posts 25 through 32 in ``docs/posts/`` expanding the vault to 32 problem-aware forensic teardowns.
   * Topics include: WireGuard mesh vs fragile IPsec tunnels, Linux OOM killer heuristics and cgroups v2 memory protection, Dynamic BGP routing to host with BIRD on bare-metal, Prometheus TSDB cardinality explosion and Thanos scaling, MariaDB Galera 2-node split-brain trap and garbd quorum, Ansible configuration drift and immutable RPM packaging, Cloud repatriation economics and bare-metal math, and Systemd namespace process sandboxing.
   * Total organic reach across first 24 posts reached 1,912 impressions on Contra Community.

Changed (v1.2.0)
----------------

* **Profile Positioning & Headline Correction**:
   * Resolved typographical error in live profile headline via Contra MCP, setting official headline to ``Principal Cloud Architect | OpenStack, KVM & SRE | RHCE``.

Version 1.1.0 (2026-09-21)
==========================

Added (v1.1.0)
--------------

* **AdvantageMLS FinOps Technical Teardown on Contra Community**:
   * Published an authoritative engineering teardown post live to Contra Community feed (`rSXUOJZe <https://contra.com/community/rSXUOJZe>`_) detailing the 35% GCP cost reduction ($45,000+/year) and zero-downtime CentOS Stream 10 upgrade.
   * Documented full teardown in `docs/community-post-finops-advantagemls.rst <docs/community-post-finops-advantagemls.rst>`_ and indexed in `docs/index.rst <docs/index.rst>`_.
   * Authored `scripts/publish-finops-post.py <scripts/publish-finops-post.py>`_ coordinating Cloudinary direct multipart upload and Relay GraphQL mutations.

* **Contra Community Forensic Engineering Post Vault (24 Posts)**:
   * Authored full 24-post vault of problem-aware architectural teardowns targeting unrecognized infrastructure liabilities in `docs/posts/ <docs/posts/>`_ and indexed in `docs/posts/index.rst <docs/posts/index.rst>`_.
   * Published Posts 01 through 14 live to Contra Community feed across Sep 21–22.
   * Topics expanded to cover: The Single HAProxy Illusion, Multi-Tenant Database Indexing/Load Average > 100, Zombie Cloud Storage Drains, Enterprise Root CA/Sub-CA Architecture, Custom Immutable Linux with mkosi/UKI, SSH Key Sprawl & FreeIPA, Kubernetes Over-Engineering vs Podman Quadlets, Perimeter VPN Ransomware Risks, Broadcom VMware Rescue, Alert Fatigue & Golden Signals, Distributed Database Clock Drift, DNSSEC & Split-Horizon BIND9, Sovereign Email Deliverability (exu), Docker Root Daemon Risks, Enterprise RPM Packaging, Deterministic AI Agent MCP Harnesses, Ceph Storage Rebalance Cascades, Docker Firewall Kernel iptables Bypass, PostgreSQL Autovacuum Starvation & Wraparound, KVM Cross-NUMA Latency & CPU Pinning, Kea DHCP with PostgreSQL HA, Cloud Overlay 1450 MTU Black Holes, Sovereign Air-Gapped Git Forges, and SELinux Type Enforcement for Containers.
   * Engineered stateful automated dispatch suite (`scripts/dispatch-forensic-post.py <scripts/dispatch-forensic-post.py>`_ and `scripts/dispatch-forensic-post.bash <scripts/dispatch-forensic-post.bash>`_) maintaining publication queues, automated Cloudinary banner uploads, and Relay GraphQL execution with native ``notify-send`` desktop alerts.
   * Configured strict community feed isolation (``add_to_profile = False``) to prevent social posts from creating draft placeholders in portfolio Work tab.
   * Installed and activated systemd user service and timer (`scripts/install-dispatcher-timer.bash <scripts/install-dispatcher-timer.bash>`_) scheduled to dispatch hourly across business hours (09:00–16:00 CST, 8 times/day).

Changed (v1.1.0)
----------------

* **Contra Community Topic Taxonomy Alignment**:
   * Probed live Contra community topic routing to demarcate valid 200 OK topic slugs from 404 dead slugs.
   * Audited and aligned all post hashtags across `docs/posts/post-*.rst <docs/posts/>`_ to verified 200 OK topic slugs (`#infrastructure`, `#sre`, `#devops`, `#cloud`, `#security`, `#cybersecurity`, `#database`, `#postgresql`, `#mariadb`, `#docker`, `#kubernetes`, `#networking`, `#finops`, `#linux`, `#backend`, `#architecture`, `#cloudarchitecture`, `#identitymanagement`, `#operatingsystems`, `#packaging`, `#fedora`, `#email`, `#privacy`, `#dns`, `#ai`, `#aiagents`, `#mcp`, `#llm`, `#softwareengineering`), eliminating orphaned 404 tags.

* **Catalog-Wide Deliverables Standardization Across All 12 Specialist Services**:
   * Standardized all 12 remaining specialist productized services on Contra via `scripts/update-specialist-services.py <scripts/update-specialist-services.py>`_.
   * Populated structured deliverables arrays (5 explicit deliverables per service) and rich-text ``### Tangible Engineering Deliverables`` blocks across the entire 16-service catalog.
   * Standardized services include: Hardened Linux & Containers, Autonomous AI & Agents, Sovereign Git Forge & CI/CD, HA Database Clusters, Zero-Trust Remote Access, SRE Observability Platform, Sovereign Enterprise Mail (exu), Enterprise RPM & DNF Repos, Enterprise FreeIPA HA & PKI, High-Availability Ingress (HAProxy/Caddy), Custom Immutable Linux (mkosi/UKI), and Core Sovereign Network Services (BIND9/Kea/Chrony).

Version 1.0.0 (2026-09-19)
==========================

Added (v1.0.0)
--------------

* **Productized Enterprise Services Catalog**: Published 16 fixed-scope architecture packages ($3,000–$6,500) and fractional advisory retainers ($2,000/week or $7,500/month):
   * `Infrastructure & Cloud Architecture Audit <services/infrastructure-architecture-audit.rst>`_
   * `Fractional Principal SRE/Platform Architect <services/fractional-principal-sre.rst>`_
   * `Hardened Linux & Container Infrastructure <services/hardened-linux-systems.rst>`_
   * `Autonomous AI & Agent Workflow Integration <services/ai-agent-workflow-integration.rst>`_
   * `Sovereign Git Forge & CI/CD Runner Platform Deployment <services/sovereign-git-forge-deployment.rst>`_
   * `VMware Virtualization Rescue: Sovereign Migration to KVM & Ceph <services/vmware-to-kvm-virtualization-rescue.rst>`_
   * `Cloud FinOps & Infrastructure Cost Optimization Sprint <services/cloud-cost-optimization.rst>`_
   * `High-Availability Database Cluster Deployment & Hardening <services/ha-database-clustering.rst>`_
   * `Zero-Trust Remote Access & Identity-Aware Architecture <services/zero-trust-infrastructure.rst>`_
   * `Production Observability & SRE Telemetry Platform <services/production-observability-telemetry.rst>`_
   * `Sovereign Enterprise Mail Server & exu Suite Deployment <services/sovereign-enterprise-mail-exu.rst>`_
   * `Enterprise RPM Packaging, GPG Signing & Automated DNF Repositories <services/rpm-packaging-dnf-repos.rst>`_
   * `Enterprise FreeIPA HA & Centralized PKI/CA Infrastructure <services/freeipa-ha-pki-ca.rst>`_
   * `High-Availability Ingress & Hardened Reverse Proxies: HAProxy & Caddy <services/ha-ingress-hardened-proxies.rst>`_
   * `Custom Linux Distribution & Immutable OS Engineering: mkosi & UKI <services/custom-linux-distro-immutable-os.rst>`_
   * `Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP <services/core-network-services-dns-dhcp-ntp.rst>`_

* **Flagship Portfolio Case Studies**: Published 4 verified technical postmortems detailing enterprise client architecture deliveries, populating full rich-text bodies and embedded D2 systems architecture diagrams to live Contra portfolio entities via automated MCP prepare/confirm pipelines:
   * `Enterprise Cloud Migration: 4,500 Instances to OpenStack on OpenShift <case-studies/adip-openstack-openshift-migration.rst>`_ (ADIP)
   * `$45k/Year Cloud Cost Optimization & Zero-Downtime OS Modernization <case-studies/advantagemls-gcp-cost-optimization.rst>`_ (AdvantageMLS)
   * `High-Availability OpenStack Control Plane on Google Cloud Platform <case-studies/modelyo-openstack-on-gcp.rst>`_ (Modelyo)
   * `Global Virtualization Scaling to 150,000+ Tenant VMs & S3 Storage <case-studies/cloudsigma-global-kvm-scaling.rst>`_ (CloudSigma)

* **Visual Systems Architecture Assets**: Generated and attached cohesive 3D isometric OctaneRender-style architecture covers across all 16 services and 4 portfolio projects on deep obsidian studio backdrops.

* **Contra Community Automation Suite**:
   * Reverse-engineered Contra's production Relay GraphQL architecture and Cloudinary direct multipart upload pipeline.
   * Created `scripts/contra-community.py <scripts/contra-community.py>`_ and `scripts/contra-community.bash <scripts/contra-community.bash>`_ supporting automated social post publication and live post inspection by slug.
   * Published Week 38 Engineering Dispatch live to Contra Community feed (`xTdaMev8 <https://contra.com/community/xTdaMev8-weekly-engineering-dispatch-or-week>`_).

* **Model Context Protocol (MCP) Self-Healing**: Implemented automated RFC 6749 token refresh in `scripts/contra-cli.py <scripts/contra-cli.py>`_ and `scripts/auth-contra.py <scripts/auth-contra.py>`_ to resolve 60-minute token expiration silently.

* **Consulting & Engineering Operations Manual**: Codified end-to-end consulting protocols in `docs/consulting-engineering-workflow.rst <docs/consulting-engineering-workflow.rst>`_, covering commercial pricing invariants ($3,000 floor, $3,000–$6,500 sprints, $2,000/week retainers), sovereign technical stances, Monday operational cadence, lead triage, SOW drafting, prepare-and-confirm safety boundaries, weekly digests, and PJP persistence.

* **Weekly Engineering Dispatch Manual**: Authored `docs/weekly-dispatch-2026-w38.rst <docs/weekly-dispatch-2026-w38.rst>`_ capturing Week 38 telemetry (326 commits, 30 repos, micros invariants, crinit v0.1.0 release).

* **Proposal & Intake Tooling**: Authored `proposals/intake-rubric.rst <proposals/intake-rubric.rst>`_, `proposals/sow-template.rst <proposals/sow-template.rst>`_, and `clients/_template/ <clients/_template/>`_.

Changed (v1.0.0)
----------------

* Claimed and synchronized custom Contra handle `@evalinux <https://contra.com/evalinux>`_, updating profile essentials and identity across documentation and CLI automation.
* Populated complete public profile bio with 20+ year enterprise track record (ADIP, AdvantageMLS, Modelyo, CloudSigma, Grupo QUID) and 6 verified authority links (LinkedIn, X/Twitter, GitLab, EVALinux, Blog, MxOS).
* Optimized profile headline to ``Principal Cloud Architect | OpenStack, KVM & SRE | RHCE``, maximizing keyword density while preserving executive seniority and RHCE certification.
* Populated multi-role taxonomy titles, industry categories, and historical date ranges across all 4 live flagship portfolio projects via automated MCP prepare/confirm pipelines, populating Contra's derived profile skills and SEO discovery tags.
* Hardened and restructured the 4 flagship Gateway Services (Infrastructure Audit, FinOps Sprint, VMware Virtualization Rescue, Fractional SRE) on Contra:
   * Replaced charged VMware copy with calm, enterprise-grade opening focusing on pilot validation and rollback checkpoints.
   * Qualified FinOps savings claims, anchoring directly in the AdvantageMLS $45,000+/year case study while framing future targets as audit milestones.
   * Refined service copy to eliminate platform-verification ambiguity ("verified outcomes" -> "production outcomes documented in our linked case studies").
   * Populated explicit structured deliverables arrays and rich-text deliverable blocks across all 4 gateway services.
* Added `scripts/apply-portfolio-metadata.py <scripts/apply-portfolio-metadata.py>`_ and `scripts/update-gateway-services.py <scripts/update-gateway-services.py>`_ for deterministic MCP catalog synchronization.
* Hardened repository documentation formatting standards across all `.rst` files, eliminating spaces around forward slashes (``word/word``) and validating clean compilation via ``rstcheck``.

