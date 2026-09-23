====================================================================================
Why Legacy ISC DHCP Breaks in Modern Bare-Metal: Migrating to Kea with PostgreSQL HA
====================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Core Network Infrastructure & Dynamic Host Configuration
:Attached Banner: assets/banners/service-core-network.jpg
:Service Link: https://contra.com/s/mrP3E36W-core-sovereign-network-services-bind9-dnssec-kea-dhcp-and-chrony-ntp

Why legacy ISC DHCP breaks in modern bare-metal environments: End-of-life architecture, split-brain peer failover, and flat file lease locking.

For nearly twenty-five years, the ubiquitous ``isc-dhcpd`` daemon ran the backbone of enterprise networks and datacenters. But ISC officially reached End-of-Life, leaving thousands of corporate and bare-metal environments running unmaintained code.

Beyond lack of upstream security patches, legacy ISC DHCP possesses fundamental architectural limitations that cripple modern automated infrastructure:

1. The Flat File Lease Bottleneck: ``dhcpd.leases`` is a flat text file rewritten sequentially on disk. During rapid provisioning events (such as an iPXE boot storm of 500 bare-metal compute nodes), the daemon locks the lease file on every request, causing packet timeouts and provisioning failures.
2. Fragile Peer Failover: The legacy OMAPI-based failover protocol between primary and secondary daemons relies on delicate state synchronization. A 30-second network partition frequently leaves both daemons in ``communications-interrupted`` mode, leading to duplicate IP assignments and routing conflicts.
3. No Dynamic API: Reconfiguring subnets, static reservations, or option 82 parameters requires rewriting text config files and sending ``SIGHUP`` or restarting the daemon—dropping active client handshakes.

The modern industry standard is **ISC Kea**, engineered from the ground up for zero-downtime, programmatic network operations:
• Centralized Relational Lease Storage: Kea stores dynamic leases and static host reservations directly in PostgreSQL (or MySQL). Both DHCP servers read and write to the same replicated database, eliminating peer split-brain risks entirely.
• High-Performance Multi-Threading: Kea uses a modular C++ architecture that handles tens of thousands of lease transactions per second without file-locking stalls.
• RESTful Control Agent API: Manage subnets, query active leases, and dynamically inject DHCP options at runtime via JSON-RPC/REST without service restarts.
• Multi-Subnet & Option 82 Support: Seamless integration with modern top-of-rack switches and relay agents for automated VLAN provisioning.

Your core networking services should be as agile and resilient as the modern compute workloads running on top of them.

Deploy hardened, sovereign core network services with our 1-week Sprint on Contra:
https://contra.com/s/mrP3E36W-core-sovereign-network-services-bind9-dnssec-kea-dhcp-and-chrony-ntp

#Networking #Infrastructure #Database #PostgreSQL #Architecture #Linux #DevOps #SRE
