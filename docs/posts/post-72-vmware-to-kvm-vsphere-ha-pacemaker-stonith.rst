==========================================================================================
High Availability Without vCenter: Replacing vSphere HA with Corosync, Pacemaker & STONITH
==========================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: High Availability Clustering, vSphere HA Parity & STONITH Fencing
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

High availability without vCenter: Why you don't need a bloated management appliance to guarantee automatic virtual machine failover during host hardware crashes.

In enterprise VMware infrastructure, the foundational uptime feature is **vSphere High Availability (HA)**. If a physical ESXi host suffers a hardware power failure, kernel panic, or motherboard lockup, vCenter coordinates with surviving hosts to restart failed virtual machines on healthy compute nodes within 60 to 90 seconds.

Because IT directors rely on this automated failover to meet corporate SLAs, they fear that migrating to open-source KVM requires accepting manual disaster recovery: *"If a physical host dies at 3 AM, will an engineer have to log in via SSH and start VMs manually?"*

The answer is an emphatic no. The Linux high-availability stack—powered by **Corosync, Pacemaker, and hardware STONITH fencing**—has protected critical banking systems, telecom backbones, and supercomputing clusters for decades:

1. The Single Point of Failure Fallacy: In VMware, vSphere HA depends on vCenter Server Appliance (VCSA). If vCenter itself crashes, becomes corrupted, or loses database connectivity, cluster management and automated remediation are paralyzed.
2. The Split-Brain Threat: In any high-availability cluster, the most dangerous failure is a network partition: Host A and Host B lose communication, but both remain alive and connected to shared storage. If both hosts attempt to run the same virtual machine simultaneously, dual-write corruption destroys the virtual disk within seconds.
3. Why STONITH is Non-Negotiable: Sane high availability mandates **STONITH (Shoot The Other Node In The Head)**. The moment heartbeats fail, Pacemaker uses physical Out-Of-Band management interfaces (IPMI, Dell iDRAC, HPE iLO, or smart network PDUs) to physically cut power to the suspect node. Only after power termination is cryptographically acknowledged does the cluster safely relaunch the VMs on healthy nodes.

Deploying production-grade KVM High Availability is lean, deterministic, and self-healing:
• Corosync Redundant Ring Messaging: Configure Corosync with redundant network paths (Knet) spanning bonded 25GbE interfaces and a dedicated out-of-band cluster ring, eliminating false partition triggers from switch blips.
• Pacemaker VirtualDomain Agents: Manage KVM VMs using Pacemaker's native ``ocf:heartbeat:VirtualDomain`` resource agents. Pacemaker monitors guest health via Libvirt, coordinating seamless live migration during planned host maintenance and sub-minute restart upon host hardware death.
• Hardware Watchdog Timers: Enable the Linux hardware watchdog kernel module (``/dev/watchdog`` via IPMI or motherboard ASPEED controllers). If a hypervisor kernel panics or the Pacemaker daemon hangs, the hardware watchdog automatically resets the physical host within 15 seconds.
• Zero Management Bloat: Corosync and Pacemaker operate as lightweight in-kernel/systemd daemons consuming less than 150MB of RAM—requiring zero monolithic management VMs or recurring software license keys.

Achieve 99.99% infrastructure availability with sovereign, open-source clustering primitives.

Migrate to hardened, sovereign KVM hypervisors with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #HighAvailability #Linux #Infrastructure #DevOps #SRE
