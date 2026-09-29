=============================================================================================
Stopping Layer-7 Flood Attacks at the Edge: In-Memory Rate Limiting with HAProxy Stick-Tables
=============================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Ingress Rate Limiting, DDoS Mitigation & HAProxy Stick-Tables
:Attached Banner: assets/banners/service-ha-proxy.jpg
:Service Link: https://contra.com/s/Ec6sEAUW-high-availability-ingress-and-hardened-reverse-proxies-ha-proxy-and-caddy

Stopping Layer-7 flood attacks at the edge: Why passing unthrottled API requests to backend application servers invites trivial denial-of-service outages.

When malicious bots, credential-stuffing scripts, or aggressive scrapers launch Layer-7 HTTP request floods against an infrastructure, many engineering teams rely on application-level middleware to enforce rate limits. In Node.js, Python, or Ruby, a middleware receives the request, queries Redis to increment an IP counter, evaluates the threshold, and returns an HTTP 429.

Under real-world flood conditions, this architecture fails completely:
1. Application Connection Exhaustion: Even if your application returns HTTP 429 in 5 milliseconds, handling 20,000 requests per second consumes all web worker threads, keeps hundreds of TCP sockets open, and exhausts backend application pools.
2. In-Memory Redis Meltdown: Bombarding your caching database with millions of atomic increment operations turns the cache into a performance bottleneck for legitimate users.
3. Wasteful Compute Costs: You are paying hyperscalers to run dozens of autoscaling application containers solely to parse and reject garbage traffic.

The professional architectural solution is to stop abusive traffic **at the reverse proxy edge using HAProxy Stick-Tables**:
• Wire-Speed In-Memory Tracking: HAProxy stick-tables maintain ultra-fast, lockless in-memory lookup tables indexed by client IP, TLS session ID, or authorization header. It tracks request rates (``http_req_rate(10s)``), concurrent connections (``conn_cur``), and HTTP error counts (``http_err_rate(60s)``) in microseconds.
• Edge-Level 429 Rejection: If an IP exceeds defined thresholds (e.g., more than 100 requests per 10 seconds or 10 login failures per minute), HAProxy drops or rejects the traffic immediately with an HTTP 429 or HTTP 403 response—before the request ever touches your application servers or database.
• Sliding Time Windows & Auto-Purging: Stick-tables operate with bounded memory sizes (e.g., ``size 1m expire 10m``), automatically evicting inactive IPs and preventing memory leaks even during sustained attacks.
• Multi-Node Synchronization with Peers: In a high-availability active-active load balancer topology, HAProxy synchronizes stick-table state across nodes in real time using the HAProxy Peers protocol over dedicated local interfaces. A malicious bot blocked on Load Balancer A is instantaneously blocked on Load Balancer B.

Protect your backend compute, preserve database capacity, and deflect Layer-7 floods at wire speed.

Deploy hardened, high-availability ingress with our 1-week High-Availability Ingress & Hardened Reverse Proxies Sprint on Contra:
https://contra.com/s/Ec6sEAUW-high-availability-ingress-and-hardened-reverse-proxies-ha-proxy-and-caddy

#Security #Infrastructure #Architecture #CyberSecurity #DevOps #SRE #Networking
