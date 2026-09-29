==================================================================================================
The /tmp Insecurity Trap: Why Mounting Without noexec, nosuid, and nodev Invites Malware Execution
==================================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Linux Filesystem Hardening & Inode Security Flags
:Attached Banner: assets/banners/service-hardened-linux.jpg
:Service Link: https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

The /tmp directory trap: Why world-writable directories mounted without security flags remain the #1 payload execution vector on Linux servers.

When attackers exploit an application vulnerability—whether an unauthenticated file upload, command injection, or web shell—their immediate goal is to drop an executable payload onto disk and run it. Because production application directories are typically owned by deployment users or read-only service accounts, attackers default to the one directory guaranteed to be world-writable on every Linux machine: ``/tmp`` (and ``/var/tmp``).

If your storage mounts ``/tmp`` with default filesystem options, you are actively facilitating malware staging and privilege escalation:

1. Executable World-Writable Storage: Default mount parameters permit binary and script execution. An attacker drops a compiled ELF binary, issues ``chmod +x /tmp/payload``, and executes it directly from unprivileged user space.
2. SUID Privilege Escalation: Without explicit mount restrictions, an attacker exploiting a local binary race condition can copy a shell into ``/tmp``, set the SUID bit, and execute a root backdoor shell whenever needed.
3. Character and Block Device Creation: Unrestricted temporary partitions allow the creation of device nodes via ``mknod``, enabling attackers to bypass standard host block storage permissions.

Hardening Linux temporary filesystems is an immutable operational requirement that stops script kiddies and automated exploitation frameworks cold:
• Mount as Isolated Tmpfs: Define dedicated RAM-backed tmpfs mounts in ``/etc/fstab`` for both ``/tmp`` and ``/var/tmp`` rather than leaving them as mutable root partitions.
• Enforce Security Flags: Mandate ``noexec,nosuid,nodev`` mount options. With ``noexec`` active, the Linux kernel rejects any ``execve`` invocation from that mount with ``EACCES`` (Permission Denied), rendering dropped binaries inert.
• Enforce Systemd PrivateTmp: Configure ``PrivateTmp=yes`` inside systemd unit files for all web-facing and database daemons, giving each service an isolated filesystem namespace where temporary files are invisible to other processes and deleted immediately upon process exit.
• Bind-Mount /var/tmp: Ensure ``/var/tmp`` is bind-mounted to ``/tmp`` with identical security options to prevent attackers from pivoting to secondary scratch directories.

Eliminate arbitrary code execution vectors across your production Linux estate.

Audit and harden your hosts and container runtimes with our 2-week Hardened Linux & Container Infrastructure Sprint on Contra:
https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

#Security #Linux #CyberSecurity #Infosec #DevOps #SRE #Infrastructure
