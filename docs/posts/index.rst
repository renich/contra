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
