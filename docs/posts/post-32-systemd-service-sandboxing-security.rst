====================================================================================
Systemd Service Sandboxing: Why Running Daemons Without Linux Namespaces is Reckless
====================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Host Security Hardening & Systemd Namespace Sandboxing
:Attached Banner: assets/banners/service-hardened-linux.jpg
:Service Link: https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

Systemd service sandboxing: Why running traditional background services without Linux namespaces is an unacceptable security risk.

When securing Linux servers, engineering teams invest heavily in perimeter firewalls, SSH keys, and container runtimes. Yet when deploying native host services—such as Nginx, Redis, PostgreSQL, or custom internal microservices—most units are configured with minimal, insecure systemd definitions:
``ExecStart=/usr/bin/myservice`` running with standard host privileges.

If an attacker discovers a remote code execution (RCE) vulnerability in that application, the lack of host process sandboxing turns a minor exploit into total host compromise:

1. Unrestricted Filesystem Visibility: By default, a Linux process can read every file with global read permissions: ``/etc/passwd``, user home directories, SSH host keys, SSL certificates, and sensitive credentials in ``/tmp``.
2. Kernel Attack Surface Exposure: Unconfined processes can invoke obsolete or privileged kernel syscalls (e.g., ``ptrace``, ``mount``, ``chroot``), making local kernel privilege escalation trivial.
3. Network Namespace Infiltration: A compromised local service can probe loopback addresses (``127.0.0.1``), discovering unauthenticated administrative ports or cloud metadata endpoints.

Modern Linux provides military-grade **process sandboxing directly inside systemd**, requiring zero container overhead:
• Filesystem Protection: Enforce ``ProtectSystem=strict`` (making the entire root filesystem read-only to the daemon) and ``ProtectHome=yes`` (completely masking ``/home`` and ``/root``).
• Isolated Ephemeral Storage: Configure ``PrivateTmp=yes`` so the service gets an isolated, ephemeral ``/tmp`` namespace inaccessible to other host processes.
• Capability Bounding: Strip all root capabilities with ``CapabilityBoundingSet=`` and enforce ``NoNewPrivileges=yes``, preventing child processes from gaining elevated privileges via setuid binaries.
• Syscall Filtering: Restrict allowed kernel syscall architectures with ``SystemCallFilter=@system-service``, blocking dangerous or legacy kernel calls instantly.
• Network & Device Isolation: Use ``PrivateDevices=yes`` and ``ProtectKernelTunables=yes`` to prevent hardware tampering or kernel runtime modifications.

Transform your native Linux services into isolated, cryptographically sealed security sandboxes.

Harden your hosts and container runtimes with our 2-week Hardened Linux & Container Infrastructure Sprint on Contra:
https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

#Security #CyberSecurity #Linux #Infosec #Infrastructure #Architecture #DevOps #SRE
