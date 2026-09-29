========================================================================================
Read-After-Write Consistency Bugs: How Async Database Replication Breaks User Experience
========================================================================================

:Author: René Bon Ćirić (Rénich)
:Problem Domain: Database Replication Lag & Read-After-Write Consistency
:Attached Banner: assets/banners/service-ha-db.jpg
:Service Link: https://contra.com/s/QbN6svWo-high-availability-database-cluster-deployment-and-hardening

Read-after-write consistency bugs: Why offloading queries to read-replicas causes phantom bugs and how intelligent proxy routing guarantees user data integrity.

To scale read capacity, almost every growing engineering team deploys database read-replicas. The architecture seems straightforward: direct all writes (``INSERT``, ``UPDATE``, ``DELETE``) to the primary node, and distribute read queries (``SELECT``) across a pool of secondary replicas.

Then, bizarre user-reported bugs begin flooding the support queue:
• A user updates their profile or resets their password, clicks "Save", gets redirected to their dashboard, and sees their old profile data.
• An e-commerce customer places an order, gets redirected to the receipt page, and is greeted with "Order Not Found (404)".
• A user creates a post or comments on a thread, but the comment vanishes upon page refresh—only to reappear 5 seconds later.

The root cause is **asynchronous replication lag**:
In standard primary-replica setups (MySQL/MariaDB binlog replication, PostgreSQL streaming replication), writes on the primary are committed locally and shipped asynchronously over the network. Under heavy write traffic or slow network conditions, replicas lag behind the primary by 50ms to several seconds. When the application redirects the user to read back their data immediately after a write, the query hits a lagging replica that hasn't received the write yet.

Eliminating read-after-write anomalies requires intelligent query routing and causal consistency:
• Deploy Layer-7 Query Routing with ProxySQL or HAProxy: Instead of forcing developers to manually manage read and write database connections in application code, use ProxySQL. Its query rules inspect SQL statements at wire speed, routing transactional writes to the primary writer hostgroup and analytical reads to reader hostgroups.
• Enforce Read-After-Write Pinning: Configure session-based causal stickiness. When a client performs a write, pin that specific client session or user ID to the primary node for a defined window (e.g., 5 seconds) before allowing their reads to route back to read replicas.
• Enforce Replication Lag Ceilings: Configure ProxySQL or database load balancers to monitor replication delay (``Seconds_Behind_Master`` or ``pg_stat_replication``). The moment a replica's lag exceeds a safe threshold (e.g., 1000ms), automatically drop it from the reader pool until it catches up.
• Utilize Semi-Synchronous Replication: Where zero data loss and strict consistency are required, configure semi-synchronous replication to guarantee that the primary does not commit a transaction until at least one replica has acknowledged receipt into its relay log.

Build rock-solid database clusters that scale read capacity without sacrificing consistency.

Deploy hardened, high-availability database infrastructure with our 2-week Database Clustering & Hardening Sprint on Contra:
https://contra.com/s/QbN6svWo-high-availability-database-cluster-deployment-and-hardening

#Database #MariaDB #PostgreSQL #Architecture #Backend #SRE #DevOps
