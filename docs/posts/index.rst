=====================================================================
Contra Community Forensic Engineering Posts: Content & Dispatch Index
=====================================================================

:Author: René Bon Ćirić (Rénich)
:Strategy: Daily Forensic Reality Checks (Problem-Aware Conversion Funnel)
:Cadence: 8 Hourly Dispatches/Day during Business Hours (09:00–17:00 CST)

This directory serves as the version-controlled repository for high-impact, problem-aware engineering teardowns published to the Contra Community feed.

Each post targets a critical, often unrecognized architectural vulnerability in client infrastructure, details the underlying systems failure mode, outlines the correct engineering invariant, and routes prospects directly to a fixed-scope productized sprint on Contra.

Forensic Post Catalog
=====================

#. `Post 01: The Single HAProxy Illusion: Why Your Load Balancer Isn't Actually High Availability <post-01-haproxy-single-point-of-failure.rst>`_
   
   * *Target Service*: High-Availability Ingress & Hardened Reverse Proxies (HAProxy & Caddy)
   * *Problem Domain*: Layer-3/4 single points of failure, Keepalived VRRP, stick-table state replication.
   * *Attached Banner*: ``assets/banners/service-ha-proxy.jpg``

#. `Post 02: Why Your Multi-Tenant MariaDB Has a Load Average of 100: The Missing Tenant Index Disaster <post-02-database-load-average-indexing.rst>`_
   
   * *Target Service*: High-Availability Database Cluster Deployment & Hardening
   * *Problem Domain*: Database I/O thrashing, missing multi-tenant indexes, silent type-casting join invalidation, MyISAM table locks.
   * *Attached Banner*: ``assets/banners/service-ha-db.jpg``

#. `Post 03: The $3,000/Month Zombie Cloud Storage Drain You Don't Know You're Paying For <post-03-zombie-cloud-storage-finops.rst>`_
   
   * *Target Service*: Cloud FinOps & Infrastructure Cost Optimization Sprint
   * *Problem Domain*: Orphaned persistent SSDs, un-expiring snapshot trees, cross-zone NAT egress fees, empirical p99 rightsizing.
   * *Attached Banner*: ``assets/banners/service-cloud-finops.jpg``

#. `Post 04: Why Public CAs Fail in Private Infrastructure: Building Your Own Enterprise Root & Sub-CA <post-04-private-root-ca-sub-ca-pki.rst>`_
   
   * *Target Service*: Enterprise FreeIPA HA & Centralized PKI/CA Infrastructure
   * *Problem Domain*: Expired internal TLS certificate outages, self-signed curl -k security holes, Dogtag PKI, certmonger auto-renewal.
   * *Attached Banner*: ``assets/banners/service-freeipa-pki.jpg``

#. `Post 05: Why Mutable Linux is an Operational Liability: Building Custom Immutable OS Images with mkosi & UKI <post-05-custom-linux-distros-mkosi-uki.rst>`_
   
   * *Target Service*: Custom Linux Distribution & Immutable OS Engineering (mkosi & UKI)
   * *Problem Domain*: OS configuration drift, slow disaster recovery, Unified Kernel Images (UKI), dm-verity read-only sealing, systemd-sysupdate.
   * *Attached Banner*: ``assets/banners/service-custom-os.jpg``

#. `Post 06: Who Has SSH Access to Your Production Fleet Right Now? The Danger of Scattered Keys <post-06-ssh-sprawl-freeipa-identity.rst>`_
   
   * *Target Service*: Enterprise FreeIPA HA & Centralized PKI/CA Infrastructure
   * *Problem Domain*: Fragmented /etc/passwd accounts, scattered authorized_keys, unmanaged sudo drift, instant fleet-wide revocation with SSSD/FreeIPA.
   * *Attached Banner*: ``assets/banners/service-freeipa-pki.jpg``

#. `Post 07: Why You Probably Don't Need Kubernetes: The Power of Rootless Podman & Systemd Quadlets <post-07-kubernetes-overkill-podman-quadlets.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Kubernetes control plane overhead for small fleets, privileged Docker daemon risks, systemd Quadlet container supervision.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``

