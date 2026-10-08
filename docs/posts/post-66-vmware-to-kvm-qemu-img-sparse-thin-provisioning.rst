===============================================================================================
The qemu-img Storage Explosion: Preventing 50GB Thin VMDKs from Blowing Up into 2TB Allocations
===============================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Storage Sizing, VMDK Conversion & Sparse QCOW2/RAW Allocation
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

The qemu-img storage explosion: Why naive VMDK conversion commands fill target SAN storage pools and abort VMware migrations halfway through.

When migrating enterprise virtual machines off VMware vSphere, the core disk translation tool is ``qemu-img convert``. An administrator identifies a 2TB virtual disk where the guest operating system is only utilizing 50GB of actual file data. On VMware VMFS, the disk is thin-provisioned and consumes only 50GB of physical SAN storage.

The engineer executes standard conversion:
``qemu-img convert -f vmdk -O qcow2 source-flat.vmdk target.qcow2``

Hours later, the migration crashes with ``No space left on device``:

1. The Thin-to-Thick Allocation Blowup: VMware VMDK files often contain unwritten or zeroed blocks that have never been trimmed by the guest OS. Without explicit sparseness detection, naive conversion writes out gigabytes of zeroes, expanding a 50GB workload into its full 2TB maximum logical allocation. Target NVMe storage pools fill up, crashing adjacent production hypervisors.
2. The Intermediate Scratch Disk Tax: Traditional tutorials tell engineers to download multi-terabyte VMDKs to a staging host, convert them to QCOW2, and then upload them to target storage. Moving data 3 times over 10GbE links multiplies migration windows by 300%.
3. File System Fragmentation & I/O Degradation: Unoptimized sequential writes during conversion cause severe block fragmentation on target file systems, degrading disk read/write throughput once the VM enters production.

Production-grade VMware disk migrations require sparse hole-punching and direct network streaming:
• Enforce Sparse Zero Detection with -S 4k: Always specify ``-S 4k`` during conversion. This forces ``qemu-img`` to scan for 4KB blocks of consecutive zeroes and puncture filesystem holes rather than writing raw zero bytes to physical storage, preserving thin provisioning.
• Stream Directly to Destination via NBD: Bypass intermediate local staging disks completely. Expose destination storage using ``qemu-nbd`` or stream directly into Ceph RBD block pools with ``qemu-img convert -p -f vmdk -O raw source-flat.vmdk rbd:vms/target-disk``, streaming data straight into distributed storage with zero scratch space required.
• Preallocate Metadata for High-Throughput Databases: For write-heavy workloads (PostgreSQL, MariaDB), use ``-o preallocation=metadata``. This pre-maps the QCOW2 cluster allocation tree in memory while leaving actual data blocks sparse, eliminating cluster allocation locks during production bursts.
• Guest OS Trimming (fstrim): Prior to migration, trigger a guest-level filesystem trim to reclaim deleted blocks, shrinking transfer payloads by up to 70%.

Eliminate storage waste, slash transfer times, and migrate workloads with surgical precision.

Migrate to hardened, sovereign KVM hypervisors with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #Storage #Linux #Infrastructure #DevOps #SRE
