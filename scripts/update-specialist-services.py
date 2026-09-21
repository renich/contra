#!/usr/bin/env python3
"""
scripts/update-specialist-services.py
Standardizes the remaining 12 specialist productized services on Contra with:
- Production-complete, hardened markdown descriptions.
- Explicit '### Tangible Engineering Deliverables' section in each description.
- Full structured deliverables array matching Contra's schema.
"""

import sys
import json
import time

sys.path.insert(0, "scripts")
from contra_cli import call_tool

SPECIALIST_SERVICES = [
    {
        "slug": "Xbg7ALqN-hardened-linux-and-container-infrastructure",
        "title": "Hardened Linux & Container Infrastructure",
        "description": """Standard Linux cloud instances and default container setups run with dangerous privileges: root daemons, broad attack surfaces, permissive SELinux, unauthenticated local sockets, and vulnerable supply chains.

This service transforms your Linux hosts and container environments into hardened, immutable, zero-trust infrastructure designed to withstand hostile environments and strict compliance audits.

### Scope & Architecture Invariants
* **SELinux & Kernel Hardening**: Transition to SELinux Enforcing mode without breaking workloads, custom Type Enforcement (.te) policies, and network/memory sysctl tuning.
* **Rootless Podman & Systemd Quadlets**: Migrate privileged Docker daemons to unprivileged rootless Podman containers natively supervised by systemd Quadlets.
* **PKI, TLS & Secret Hygiene**: Private CA setup, automated certificate renewal, memory-backed tmpfs for runtime secrets, and 600 key permissions.
* **Declarative Images & RPM Packaging**: Immutable system image baselines (mkosi/UKI) and custom RPM packaging following Fedora/EPEL standards.

### Tangible Engineering Deliverables
* **Automated Ansible Hardening Playbooks**: Production-ready, idempotent Ansible roles (FQCN standard) applying SELinux, kernel sysctls, and auditd rules.
* **Rootless Podman Quadlet Manifests**: Fully declared systemd container units with user namespace mapping and isolated volume labeling (:z/:Z).
* **Private PKI & Certificate Lifecycle Pipeline**: Internal CA automation with automated certificate issuance, rotation hooks, and secure tmpfs secret mounting.
* **Compliance & Security Verification Suite**: Automated test suite executing CIS benchmark checks and verifying SELinux Enforcing confinement.
* **Systems Administration & Rollback Runbook**: Clear operational documentation covering policy updates, container management, and troubleshooting.""",
        "deliverables": [
            {
                "title": "Automated Ansible Hardening Playbooks",
                "description": "Production-ready Ansible roles applying SELinux Enforcing, kernel sysctls, and auditd rules."
            },
            {
                "title": "Rootless Podman Quadlet Manifests",
                "description": "Fully declared systemd container units with user namespace mapping and isolated volume labeling (:z/:Z)."
            },
            {
                "title": "Private PKI & Certificate Lifecycle Pipeline",
                "description": "Internal CA automation with automated certificate issuance, rotation hooks, and secure tmpfs secret mounting."
            },
            {
                "title": "Compliance & Security Verification Suite",
                "description": "Automated test suite executing CIS benchmark checks and verifying SELinux Enforcing confinement."
            },
            {
                "title": "Systems Administration & Rollback Runbook",
                "description": "Clear operational documentation covering policy updates, container management, and troubleshooting."
            }
        ]
    },
    {
        "slug": "POXsvYUQ-autonomous-ai-and-agent-workflow-integration",
        "title": "Autonomous AI & Agent Workflow Integration",
        "description": """Generative AI and agent tools often fail in production because they are built on fragile, probabilistic scripts that hallucinate, break schemas, or loop indefinitely.

This service architects deterministic, self-healing, agentic workflows and tool integrations that execute real work—automating complex developer workflows, code migrations, infrastructure remediation, or data pipelines—with strict guardrails, zero hallucination tolerance, and robust auditing.

### Scope & Architecture Invariants
* **Deterministic Multi-Agent Orchestration**: Multi-agent pipelines with separated responsibilities (Architect, Adversarial Reviewer, Auditor, Coder) preventing runaway generation.
* **Model Context Protocol (MCP) Integration**: Custom Model Context Protocol servers and robust tool schemas ensuring type-safe tool execution.
* **Autonomous Self-Healing Pipelines**: Automated error capture, forensic reproduction, patch generation, and deterministic regression testing.
* **Enterprise Security & Isolation**: Sandboxed agent execution in SELinux-confined containers with credential proxying and network egress filtering.

### Tangible Engineering Deliverables
* **Production-Grade Agent Harness & Tool Definitions**: Modular agent runtime with custom Model Context Protocol (MCP) server implementations and strict JSON schema validation.
* **Self-Healing Test & Remediation Pipeline**: Automated error triage and reproduction test harnesses validating code and configuration patches before deployment.
* **Sandboxed Execution Container Environment**: SELinux-confined container runtime with network egress filtering and credential proxying.
* **Persistent Ledger & State Store**: Concurrency-safe project memory and state tracking integration ensuring resumable multi-turn agent tasks.
* **Operational Architecture Manual & Failure Runbooks**: Comprehensive systems documentation covering prompt boundaries, schema updates, and disaster recovery.""",
        "deliverables": [
            {
                "title": "Production-Grade Agent Harness & Tool Definitions",
                "description": "Modular agent runtime with custom Model Context Protocol (MCP) server implementations and strict JSON schema validation."
            },
            {
                "title": "Self-Healing Test & Remediation Pipeline",
                "description": "Automated error triage and reproduction test harnesses validating code and configuration patches before deployment."
            },
            {
                "title": "Sandboxed Execution Container Environment",
                "description": "SELinux-confined container runtime with network egress filtering and credential proxying."
            },
            {
                "title": "Persistent Ledger & State Store",
                "description": "Concurrency-safe project memory and state tracking integration ensuring resumable multi-turn agent tasks."
            },
            {
                "title": "Operational Architecture Manual & Failure Runbooks",
                "description": "Comprehensive systems documentation covering prompt boundaries, schema updates, and disaster recovery."
            }
        ]
    },
    {
        "slug": "7vW66W2v-sovereign-git-forge-and-cicd-runner-platform-deployment",
        "title": "Sovereign Git Forge & CI/CD Runner Platform Deployment",
        "description": """Eliminate escalating per-seat SaaS costs ($21–$99/user/month on GitHub Enterprise or GitLab SaaS), protect proprietary intellectual property from third-party AI training ingestion, and achieve total source code sovereignty.

We design, deploy, and harden a turnkey, self-hosted Git platform powered by Forgejo and containerized CI/CD build runners running on CentOS Stream 10. The resulting environment provides a frictionless GitHub/GitLab-compatible developer experience with enterprise-grade isolation, automated pipeline execution, and zero recurring software licensing fees.

### Architecture & Safety Invariants
* **Zero Per-Seat SaaS Tax**: Host unlimited developers, repositories, and CI/CD pipelines without recurring license charges.
* **Total Intellectual Property Privacy**: Keep proprietary algorithms, source code, and secrets strictly within your private network boundaries.
* **Lightweight & High-Performance**: Compiled Go engine using a fraction of the memory and compute required by monolithic GitLab or Java alternatives.
* **Hardened Security Posture**: Production deployment hardened with strict SELinux Enforcing policies, rootless Podman containers, and automated TLS.

### Tangible Engineering Deliverables
* **Production Forgejo Instance on CentOS Stream 10**: Declarative systemd Quadlet deployment with rootless Podman, tuned PostgreSQL backend, and Caddy TLS 1.3 reverse proxy.
* **Dedicated Act Runner Fleet**: Containerized CI/CD build runner cluster supporting standard GitHub Actions workflows with local build dependency caching.
* **Enterprise Identity & Branch Governance**: Corporate SSO/LDAP integration, strict branch protection rules, and mandatory GPG/SSH commit signature verification.
* **Automated Encrypted Backup Pipeline**: Daily coordinated backup scripts syncing PostgreSQL dumps, Git repos, and LFS objects to off-site S3 storage.
* **Platform Administration Runbook**: Step-by-step documentation for runner scaling, version upgrades, and verified disaster recovery restoration.""",
        "deliverables": [
            {
                "title": "Production Forgejo Instance on CentOS Stream 10",
                "description": "Declarative systemd Quadlet deployment with rootless Podman, tuned PostgreSQL backend, and Caddy TLS 1.3 reverse proxy."
            },
            {
                "title": "Dedicated Act Runner Fleet",
                "description": "Containerized CI/CD build runner cluster supporting standard GitHub Actions workflows with local build dependency caching."
            },
            {
                "title": "Enterprise Identity & Branch Governance",
                "description": "Corporate SSO/LDAP integration, strict branch protection rules, and mandatory GPG/SSH commit signature verification."
            },
            {
                "title": "Automated Encrypted Backup Pipeline",
                "description": "Daily coordinated backup scripts syncing PostgreSQL dumps, Git repos, and LFS objects to off-site S3 storage."
            },
            {
                "title": "Platform Administration Runbook",
                "description": "Step-by-step documentation for runner scaling, version upgrades, and verified disaster recovery restoration."
            }
        ]
    },
    {
        "slug": "QbN6svWo-high-availability-database-cluster-deployment-and-hardening",
        "title": "High-Availability Database Cluster Deployment & Hardening",
        "description": """Eliminate database single points of failure, prevent costly application outages during hardware failures or maintenance windows, and ensure verifiable zero data loss.

We architect, deploy, and benchmark high-availability database clusters powered by PostgreSQL (with Patroni, pgBouncer, and WAL-G) or MariaDB Galera synchronous multi-master clusters on hardened CentOS Stream 10. Every deployment includes sub-second automated failover, connection pooling, continuous streaming backups, and verified point-in-time recovery (PITR).

### Architecture & Safety Invariants
* **Zero-Downtime Maintenance**: Perform OS upgrades, security patches, and hardware replacements on individual nodes without application downtime.
* **Sub-Second Automated Failover**: Distributed consensus agents detect node or network failures and promote healthy replicas instantaneously without manual intervention.
* **Connection Pooling & Query Routing**: Decouple application connection spikes from backend database worker limits using high-performance connection pooling.
* **Verifiable Disaster Recovery**: Continuous transaction log streaming to S3-compatible object storage with automated point-in-time recovery drills.

### Tangible Engineering Deliverables
* **Multi-Node HA Synchronous Database Cluster**: Production 3-node PostgreSQL/Patroni or MariaDB Galera cluster on CentOS Stream 10 with Raft/etcd consensus and automated split-brain prevention.
* **Transaction-Level Connection Pooling Layer**: Dedicated pgBouncer or HAProxy deployment with intelligent read/write splitting and sub-second backend health isolation.
* **Continuous Streaming WAL & S3 Backup Pipeline**: Encrypted transaction log streaming (WAL-G/pgBackRest) with automated daily base snapshots and retention policies.
* **Verified Point-in-Time Recovery (PITR) Drill**: End-to-end recovery verification report demonstrating restoration to an exact minute and transaction ID.
* **Cluster Operations Runbook & Benchmark Report**: Stress-testing results (pgbench/sysbench), node replacement procedures, and administrative maintenance guides.""",
        "deliverables": [
            {
                "title": "Multi-Node HA Synchronous Database Cluster",
                "description": "Production 3-node PostgreSQL/Patroni or MariaDB Galera cluster on CentOS Stream 10 with Raft/etcd consensus and automated split-brain prevention."
            },
            {
                "title": "Transaction-Level Connection Pooling Layer",
                "description": "Dedicated pgBouncer or HAProxy deployment with intelligent read/write splitting and sub-second backend health isolation."
            },
            {
                "title": "Continuous Streaming WAL & S3 Backup Pipeline",
                "description": "Encrypted transaction log streaming (WAL-G/pgBackRest) with automated daily base snapshots and retention policies."
            },
            {
                "title": "Verified Point-in-Time Recovery (PITR) Drill",
                "description": "End-to-end recovery verification report demonstrating restoration to an exact minute and transaction ID."
            },
            {
                "title": "Cluster Operations Runbook & Benchmark Report",
                "description": "Stress-testing results (pgbench/sysbench), node replacement procedures, and administrative maintenance guides."
            }
        ]
    },
    {
        "slug": "QocPNgeg-zero-trust-remote-access-and-identity-aware-architecture",
        "title": "Zero-Trust Remote Access & Identity-Aware Architecture",
        "description": """Eliminate vulnerable, slow, and brittle perimeter VPN appliances (OpenVPN, Cisco AnyConnect, Pulse Secure), prevent ransomware lateral movement across internal networks, and establish continuous identity-aware access control.

We design and implement a modern, enterprise-grade Zero-Trust Architecture based on Identity-Aware Proxies (IAP), WireGuard peer-to-peer mesh networks, and mutual TLS (mTLS) micro-segmentation running on hardened CentOS Stream 10. Remote developers and internal staff securely access corporate applications through standard web browsers backed by enterprise Multi-Factor Authentication (MFA), without exposing a single open ingress VPN port to the public internet.

### Architecture & Safety Invariants
* **Eliminate Lateral Movement**: Zero Trust enforces least-privilege access per application, preventing a compromised laptop from scanning internal networks.
* **Frictionless Browser-Based Access**: Internal tools are accessible directly via web browsers authenticated via corporate SSO/MFA without clunky client software.
* **Stealth Public Perimeters**: Zero open public-facing VPN listener ports; all inbound connections are authenticated and authorized cryptographically before reaching services.
* **Micro-Segmented Workload Isolation**: Service-to-service traffic between servers and containers is strictly encrypted and verified via mTLS or WireGuard overlays.

### Tangible Engineering Deliverables
* **Identity-Aware Proxy (IAP) Gateway**: Caddy/Traefik reverse proxy deployment integrated with corporate OAuth2/OIDC (Google, Okta, Microsoft Entra ID) and cryptographic session token verification.
* **Kernel-Native WireGuard Mesh Overlay**: High-performance peer-to-peer WireGuard network connecting servers, cloud instances, and management bastions with automated key rotation.
* **Workload Mutual TLS (mTLS) Infrastructure**: Dedicated private Certificate Authority issuing client certificates for API services, database listeners, and admin interfaces.
* **Hardened Perimeter Firewall & SELinux Confinement**: Restrictive firewalld rules binding services to localhost and WireGuard interfaces under SELinux Enforcing posture.
* **Access Governance Runbook & Decommissioning Guide**: Step-by-step procedures for employee onboarding/offboarding, access audits, and legacy VPN retirement.""",
        "deliverables": [
            {
                "title": "Identity-Aware Proxy (IAP) Gateway",
                "description": "Caddy/Traefik reverse proxy deployment integrated with corporate OAuth2/OIDC and cryptographic session token verification."
            },
            {
                "title": "Kernel-Native WireGuard Mesh Overlay",
                "description": "High-performance peer-to-peer WireGuard network connecting servers, cloud instances, and management bastions with automated key rotation."
            },
            {
                "title": "Workload Mutual TLS (mTLS) Infrastructure",
                "description": "Dedicated private Certificate Authority issuing client certificates for API services, database listeners, and admin interfaces."
            },
            {
                "title": "Hardened Perimeter Firewall & SELinux Confinement",
                "description": "Restrictive firewalld rules binding services to localhost and WireGuard interfaces under SELinux Enforcing posture."
            },
            {
                "title": "Access Governance Runbook & Decommissioning Guide",
                "description": "Step-by-step procedures for employee onboarding/offboarding, access audits, and legacy VPN retirement."
            }
        ]
    },
    {
        "slug": "r6k2QLPl-production-observability-and-sre-telemetry-platform",
        "title": "Production Observability & SRE Telemetry Platform",
        "description": """Escape extortionate SaaS observability bills ($5,000–$20,000+/month on Datadog or New Relic), eliminate metric noise and unhelpful alert spam, and gain crystal-clear visibility into production health.

We architect and deploy a production-grade, sovereign telemetry stack powered by Prometheus, Grafana, and Alertmanager on CentOS Stream 10. We replace hundreds of noisy alerts with actionable Service Level Objectives (SLOs) focused on the Four Golden Signals (Latency, Traffic, Errors, and Saturation), with high-priority notifications routed directly to PagerDuty, Slack, or Telegram.

### Architecture & Safety Invariants
* **Zero Per-Host SaaS Penalties**: Ingest millions of metric samples per second on your own infrastructure without per-node or per-container licensing penalties.
* **Signal Over Noise**: Mathematically grounded multi-window SLO burn-rate alerts that fire only when user experience is genuinely compromised.
* **High-Performance Long-Term Storage**: TSDB chunk compression, retention tuning, and downsampling keeping historical telemetry accessible in milliseconds.
* **Unified Fleet Telemetry**: Complete visibility across physical bare-metal nodes, virtual hypervisors, container workloads, and network interfaces.

### Tangible Engineering Deliverables
* **Production Prometheus & Alertmanager Cluster**: Tuned Prometheus server on CentOS Stream 10 with Node Exporter, Process Exporter, and Blackbox synthetic probes.
* **Executive & Engineering Grafana Dashboards**: 3-tier dashboard suite (Executive Overview, Golden Signal SLOs, and Deep Debugging) visualizing p50/p95/p99 latency, throughput, and saturation.
* **Structured Journald Logging Architecture**: Hardened systemd-journald configuration with JSON structured logging, rate limiting, and centralized log forwarding.
* **Multi-Window SLO Burn Rate Alert Routing**: PagerDuty, Slack, or Telegram notification rules with alert deduplication, grouping, and noise suppression.
* **SRE Telemetry Runbook & On-Call Playbook**: Documentation detailing dashboard metrics, query templates, alert escalation policies, and threshold adjustments.""",
        "deliverables": [
            {
                "title": "Production Prometheus & Alertmanager Cluster",
                "description": "Tuned Prometheus server on CentOS Stream 10 with Node Exporter, Process Exporter, and Blackbox synthetic probes."
            },
            {
                "title": "Executive & Engineering Grafana Dashboards",
                "description": "3-tier dashboard suite visualizing p50/p95/p99 latency distributions, request rates, error ratios, and hardware saturation."
            },
            {
                "title": "Structured Journald Logging Architecture",
                "description": "Hardened systemd-journald configuration with JSON structured logging, rate limiting, and centralized log forwarding."
            },
            {
                "title": "Multi-Window SLO Burn Rate Alert Routing",
                "description": "PagerDuty, Slack, or Telegram notification rules with alert deduplication, grouping, and noise suppression."
            },
            {
                "title": "SRE Telemetry Runbook & On-Call Playbook",
                "description": "Documentation detailing dashboard metrics, query templates, alert escalation policies, and threshold adjustments."
            }
        ]
    },
    {
        "slug": "vRLNmF6g-sovereign-enterprise-mail-server-and-exu-suite-deployment",
        "title": "Sovereign Enterprise Mail Server & exu Suite Deployment",
        "description": """Escape recurring per-user SaaS license fees ($6–$30/user/month on Microsoft 365 or Google Workspace), retain absolute data sovereignty over executive correspondence, and eliminate email deliverability failures.

We deploy and harden a sovereign, high-deliverability enterprise mail infrastructure powered by EVALinux exu Suite, Exim, Dovecot, and Caddy on CentOS Stream 10. Built with a statically compiled Crystal daemon and CLI, exu provides an intuitive Single-Page Application (SPA) web control plane protected by client-certificate mTLS authentication, alongside native command-line administration (eum), automated 2048-bit DKIM key generation, and copy-paste ready DNS records for a guaranteed 10/10 deliverability score.

### Architecture & Safety Invariants
* **Zero Per-Seat SaaS Taxes**: Host unlimited domains, mailboxes, and aliases on your private server infrastructure without recurring per-inbox fees.
* **100% Data Privacy & Legal Sovereignty**: Retain full ownership of corporate email archives, protected from automated cloud scanning and foreign legal jurisdiction.
* **Guaranteed 10/10 Deliverability**: Perfect inbox placement backed by automated RSA-2048 DKIM signing, strict SPF alignment, DMARC enforcement, and verified rDNS/PTR configuration.
* **Bank-Grade Security**: Decoupled transport mTLS client certificate authentication with encrypted HMAC-SHA256 session cookies and modular MTA drop-ins (zero .rpmnew churn).

### Tangible Engineering Deliverables
* **Turnkey exu Virtual Mail Platform**: Statically compiled exu daemon, eum CLI utility, Exim MTA, and Dovecot IMAP/POP3 installed on CentOS Stream 10 with clean FHS 3.0 configuration hierarchy.
* **SPA Web Management Dashboard & mTLS Client PKI**: Responsive administrative web console with client-certificate mTLS authentication and administrative certificate generation playbooks.
* **Cryptographic DNS & 10/10 Deliverability Suite**: Automated RSA-2048 DKIM key generation, verified SPF/DMARC record templates, and mail-tester verification achieving a 10/10 deliverability score.
* **Virtual Domains & Multi-Recipient Routing Engine**: Multi-domain configuration, automated default alias templates, and client autodiscover endpoints for Thunderbird and Outlook.
* **Mail Server Operations Runbook & Backup Pipeline**: Daily mailbox snapshot scripts with retention policies and step-by-step CLI administration documentation.""",
        "deliverables": [
            {
                "title": "Turnkey exu Virtual Mail Platform",
                "description": "Statically compiled exu daemon, eum CLI utility, Exim MTA, and Dovecot IMAP/POP3 installed on CentOS Stream 10 with clean FHS 3.0 hierarchy."
            },
            {
                "title": "SPA Web Management Dashboard & mTLS Client PKI",
                "description": "Responsive administrative web console with client-certificate mTLS authentication and administrative certificate generation playbooks."
            },
            {
                "title": "Cryptographic DNS & 10/10 Deliverability Suite",
                "description": "Automated RSA-2048 DKIM key generation, verified SPF/DMARC templates, and mail-tester verification achieving 10/10 score."
            },
            {
                "title": "Virtual Domains & Multi-Recipient Routing Engine",
                "description": "Multi-domain configuration, automated default alias templates, and client autodiscover endpoints for Thunderbird and Outlook."
            },
            {
                "title": "Mail Server Operations Runbook & Backup Pipeline",
                "description": "Daily mailbox snapshot scripts with retention policies and step-by-step CLI administration documentation."
            }
        ]
    },
    {
        "slug": "2sXQBYAB-enterprise-rpm-packaging-gpg-signing-and-automated-dnf-repositories",
        "title": "Enterprise RPM Packaging, GPG Signing & Automated DNF Repositories",
        "description": """Eliminate chaotic manual software installations, unverified binaries, and dependency hell across your Linux fleet.

We engineer institutional-grade RPM packaging pipelines, automated cryptographic GPG package signing, and high-availability DNF/YUM repository distribution architectures. Whether you need to distribute proprietary in-house applications, custom-patched open-source utilities, or complex polyglot runtimes, we transform your software distribution into reproducible, auditable, and immutable RPM artifacts seamlessly consumable by native dnf and yum package managers.

### Architecture & Safety Invariants
* **Tamper-Proof Cryptographic Verification**: Every built RPM package and repository metadata catalog is signed with dedicated 4096-bit RSA or Ed25519 GPG keys, guaranteeing cryptographic origin and file integrity before installation.
* **Isolated Reproducible Sandboxes**: Clean chroot build execution via Mock and Koji build systems prevents environmental pollution, undocumented build-time dependencies, and hidden host system leaks.
* **Native OS Lifecycle Management**: Clean integration with systemd unit files, SELinux policy contexts, user/group lifecycle scripts, and atomic rollback workflows.
* **High-Speed Mirrored Distribution**: Low-latency repository distribution via hardened Nginx or Caddy servers with automated delta-RPM generation and multi-node rsync replication.

### Tangible Engineering Deliverables
* **Production-Grade RPM Spec File Suite**: Standards-compliant RPM spec files adhering to Fedora/Red Hat packaging guidelines with FHS 3.0 compliance and declarative systemd scriptlets.
* **Clean Chroot Build Pipeline (Mock & Koji)**: Automated Mock build configurations and CI/CD pipelines (GitLab CI/GitHub Actions) with rpmlint static analysis.
* **Cryptographic GPG Signing Architecture**: Dedicated 4096-bit RPM signing GPG keys, automated rpmsign CI integration, and branded -release.rpm bootstrap packages.
* **High-Availability DNF/YUM Repository Infrastructure**: createrepo_c metadata automation with repomd XML signing, gzip/xz compression, and hardened Caddy/Nginx web distribution.
* **Automated Multi-Region Mirror Sync & Admin Runbook**: Hardened rsync-over-SSH mirroring with atomic symlink directory swapping and operational maintenance runbooks.""",
        "deliverables": [
            {
                "title": "Production-Grade RPM Spec File Suite",
                "description": "Standards-compliant RPM spec files adhering to Fedora/Red Hat packaging guidelines with FHS 3.0 compliance and declarative systemd scriptlets."
            },
            {
                "title": "Clean Chroot Build Pipeline (Mock & Koji)",
                "description": "Automated Mock build configurations and CI/CD pipelines with rpmlint static analysis and multi-arch support."
            },
            {
                "title": "Cryptographic GPG Signing Architecture",
                "description": "Dedicated 4096-bit RPM signing GPG keys, automated rpmsign CI integration, and branded -release.rpm bootstrap packages."
            },
            {
                "title": "High-Availability DNF/YUM Repository Infrastructure",
                "description": "createrepo_c metadata automation with repomd XML signing, gzip/xz compression, and hardened Caddy/Nginx web distribution."
            },
            {
                "title": "Automated Multi-Region Mirror Sync & Admin Runbook",
                "description": "Hardened rsync-over-SSH mirroring with atomic symlink directory swapping and operational maintenance runbooks."
            }
        ]
    },
    {
        "slug": "ALrNLqlg-enterprise-free-ipa-ha-and-centralized-pkica-infrastructure",
        "title": "Enterprise FreeIPA HA & Centralized PKI/CA Infrastructure",
        "description": """Fragmented user accounts, scattered SSH keys, unmanaged sudo privileges, and expired TLS certificates represent the largest operational security liabilities in modern infrastructure.

We deploy a production-hardened, multi-master High-Availability (HA) FreeIPA/Red Hat Identity Management (IdM) domain combined with a multi-tier Public Key Infrastructure (PKI). This unified sovereign architecture delivers centralized identity management, Kerberos Single Sign-On (SSO), Host-Based Access Control (HBAC), automated host certificate issuance, and centralized sudo governance across your entire Linux server fleet.

### Architecture & Safety Invariants
* **Zero Identity Fragmentation**: Single authoritative directory for user credentials, SSH public keys, groups, and netgroups across all hybrid cloud and bare-metal nodes.
* **Granular Host & Command Governance**: Fine-grained Host-Based Access Control (HBAC) and centralized sudo rule evaluation enforced natively by System Security Services Daemon (SSSD).
* **Multi-Master Replication & Zero Downtime**: Active-active directory topologies with multi-master LDAP and Kerberos replication, automated conflict resolution, and integrated DNS round-robin failover.
* **Automated Certificate Lifecycle**: Integrated Dogtag Certificate System with automated host/service TLS certificate enrollment and renewal via certmonger and ACME endpoints.

### Tangible Engineering Deliverables
* **Multi-Master High-Availability FreeIPA Domain**: Production 2- or 3-node HA FreeIPA topology with active-active LDAP replication, Kerberos KDC synchronization, and integrated DNS round-robin.
* **Centralized Dogtag PKI & Sub-CA Hierarchy**: Complete enterprise Certificate Authority design with custom certificate profiles, automated CRL publication, and OCSP responders.
* **Automated Client Enrollment Ansible Playbooks**: Idempotent Ansible playbooks (ansible.posix and freeipa collections) for fleet-wide SSSD client onboarding and credential caching.
* **Role-Based Access Control (RBAC), HBAC & Sudo Catalog**: Structured user group hierarchy, host-based access rules, and centralized sudo commands eliminating unmanaged /etc/sudoers drift.
* **Certmonger Auto-Renewal & Disaster Recovery Runbook**: Automated zero-touch host certificate renewal scripts and disaster recovery backup/restoration procedures.""",
        "deliverables": [
            {
                "title": "Multi-Master High-Availability FreeIPA Domain",
                "description": "Production 2- or 3-node HA FreeIPA topology with active-active LDAP replication, Kerberos KDC synchronization, and integrated DNS round-robin."
            },
            {
                "title": "Centralized Dogtag PKI & Sub-CA Hierarchy",
                "description": "Complete enterprise Certificate Authority design with custom certificate profiles, automated CRL publication, and OCSP responders."
            },
            {
                "title": "Automated Client Enrollment Ansible Playbooks",
                "description": "Idempotent Ansible playbooks for fleet-wide SSSD client onboarding, credential caching, and failover domain priority."
            },
            {
                "title": "Role-Based Access Control, HBAC & Sudo Catalog",
                "description": "Structured user group hierarchy, host-based access rules, and centralized sudo commands eliminating unmanaged /etc/sudoers drift."
            },
            {
                "title": "Certmonger Auto-Renewal & Disaster Recovery Runbook",
                "description": "Automated zero-touch host certificate renewal scripts and disaster recovery backup/restoration procedures."
            }
        ]
    },
    {
        "slug": "Ec6sEAUW-high-availability-ingress-and-hardened-reverse-proxies-ha-proxy-and-caddy",
        "title": "High-Availability Ingress & Hardened Reverse Proxies: HAProxy & Caddy",
        "description": """Ingress bottlenecks, ungraceful configuration reloads, single-point-of-failure load balancers, and flawed TLS setups degrade application performance and expose critical backend services to public exploitation.

We design and deploy high-throughput, resilient ingress gateways utilizing synchronized HAProxy and hardened Caddy reverse proxies. Backed by Keepalived Virtual Router Redundancy Protocol (VRRP) for sub-second IP failover, our edge architectures feature automated Let's Encrypt/ZeroSSL TLS certificate lifecycles, intelligent DDoS mitigation rate limiting, dynamic backend health probing, and hitless graceful configuration reloads.

### Architecture & Safety Invariants
* **Sub-Second Failover & High Availability**: Redundant gateway pairs sharing Virtual IP (VIP) addresses via Keepalived ensure that host crashes or network drops trigger transparent client failover.
* **Peak Layer-4 & Layer-7 Performance**: HAProxy handles millions of concurrent TCP/HTTP connections with sub-millisecond dispatch latencies and micro-architectural CPU affinity tuning.
* **Automated Modern Cryptography**: Caddy provides out-of-the-box, zero-maintenance automated TLS 1.3 certificates, HTTP/3 (QUIC) performance, and modern cipher suite negotiation.
* **Hitless Maintenance**: Zero-packet-drop runtime state synchronization and seamless reload mechanics ensure continuous uptime during configuration adjustments and patching.

### Tangible Engineering Deliverables
* **Redundant Keepalived VRRP Gateway Pair**: Twin edge gateway nodes with Virtual IP (VIP) sharing, automated track scripts, and validated sub-second failover under node reboot simulations.
* **Production HAProxy Layer-4/7 Routing Engine**: High-throughput HAProxy deployment with stick-tables for real-time rate limiting, DDoS mitigation, and dynamic health-check monitors.
* **Hardened Caddy Edge Proxy with Auto-PKI**: Automated TLS 1.3 certificate termination (Let's Encrypt/ZeroSSL), HTTP/3 (QUIC) transport enablement, and mTLS security routes.
* **Prometheus Metrics & Structured Journald Logging**: Native Prometheus exporters tracking connection rates, error codes (4xx/5xx), and backend latencies with journald structured routing.
* **High-Availability Ingress Runbook & Chaos Drill**: Complete administrative documentation detailing VIP management, certificate rotation, and chaos test verification.""",
        "deliverables": [
            {
                "title": "Redundant Keepalived VRRP Gateway Pair",
                "description": "Twin edge gateway nodes with Virtual IP (VIP) sharing, automated track scripts, and validated sub-second failover."
            },
            {
                "title": "Production HAProxy Layer-4/7 Routing Engine",
                "description": "High-throughput HAProxy deployment with stick-tables for real-time rate limiting, DDoS mitigation, and dynamic health-check monitors."
            },
            {
                "title": "Hardened Caddy Edge Proxy with Auto-PKI",
                "description": "Automated TLS 1.3 certificate termination, HTTP/3 (QUIC) transport enablement, and mTLS security routes."
            },
            {
                "title": "Prometheus Metrics & Structured Journald Logging",
                "description": "Native Prometheus exporters tracking connection rates, error codes (4xx/5xx), and backend latencies with journald structured routing."
            },
            {
                "title": "High-Availability Ingress Runbook & Chaos Drill",
                "description": "Complete administrative documentation detailing VIP management, certificate rotation, and chaos test verification."
            }
        ]
    },
    {
        "slug": "NNM66Akb-custom-linux-distribution-and-immutable-os-engineering-mkosi-and-uki",
        "title": "Custom Linux Distribution & Immutable OS Engineering: mkosi & UKI",
        "description": """Traditional mutable operating systems suffer from configuration drift, silent package corruption, unauthorized tampering, and slow, non-deterministic recovery workflows.

We architect and build tailored, reproducible, and cryptographically verified Linux operating system distributions and appliances from source or upstream RPM repositories. Powered by modern mkosi, Unified Kernel Images (UKIs), systemd-repart, and dm-verity, our immutable operating system images boot directly into read-only, cryptographically authenticated environments with hardware-backed TPM2 Secure Boot sealing, guaranteeing total platform integrity from bare-metal firmware to application runtimes.

### Architecture & Safety Invariants
* **Zero Configuration Drift**: The root filesystem is strictly read-only and sealed with dm-verity hashes, ensuring that every deployment across edge, virtualization, or bare metal is mathematically identical.
* **Tamper-Proof Boot Chain**: Unified Kernel Images (combining Linux kernel, initrd, and kernel cmdline into a single PE binary) signed with private SecureBoot keys and sealed to TPM2 PCR registers.
* **Atomic A/B Upgrades**: Dual-bank partition layouts orchestrated by systemd-sysupdate and systemd-repart provide instantaneous, fail-safe updates with automated fallback upon boot failure.
* **Modular System Extensions**: Granular customization and zero-reboot runtime extension delivery via signed systemd-sysext and systemd-confext images.

### Tangible Engineering Deliverables
* **Declarative mkosi Build Pipeline**: Comprehensive, version-controlled mkosi recipes generating reproducible raw disk images, QCOW2 virtual machine appliances, and ISO boot media.
* **Unified Kernel Image (UKI) & SecureBoot Signing**: Signed UKI binaries bundling kernel, initrd, and cmdline with private SecureBoot key hierarchy and TPM2 PCR measurement sealing.
* **Immutable dm-verity Root & Repart Scheme**: Declarative systemd-repart partition manifests with dm-verity read-only root integrity verification and LUKS2 data encryption.
* **Atomic systemd-sysupdate Distribution Server**: Native A/B update infrastructure for differential, bandwidth-efficient OS updates with automated rollback gates.
* **OS Engineering Runbook & QEMU Validation Suite**: Automated local QEMU/KVM test fixtures validating SecureBoot, dm-verity verification, and sysupdate transitions.""",
        "deliverables": [
            {
                "title": "Declarative mkosi Build Pipeline",
                "description": "Version-controlled mkosi recipes generating reproducible raw disk images, QCOW2 virtual machine appliances, and ISO boot media."
            },
            {
                "title": "Unified Kernel Image (UKI) & SecureBoot Signing",
                "description": "Signed UKI binaries bundling kernel, initrd, and cmdline with private SecureBoot key hierarchy and TPM2 PCR measurement sealing."
            },
            {
                "title": "Immutable dm-verity Root & Repart Scheme",
                "description": "Declarative systemd-repart partition manifests with dm-verity read-only root integrity verification and LUKS2 data encryption."
            },
            {
                "title": "Atomic systemd-sysupdate Distribution Server",
                "description": "Native A/B update infrastructure for differential, bandwidth-efficient OS updates with automated rollback gates."
            },
            {
                "title": "OS Engineering Runbook & QEMU Validation Suite",
                "description": "Automated local QEMU/KVM test fixtures validating SecureBoot, dm-verity verification, and sysupdate transitions."
            }
        ]
    },
    {
        "slug": "mrP3E36W-core-sovereign-network-services-bind9-dnssec-kea-dhcp-and-chrony-ntp",
        "title": "Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP",
        "description": """Flawed DNS resolution, fragile DHCP single points of failure, and unsynchronized system clocks cascade into catastrophic outages, broken TLS handshakes, distributed database split-brains, and invalid audit logs.

We engineer sovereign, enterprise-grade core network infrastructure built on the gold standards of Internet engineering: authoritative and recursive BIND 9 with automated DNSSEC signing, high-throughput Kea DHCP with active-active High-Availability database clustering, and sub-millisecond precision Chrony NTP time synchronization. This triad provides the rock-solid, resilient foundation required for modern datacenter, campus, and hybrid cloud operations.

### Architecture & Safety Invariants
* **Cryptographic DNS Integrity**: BIND9 with automated DNSSEC key management (inline signing, KASP policies) protects internal and public zones against DNS cache poisoning and spoofing.
* **Resilient Active-Active DHCP**: Kea DHCP with PostgreSQL HA backends and native High-Availability hooks eliminates lease contention and provides instant failover without lease loss.
* **Nanosecond-Scale Clock Synchronization**: Chrony NTP synchronized against Stratum-1 hardware/PTP or atomic sources prevents Kerberos ticket failures and Raft consensus timeouts.
* **Hardened Operating Posture**: Strict SELinux enforcement, systemd sandboxing (ProtectSystem=strict, NoNewPrivileges=yes), and minimal network attack surfaces.

### Tangible Engineering Deliverables
* **Authoritative & Recursive BIND 9 DNS with DNSSEC**: Split-horizon BIND 9 cluster with automated DNSSEC inline signing (KASP policies), Response Rate Limiting (RRL), and DoT upstream caching.
* **High-Availability Kea DHCP Cluster**: ISC Kea DHCPv4/DHCPv6 servers with active-active PostgreSQL HA backend, sub-second lease synchronization, and TSIG Dynamic DNS (DDNS) integration.
* **Precision Chrony NTP Infrastructure**: Redundant Chrony NTP servers calibrated against curated Stratum-1 sources with kernel-level PPS discipline and frequency drift tracking.
* **Prometheus Observability Exporters**: Native Prometheus monitoring for BIND9 and Chrony tracking query volumes, cache hit ratios, lease pools, and clock offset.
* **Core Network Operations Runbook & Recovery Drill**: Step-by-step documentation for zone reconstitution, manual DNSSEC key rollovers, and database recovery.""",
        "deliverables": [
            {
                "title": "Authoritative & Recursive BIND 9 DNS with DNSSEC",
                "description": "Split-horizon BIND 9 cluster with automated DNSSEC inline signing (KASP policies), Response Rate Limiting (RRL), and DoT upstream caching."
            },
            {
                "title": "High-Availability Kea DHCP Cluster",
                "description": "ISC Kea DHCPv4/DHCPv6 servers with active-active PostgreSQL HA backend, sub-second lease synchronization, and TSIG Dynamic DNS (DDNS) integration."
            },
            {
                "title": "Precision Chrony NTP Infrastructure",
                "description": "Redundant Chrony NTP servers calibrated against curated Stratum-1 sources with kernel-level PPS discipline and frequency drift tracking."
            },
            {
                "title": "Prometheus Observability Exporters",
                "description": "Native Prometheus monitoring for BIND9 and Chrony tracking query volumes, cache hit ratios, lease pools, and clock offset."
            },
            {
                "title": "Core Network Operations Runbook & Recovery Drill",
                "description": "Step-by-step documentation for zone reconstitution, manual DNSSEC key rollovers, and database recovery."
            }
        ]
    }
]

def main():
    print("=== Updating Remaining 12 Specialist Services on Contra ===")
    print(f"Total services to process: {len(SPECIALIST_SERVICES)}")
    
    success_count = 0
    for idx, s in enumerate(SPECIALIST_SERVICES, 1):
        slug = s["slug"]
        title = s["title"]
        print(f"\n[{idx}/12] Processing: {title} ({slug})")
        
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
        success_count += 1
        time.sleep(0.5)

    print(f"\n[✓] All {success_count}/12 Specialist Services updated live with structured deliverables and hardened copy!")

if __name__ == "__main__":
    main()
