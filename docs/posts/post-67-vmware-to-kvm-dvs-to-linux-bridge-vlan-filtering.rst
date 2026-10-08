=========================================================================================
Replacing VMware Distributed Switches: Line-Rate VLAN Filtering with Native Linux Bridges
=========================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Hypervisor Networking, VMware DVS Migration & Linux Bridge VLANs
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

Replacing VMware Distributed Switches: Why you don't need complex SDN layers or Open vSwitch to replicate vSphere port groups and 25GbE VLAN trunking.

In enterprise VMware vSphere deployments, network architecture relies on the **vSphere Distributed Switch (vDS)**. Network administrators configure centralized port groups, assign VLAN tags (e.g., VLAN 100 for web, VLAN 200 for databases, VLAN 300 for storage), and bind VMs to virtual ports with automatic isolation.

When planning a migration to open-source KVM hypervisors, engineering teams often fall into the "SDN Over-Engineering Trap":
They believe they must deploy heavy Open vSwitch (OVS) controllers, complex OpenStack Neutron overlays, or proprietary SDN software to replicate basic port group isolation.

In reality, the modern Linux kernel provides **hardware-accelerated, line-rate VLAN filtering directly inside the native Linux Bridge**:

1. The Legacy Multiple-Bridge Sprawl: Old Linux virtualization tutorials dictated creating a separate bridge for every single VLAN: ``br0.100``, ``br0.200``, ``br0.300``. On enterprise hypervisors hosting 40 different VLANs, this produces an unmanageable mess of dozens of software bridges, ballooning kernel bridge tables and creating STP loop risks.
2. The Open vSwitch Complexity Penalty: While OVS is powerful, running full OVS daemons on standalone hypervisors adds unnecessary user space context-switching overhead, complex OpenFlow flow rule debugging, and fragile systemd dependencies during host boot.

The clean, enterprise-grade architecture adopted by high-performance KVM clusters is **VLAN-Aware Linux Bridging**:
• Single Native Bridge with VLAN Filtering: Configure a single Linux bridge with native filtering enabled via ``ip link add name br0 type bridge vlan_filtering 1``.
• LACP Link Aggregation Bonding: Bond two physical 25GbE interfaces (``ens1f0`` and ``ens1f1``) into an 802.3ad LACP trunk (``bond0``) using ``teamd`` or native Linux bonding, attaching ``bond0`` as the uplink port for ``br0``.
• Port Group Parity via Libvirt XML: Define guest virtual network interfaces with precise VLAN tagging directly in Libvirt domain XML using ``<interface type='bridge'><source bridge='br0'/><vlan><tag id='200'/></vlan><model type='virtio'/></interface>``.
• Kernel Hardware Offloading: The Linux kernel processes VLAN tagging directly in hardware using physical NIC offloading (SR-IOV, checksum offload, TSO/LRO), achieving wire-speed 25GbE throughput with sub-microsecond latency and zero proprietary software dependencies.

Replicate enterprise vSphere networking with sovereign, rock-solid Linux kernel primitives.

Migrate to hardened, sovereign KVM hypervisors with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #Networking #Linux #Infrastructure #DevOps #SRE