#. `Post 08: Your Corporate VPN is an Open Invitation for Ransomware Lateral Movement <post-08-perimeter-vpn-ransomware-zero-trust.rst>`_
   
   * *Target Service*: Zero-Trust Remote Access & Identity-Aware Architecture
   * *Problem Domain*: Perimeter VPN appliances, lateral network movement from infected laptops, Identity-Aware Proxies (IAP), WireGuard micro-segmentation.
   * *Attached Banner*: ``assets/banners/service-zero-trust.jpg``

#. `Post 09: Broadcom License Shock: Why VMware Migrations Don't Have to Be High-Risk <post-09-vmware-broadcom-kvm-rescue.rst>`_
   
   * *Target Service*: VMware Virtualization Rescue: Sovereign KVM & Ceph Migration
   * *Problem Domain*: Broadcom license price hikes, non-destructive wave migrations, VirtIO driver parity, standard KVM/QEMU and Ceph.
   * *Attached Banner*: ``assets/banners/service-vmware-rescue.jpg``

#. `Post 10: Alert Fatigue Kills SREs: The 4 Golden Signals vs 300 Noisy Slack Pings <post-10-alert-fatigue-golden-signals.rst>`_
   
   * *Target Service*: Production Observability & SRE Telemetry Platform
   * *Problem Domain*: Alert fatigue, Slack alert noise, Multi-Window SLO burn rates, Four Golden Signals (Latency, Traffic, Errors, Saturation).
   * *Attached Banner*: ``assets/banners/service-observability.jpg``

#. `Post 11: Why Clocks Drift and Break Your Distributed Database: The Chrony Stratum-1 Fix <post-11-clock-drift-distributed-databases.rst>`_
   
   * *Target Service*: Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP
   * *Problem Domain*: Virtualization clock skew, Raft consensus split-brains, Kerberos ticket timeouts, Chrony Stratum-1 PPS discipline.
   * *Attached Banner*: ``assets/banners/service-core-network.jpg``

#. `Post 12: The Hidden Vulnerability in Your DNS: Why Split-Horizon BIND9 & DNSSEC Are Mandatory <post-12-dns-spoofing-bind9-dnssec.rst>`_
   
   * *Target Service*: Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP
   * *Problem Domain*: DNS cache poisoning, split-horizon view isolation, automated DNSSEC inline KASP signing, TSIG dynamic updates.
   * *Attached Banner*: ``assets/banners/service-core-network.jpg``

#. `Post 13: Email Deliverability Hell: How to Achieve a 10/10 Score Without SaaS Extortion <post-13-email-deliverability-exu-suite.rst>`_
   
   * *Target Service*: Sovereign Enterprise Mail Server & exu Suite Deployment
   * *Problem Domain*: SaaS email taxes ($30/user/mo), automated RSA-2048 DKIM signing, DMARC/SPF compliance, exu Suite (Crystal), mTLS SPA.
   * *Attached Banner*: ``assets/banners/service-exu-mail.jpg``

#. `Post 14: The Danger of Running Docker as Root on Production Bare Metal <post-14-docker-root-daemon-vulnerability.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Root Docker daemon socket security liabilities, container breakout risks, rootless Podman user namespaces, SELinux :z/:Z.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``

#. `Post 15: The Chaos of Manual Software Installs: Enterprise RPM Packaging & GPG Signing <post-15-manual-installs-rpm-dnf-repos.rst>`_
   
   * *Target Service*: Enterprise RPM Packaging, GPG Signing & Automated DNF Repositories
   * *Problem Domain*: Manual binary deployment chaos, missing dependency tracking, clean-room Mock chroots, 4096-bit GPG signing, createrepo_c.
   * *Attached Banner*: ``assets/banners/service-rpm-dnf.jpg``

