=========================================================================================
The Pluggable Authentication Module (PAM) Trap: How Misordered Directives Bypass Security
=========================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Linux PAM Stack Hardening & Identity Enforcement
:Attached Banner: assets/banners/service-hardened-linux.jpg
:Service Link: https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

The PAM configuration trap: How a single misplaced control flag in /etc/pam.d/ silently disables multi-factor authentication and exposes root access.

Linux access control relies on the Pluggable Authentication Module (PAM) architecture. Whether an engineer logs in via SSH, runs ``sudo``, or switches contexts with ``su``, the kernel passes the authentication request through the stack defined in ``/etc/pam.d/``.

Yet PAM configuration files are among the least understood and most dangerously misconfigured files in enterprise Linux environments:

1. The "sufficient" Short-Circuit: A PAM directive marked ``sufficient`` succeeds immediately if its module succeeds, terminating evaluation of subsequent modules in that stack. If an administrator inserts a password check marked ``sufficient`` *before* a mandatory MFA module (e.g., DUO, YubiKey PAM, or Google Authenticator), any user with a password can bypass 2FA completely.
2. The "required" vs "requisite" Confusion: If an account lockout or IP restriction check is marked ``required`` instead of ``requisite``, PAM continues executing subsequent password checks even after the user is known to be unauthorized. This leaks timing metadata and CPU cycles to brute-force attackers.
3. Ad-Hoc Configuration Drift: When engineers manually edit files in ``/etc/pam.d/`` across hundreds of nodes, package manager updates frequently overwrite or conflict with custom lines, leaving systems in undefined security postures.

Hardening Linux identity and authentication requires declarative, centrally audited PAM governance:
• Use authselect for Consistent Profiles: Never perform manual, ad-hoc edits on raw PAM files. Use ``authselect`` to apply standardized, vendor-validated profiles (e.g., ``authselect select sssd with-mfa with-pamaccess --force``) that guarantee correct module ordering.
• Enforce pam_wheel for Root Access: Restrict ``su`` execution strictly to members of the administrative wheel group using ``pam_wheel.so use_uid``, preventing standard users from attempting root password guesses.
• Restrict Administrative TTYs: Bind root logins strictly to secure console terminals using ``pam_securetty.so``, disallowing direct root interactive logins over SSH or unencrypted serial interfaces.
• Protect Shadow Hashes: Enforce modern cryptographic hashing (SHA-512 with high rounds or yescrypt) in ``/etc/login.defs``, completely deprecating MD5 and legacy DES hashes.

Guarantee deterministic, tamper-proof authentication across your enterprise fleet.

Audit and harden your production Linux authentication architecture with our 2-week Hardened Linux & Container Infrastructure Sprint on Contra:
https://contra.com/s/Xbg7ALqN-hardened-linux-and-container-infrastructure

#Security #CyberSecurity #Linux #Infosec #IdentityManagement #DevOps #SRE
