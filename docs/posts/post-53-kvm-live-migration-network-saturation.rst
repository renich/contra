==============================================================================================
Live VM Migration Bandwidth Choke: Preventing Hypervisor Network Saturation During Evacuations
==============================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: KVM/QEMU Hypervisor Live Migration & Network Segregation
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

Live VM migration bandwidth choke: Why evacuating a hypervisor node without network bandwidth capping takes down production tenant traffic.

One of the great features of modern enterprise virtualization (KVM/QEMU, Libvirt, OpenStack) is live migration: moving running virtual machines from one physical compute host to another with zero perceived guest downtime. It allows seamless hardware maintenance, kernel upgrades, and host decommissioning.

Yet when an administrator issues a node evacuation command across a multi-tenant cluster:
``virsh migrate --live ...``, production incidents immediately erupt:

1. Physical Uplink Saturation: QEMU live migration copies the entire RAM state of the VM across the network as fast as the kernel and physical NIC can transmit. If migration traffic shares physical network interfaces with tenant production traffic, the migration process consumes 100% of available interface bandwidth.
2. Dropped Tenant Packets: Production web requests, database transactions, and API calls sharing that link experience catastrophic packet loss and bufferbloat. Synthetic health checks fail, load balancers mark nodes down, and public-facing APIs return 502 Bad Gateway errors.
3. The Migration Never Converges: While the network is saturated, write-heavy VMs (like databases) dirty RAM pages faster than QEMU can transfer them over the congested link. The migration runs for hours without completing, pinning CPU cores and degrading VM performance indefinitely.

Flawless hypervisor live migration requires strict physical network segregation and transfer throttling:
• Mandate Dedicated Migration VLANs: Never route live migration traffic over tenant or management networks. Provision isolated 25GbE or 100GbE physical interfaces mapped to a dedicated, non-routed migration VLAN.
• Enforce Bandwidth Limits via Libvirt: Configure strict bandwidth ceilings on migration transfers using ``virsh migrate-setspeed <domain> <bandwidth-in-MiB/s>``. Capping migration transfers (e.g., to 70% of link capacity) guarantees tenant traffic always retains dedicated headroom.
• Enable Post-Copy Migration for Stubborn Workloads: For write-heavy databases that fail to converge under standard pre-copy migration, enable QEMU post-copy mode (``--postcopy``). Once initial minimal state transfers, execution switches immediately to the destination host, pulling remaining pages on-demand and guaranteeing convergence in seconds.
• Secure In-Transit Memory with TLS: Encrypt live migration streams using native QEMU TLS certificates to prevent sensitive tenant RAM payloads (passwords, encryption keys) from being intercepted on internal switches.

Execute seamless hypervisor maintenance and migrations with zero production blast radius.

Rescue your infrastructure from proprietary virtualization lock-in with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #Networking #Infrastructure #DevOps #SRE #Cloud
