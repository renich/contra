===================================================================================
The 1450 MTU Black Hole: Why Cloud Overlay Networks Silently Drop Encrypted Packets
===================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Cloud Networking Architecture & MTU Encapsulation Overhead
:Attached Banner: assets/banners/service-core-network.jpg
:Service Link: https://contra.com/s/62m2YcOk-infrastructure-and-cloud-architecture-audit

The 1450 MTU black hole: Why small HTTP requests succeed while large file transfers and TLS handshakes mysteriously hang and time out.

When migrating compute workloads to private or public clouds (OpenStack, GCP, or nested virtualization), network engineers frequently run into an elusive bug: ping works, SSH connects, but ``curl`` hangs indefinitely on TLS negotiation or ``git clone`` freezes at 98%.

This is the classic **Path MTU Discovery (PMTUD) black hole** caused by tunnel encapsulation.

Here is the exact network physics behind the failure:

1. The Standard 1500-Byte Frame: Linux VMs and physical hosts default to an Ethernet MTU of 1500 bytes. Applications negotiate a Maximum Segment Size (MSS) of 1460 bytes (1500 minus 40 bytes for IPv4/TCP headers).
2. The Overlay Encapsulation Penalty: Cloud Software-Defined Networking (SDN) protocols like VXLAN and Geneve encapsulate tenant packets inside an outer UDP packet. VXLAN adds a 50-byte header (14-byte Ethernet + 20-byte IP + 8-byte UDP + 8-byte VXLAN).
3. The Silent Drop: When an overlay network with 1500-byte physical interfaces transmits a full 1500-byte tenant packet, the resulting 1550-byte frame exceeds physical MTU. If the DF (Don't Fragment) bit is set, the switch drops the packet and sends an ICMP Type 3, Code 4 ("Fragmentation Needed") back to the sender.
4. The ICMP Firewall Filter: Over-zealous corporate firewalls or cloud security groups often block all incoming ICMP packets. The sender never receives the fragmentation notification and keeps retransmitting the unfragmented 1500-byte packet until timing out.

Resolving the MTU black hole requires deterministic network engineering:
• Physical Jumbo Frames (The Gold Standard): Configure the underlying physical network and hypervisor physical interfaces with MTU 9000 (or at least 1550). This allows tenant VMs to maintain a clean 1500-byte MTU with zero fragmentation overhead.
• Tenant MTU Clamping: When physical jumbo frames are not supported (such as nested cloud virtualization or unmanaged hosting), explicitly configure tenant networks with MTU 1450 (or 1442 for Geneve).
• TCP MSS Clamping in iptables/nftables: Enforce router-level MSS clamping on your border gateways: ``iptables -t mangle -A POSTROUTING -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu``.

Never let silent packet fragmentation degrade your cloud application performance.

Audit and optimize your cloud network architecture with our 1-week Infrastructure & Cloud Architecture Audit on Contra:
https://contra.com/s/62m2YcOk-infrastructure-and-cloud-architecture-audit

#Networking #Cloud #CloudArchitecture #Infrastructure #Linux #DevOps #SRE #Architecture