#. `Post 16: Why Most "AI Agents" Fail in Production: Probabilistic Scripts vs Deterministic Harnesses <post-16-ai-agents-deterministic-mcp-harness.rst>`_
   
   * *Target Service*: Autonomous AI & Agent Workflow Integration
   * *Problem Domain*: Fragile LLM wrappers, hallucinated tool calls, Model Context Protocol (MCP) schemas, role-separated multi-agent pipelines.
   * *Attached Banner*: ``assets/banners/service-ai-agent.jpg``

#. `Post 17: The Ceph Rebalance Death Spiral: Why Unsegregated Networks Freeze Production Cloud Hypervisors <post-17-ceph-storage-rebalance-death-spiral.rst>`_
   
   * *Target Service*: VMware Virtualization Rescue: Sovereign KVM & Ceph Migration
   * *Problem Domain*: Shared storage network congestion, OSD heartbeat timeout cascading failures, Jumbo Frames MTU 9000, recovery QoS limits.
   * *Attached Banner*: ``assets/banners/service-vmware-rescue.jpg``

#. `Post 18: The Docker Firewall Trap: Why Your Container Ports Are Silently Exposed to the World <post-18-docker-firewall-bypass-iptables.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Kernel iptables PREROUTING NAT bypass, unintended 0.0.0.0/0 exposure, loopback bindings, rootless Podman Quadlets.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``

#. `Post 19: PostgreSQL Autovacuum Starvation: The Countdown to Emergency Transaction Wraparound <post-19-postgresql-autovacuum-wraparound-crisis.rst>`_
   
   * *Target Service*: High-Availability Database Cluster Deployment & Hardening
   * *Problem Domain*: MVCC dead tuple bloat, vacuum cost limit throttling, 32-bit TXID wraparound threshold, emergency read-only lockout.
   * *Attached Banner*: ``assets/banners/service-ha-db.jpg``

#. `Post 20: Why Your KVM Database VM Stutters: The Hidden Cost of Cross-NUMA Memory Access <post-20-libvirt-kvm-numa-node-latency.rst>`_
   
   * *Target Service*: VMware Virtualization Rescue: Sovereign KVM & Ceph Migration
   * *Problem Domain*: Multi-socket interconnect bus latency, unaligned vCPU scheduler migrations, Libvirt NUMA cell definitions, static hugepages.
   * *Attached Banner*: ``assets/banners/service-vmware-rescue.jpg``

#. `Post 21: Why Legacy ISC DHCP Breaks in Modern Bare-Metal: Migrating to Kea with PostgreSQL HA <post-21-kea-dhcp-high-availability-failover.rst>`_
   
   * *Target Service*: Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP
   * *Problem Domain*: End-of-life isc-dhcpd, flat file lease locking during boot storms, OMAPI split-brain partitions, Kea PostgreSQL storage.
   * *Attached Banner*: ``assets/banners/service-core-network.jpg``

#. `Post 22: The 1450 MTU Black Hole: Why Cloud Overlay Networks Silently Drop Encrypted Packets <post-22-openstack-neutron-vxlan-mtu-clamping.rst>`_
   
   * *Target Service*: Infrastructure & Cloud Architecture Audit
   * *Problem Domain*: VXLAN/Geneve tunnel encapsulation overhead, DF bit drop, Path MTU Discovery ICMP filtering, TCP MSS clamping.
   * *Attached Banner*: ``assets/banners/service-core-network.jpg``

#. `Post 23: The Danger of SaaS Git Dependency: Building an Air-Gapped Sovereign Developer Forge <post-23-sovereign-git-forge-developer-resilience.rst>`_
   
   * *Target Service*: Sovereign Git Forge & CI/CD Runner Platform Deployment
   * *Problem Domain*: SaaS outage blast radius, supply chain lock-in, proprietary IP compliance, lightweight Forgejo/Gitea air-gapped runners.
   * *Attached Banner*: ``assets/banners/service-git-forge.jpg``

#. `Post 24: Disabling SELinux for Containers is an Engineering Failure: How to Do It Right <post-24-selinux-type-enforcement-rootless-containers.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Container breakout to host root, Multi-Category Security (MCS) labels, volume bind mount :z/:Z flags, rootless Podman.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``

