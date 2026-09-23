====================================================================================
The Docker Firewall Trap: Why Your Container Ports Are Silently Exposed to the World
====================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Host Security Architecture & Container Network Isolation
:Attached Banner: assets/banners/service-hardened-linux.jpg
:Service Link: https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

The Docker firewall trap: You carefully configured UFW or firewalld, but your internal database container is publicly accessible to the entire internet.

This is one of the most common and dangerous security vulnerabilities on Linux servers running the standard Docker daemon.

When you install Docker on an Ubuntu, Debian, or RHEL host, the daemon automatically manipulates the Linux kernel's ``iptables`` packet filtering rules. By default, it inserts its own chain (``DOCKER-USER`` and ``DOCKER``) directly before the host's OS firewall rules.

The result is silent, catastrophic exposure:

1. The Illusion of Security: A developer defines a local service in Compose using ``ports: - "5432:5432"`` or ``ports: - "8080:8080"``, assuming that because the host firewall only allows ports 80 and 443, the database is safe behind the firewall.
2. The Kernel Bypass: Docker creates a DNAT rule in the ``PREROUTING`` nat table. Traffic arriving at the physical network interface hits Docker's forwarding rules before ``ufw`` or ``firewalld`` input filters ever evaluate the packet.
3. The Exposure: Automated port scanners on the public internet find an open PostgreSQL port listening on 0.0.0.0:5432 with zero authentication barriers or brute-force rate limits.

The solution requires eliminating Docker's invasive iptables mutations and enforcing deterministic network boundaries:
• Explicit Localhost Binding: Always bind ports explicitly to loopback interfaces (``127.0.0.1:5432:5432``) or private WireGuard addresses—never allow implicit ``0.0.0.0`` wildcards.
• Disable Docker iptables Manipulation: Set ``"iptables": false`` in ``/etc/docker/daemon.json`` and route container traffic through a properly managed reverse proxy or native bridge.
• Migrate to Rootless Podman: Running containers rootless under systemd Quadlets eliminates the global root daemon entirely. Network namespace isolation ensures host firewall rules remain completely sovereign and unbypassed.

Stop letting container runtimes punch silent holes through your host security perimeter.

Harden your container platform with our 2-week Hardened Linux & Container Infrastructure Sprint on Contra:
https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

#Docker #Security #CyberSecurity #Networking #Infrastructure #Linux #DevOps #SRE
