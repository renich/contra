====================================================================================
The 30% Virtualization Latency Penalty: NUMA Node Topology & 1:1 vCPU Pinning in KVM
====================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Hypervisor NUMA Topology, vCPU Pinning & Latency Optimization
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

The NUMA latency penalty: Why newly migrated KVM virtual machines experience unexplained database query jitter and how explicit CPU pinning restores bare-metal speed.

When enterprise workloads transition from VMware vSphere to open-source KVM hypervisors, standard microservices and stateless web tiers immediately run with near-bare-metal efficiency.

However, when teams test write-intensive databases (PostgreSQL, MariaDB Galera) or in-memory caches (Redis, Dragonfly), benchmark results often reveal a baffling anomaly:
**p99 query latencies on KVM are 20% to 35% slower than on VMware or physical bare-metal.**

The root cause is a lack of **Non-Uniform Memory Access (NUMA) topology alignment**:

1. Multi-Socket Memory Bus Contention: Modern enterprise dual-socket servers (Intel Xeon Scalable, AMD EPYC) divide physical RAM and CPU cores into multiple NUMA nodes. Accessing memory attached to a local CPU socket takes ~70 nanoseconds. Accessing memory attached to a remote CPU socket over the interconnect bus (QPI/UPI or Infinity Fabric) takes ~140 nanoseconds—double the latency.
2. The Linux CFS Floating Scheduler: By default, the Linux Completely Fair Scheduler (CFS) treats vCPU threads as standard processes, floating them across any available physical core. If a database VM's memory was allocated on NUMA Node 0, but the scheduler bounces its vCPU thread to execute on NUMA Node 1, every memory read traverses the cross-socket interconnect, creating catastrophic bus thrashing.
3. VMware DRS Black-Box Tuning: VMware vSphere automatically configures vNUMA behind the scenes. When moving to raw Libvirt definitions without explicit tuning, this automatic NUMA topology is omitted.

Restoring maximum bare-metal throughput on KVM requires explicit, declarative NUMA pinning in Libvirt domain XML:
• Mirror Physical Hardware Topology: Check host NUMA layouts using ``numactl -H`` and ``lscpu``. Configure the guest virtual machine to mirror the exact socket, core, and thread count of the underlying physical host.
• Strict NUMA Memory Binding (numatune): In the Libvirt XML, enforce ``<numatune><memory mode='strict' nodeset='0'/></numatune>``. This guarantees that 100% of the guest's RAM is allocated strictly from local physical RAM on NUMA Node 0, eliminating cross-socket bus traffic.
• 1:1 Static vCPU Pinning (cputune): Pin each virtual CPU directly to dedicated physical cores using ``<cputune><vcpupin vcpu='0' cpuset='2'/><vcpupin vcpu='1' cpuset='4'/><emulatorpin cpuset='0,1'/></cputune>`` to isolate QEMU emulator threads and storage I/O loops onto dedicated housekeeping cores.
• Back with Static 1GB HugePages: Combine CPU pinning with static 1GB HugePages to eliminate 90% of kernel Translation Lookaside Buffer (TLB) cache misses.

Squeeze every drop of hardware performance from your sovereign hypervisor cluster.

Migrate to hardened, sovereign KVM hypervisors with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #Performance #Database #Linux #Infrastructure #SRE