#. `Post 25: Why Site-to-Site IPsec Tunnels Flap: Migrating to Kernel-Native WireGuard Mesh <post-25-wireguard-site-to-site-kernel-routing.rst>`_
   
   * *Target Service*: Zero-Trust Remote Access & Identity-Aware Architecture
   * *Problem Domain*: IKE phase 1/2 negotiation renegotiation timeouts, stateful firewall tracking drops, in-kernel stateless WireGuard.
   * *Attached Banner*: ``assets/banners/service-zero-trust.jpg``

#. `Post 26: Why the Linux OOM Killer Nukes Your Database First: cgroups v2 & Memory Protection <post-26-systemd-cgroupsv2-oom-killer-memory-leaks.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Kernel oom_score heuristics targeting high-RSS databases, systemd cgroups v2 MemoryMin/MemoryLow protection, oom_score_adj.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``

#. `Post 27: The Dynamic Routing Trap: Why Static Default Gateways Fail in Multi-Rack Datacenters <post-27-bgp-evpn-bare-metal-sdn-bird.rst>`_
   
   * *Target Service*: Core Sovereign Network Services: BIND9 DNSSEC, Kea DHCP & Chrony NTP
   * *Problem Domain*: Static gateway black holes, multi-rack Layer-2 Spanning Tree loops, BIRD BGP routing to the host, sub-second BFD failover.
   * *Attached Banner*: ``assets/banners/service-core-network.jpg``

#. `Post 28: Prometheus High-Cardinality Explosion: When Metrics Scrapes Crash Your Monitoring Node <post-28-prometheus-cardinality-explosion-thanos.rst>`_
   
   * *Target Service*: Production Observability & SRE Telemetry Platform
   * *Problem Domain*: Dynamic label values (UUIDs/IDs) blowing out TSDB in-memory index, OOM crashes, metric relabeling, Thanos object storage.
   * *Attached Banner*: ``assets/banners/service-observability.jpg``

#. `Post 29: The MariaDB Galera Split-Brain Trap: Why 2-Node Synchronous Clusters Are an Illusion <post-29-mariadb-galera-split-brain-arbitrator.rst>`_
   
   * *Target Service*: High-Availability Database Cluster Deployment & Hardening
   * *Problem Domain*: 2-node Galera quorum breakdown during network hiccups, non-primary lockout, garbd lightweight tie-breaker, mariabackup SST.
   * *Attached Banner*: ``assets/banners/service-ha-db.jpg``

#. `Post 30: Ansible Playbook Drift: Why 500-Line Automation Scripts Still Leave Snowflake Servers <post-30-ansible-immutable-configuration-drift.rst>`_
   
   * *Target Service*: Enterprise RPM Packaging, GPG Signing & Automated DNF Repositories
   * *Problem Domain*: Upstream dependency version drift, incomplete absent teardowns, immutable clean-room RPM packaging, atomic dnf rollbacks.
   * *Attached Banner*: ``assets/banners/service-rpm-dnf.jpg``

#. `Post 31: The Cloud Repatriation Math: Slashing $15,000/Month AWS Bills with Sovereign Bare-Metal <post-31-cloud-repatriation-bare-metal-economics.rst>`_
   
   * *Target Service*: Cloud FinOps & Infrastructure Cost Optimization Sprint
   * *Problem Domain*: Hyperscale 5x compute markups and egress penalties, steady-state workload repatriation, private KVM/QEMU elasticity.
   * *Attached Banner*: ``assets/banners/service-cloud-finops.jpg``

#. `Post 32: Systemd Service Sandboxing: Why Running Daemons Without Linux Namespaces is Reckless <post-32-systemd-service-sandboxing-security.rst>`_
   
   * *Target Service*: Hardened Linux & Container Infrastructure
   * *Problem Domain*: Unconfined host service privilege escalation, ProtectSystem=strict, ProtectHome=yes, PrivateTmp, SystemCallFilter sandboxing.
   * *Attached Banner*: ``assets/banners/service-hardened-linux.jpg``


