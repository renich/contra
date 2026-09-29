================================================================================================
Zero-Downtime OS Upgrades: Implementing Dual-Bank A/B Bootable Partitions with systemd-sysupdate
================================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Custom Linux Distribution & Immutable Dual-Bank OS Architecture
:Attached Banner: assets/banners/service-custom-os.jpg
:Service Link: https://contra.com/s/NNM66Akb-custom-linux-distribution-and-immutable-os-engineering-mkosi-and-uki

Zero-downtime OS upgrades: Why in-place package updates risk bricking remote servers and how dual-bank A/B partitions guarantee instant rollbacks.

When maintaining a fleet of remote servers, edge appliances, or bare-metal hypervisors, standard operating system upgrades rely on package managers: ``dnf upgrade -y`` or ``apt full-upgrade``. While familiar, in-place mutable updates carry catastrophic operational risks:

1. The Half-Updated Zombie State: If a network blip occurs, disk space runs out, or power fluctuates during a glibc or kernel update, the server is left in an inconsistent state with half-written libraries. Upon reboot, the system fails to boot and drops into an emergency shell—requiring physical IPMI intervention or on-site dispatch.
2. The Dependency Cascade Failure: A minor update to a system library inadvertently conflicts with a proprietary daemon or kernel module. By the time on-call engineers realize the failure, hundreds of files have already been modified across the root filesystem, making clean rollback virtually impossible.
3. Long Maintenance Windows: In-place upgrades take 15–45 minutes per machine, locking up production nodes while dependencies compile or extract.

The gold standard for mission-critical infrastructure is **dual-bank A/B image-based OS deployment with systemd-sysupdate**:
• Dual Boot Banks (Slot A & Slot B): The host disk layout features two identical, independent root partition slots (``root-a`` and ``root-b``) alongside standard EFI system partitions.
• Atomic Background Flashing: While Slot A runs active production traffic, ``systemd-sysupdate`` downloads a cryptographically signed, immutable OS image (built with ``mkosi`` and Unified Kernel Images) and writes it directly to the passive Slot B in the background.
• Zero-Risk Boot Switching: Once writing is verified against a SHA-256 hash or dm-verity tree, systemd marks Slot B as active for the next boot with a boot counter (e.g., 3 attempts).
• Automatic Watchdog Rollback: Upon reboot, a systemd watchdog timer begins. If the new OS boots, launches all core containers, and passes health checks, it issues ``systemd-bless-boot``, marking the release permanent. If the new OS panics, deadlocks, or fails health checks, the hardware bootloader automatically reverts to the previous working Slot A on the next restart.

Eliminate the terror of remote kernel and OS upgrades across your enterprise fleet.

Build declarative, self-healing immutable OS images with our 2-week Custom Linux Distribution & Immutable OS Engineering Sprint on Contra:
https://contra.com/s/NNM66Akb-custom-linux-distribution-and-immutable-os-engineering-mkosi-and-uki

#OperatingSystems #Linux #Architecture #DevOps #SRE #Infrastructure #Cloud
