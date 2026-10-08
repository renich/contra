===============================================================================================
The virt-v2v Windows BSOD: Injecting VirtIO Drivers to Prevent Inaccessible Boot Device Crashes
===============================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: VMware to KVM Migration & VirtIO Storage Driver Injection
:Attached Banner: assets/banners/service-vmware-rescue.jpg
:Service Link: https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

The virt-v2v Windows BSOD trap: Why converting Windows Server VMs from VMware ESXi directly to KVM crashes with INACCESSIBLE_BOOT_DEVICE and how offline driver injection fixes it.

When migrating enterprise virtual machines off VMware vSphere onto sovereign Linux KVM/QEMU, Linux guest migrations (RHEL, Rocky, Debian, Ubuntu) are usually frictionless because the Linux kernel has shipped with in-tree VirtIO drivers since 2008.

Windows Server workloads, however, represent the #1 stumbling block that derails VMware evacuation timelines:

1. The Inaccessible Boot Device Crash: On VMware, Windows VMs boot from virtualized LSI Logic SAS or VMware Paravirtual SCSI (PVSCSI) controllers. When the converted disk image is attached to a standard high-performance KVM VirtIO-SCSI controller, the Windows kernel cannot initialize the boot disk. It halts immediately with the dreaded Blue Screen of Death (BSOD): ``STOP 0x0000007B INACCESSIBLE_BOOT_DEVICE``.
2. The Safe Mode Myth: Trying to boot into Safe Mode or Windows Recovery to install drivers interactively fails because the kernel cannot read the storage volume containing the recovery environment itself.
3. The IDE/SATA Performance Fallback Trap: Desperate administrators often change the virtual disk bus to legacy IDE or SATA in Libvirt. While Windows boots, legacy emulation drops I/O throughput by 60%–80%, pegs host CPU cores in interrupt processing, and forfeits multi-queue storage performance.

The production-grade engineering solution is **offline VirtIO driver injection using virt-v2v**:
• Automated Driver Splicing via virt-v2v: Execute ``virt-v2v -i vmx guest.vmx -o local -os /var/lib/libvirt/images -of qcow2``. The tool mounts the Windows NTFS system partition offline, inspects the registry, copies signed Red Hat/Fedora VirtIO drivers (``viostor.sys``, ``vioscsi.sys``, ``netkvm.sys``) into ``C:\Windows\System32\drivers``, and updates the CriticalDeviceDatabase.
• Offline Registry Hive Patching: For stubborn legacy Windows guests, use ``guestfish`` or ``hivex`` to mount the ``SYSTEM`` registry hive offline and configure the ``viostor`` and ``vioscsi`` service start type to ``0`` (BOOT start), guaranteeing the driver initializes before the storage stack mounts.
• QEMU Guest Agent Pre-Installation: Stage the QEMU Guest Agent (qemu-ga) service inside the guest to enable graceful ACPI shutdowns, live VSS filesystem freezing for backups, and IP address reporting in Libvirt.
• Sub-Minute Cutover: With VirtIO drivers pre-baked, the migrated Windows VM boots on KVM in seconds with full multi-queue storage performance and native 25GbE VirtIO-Net throughput.

Rescue your Windows and Linux virtual fleets from proprietary Broadcom licensing traps.

Migrate to hardened, sovereign KVM hypervisors with our 2-to-3 week VMware Virtualization Rescue Sprint on Contra:
https://contra.com/s/FocA2qgU-v-mware-virtualization-rescue-sovereign-kvm-and-ceph-migration

#Virtualization #KVM #Linux #Infrastructure #DevOps #SRE #Architecture
