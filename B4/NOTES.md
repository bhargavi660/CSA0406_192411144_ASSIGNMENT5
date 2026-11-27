# B4 - Capacity and Production Decision

## B4.1 Multi-service deployment
The Docker Compose stack runs portal, PostgreSQL and LMS mock services. Resource limits are in `../B2/docker-compose.yml`; `docker stats --no-stream` is in `../B3/outputs/docker-stats.txt`.

## B4.2 Capacity arithmetic
Measured container throughput mean: **219.069951 req/s**.

Assumptions:
- 150,000 students in 7,200 seconds.
- 2 HTTP requests per login session.
- Peak factor 5.

Average:
`150000 * 2 / 7200 = 41.67 req/s`

Peak:
`41.67 * 5 = 208.33 req/s`

At 50% usable container capacity:
`ceil(208.33 / (219.07 * 0.50)) = 2`

For production failure tolerance, deploy 3 containers. At 70% usable capacity, 2 containers remain sufficient for throughput but not independent-failure resilience.

## B4.3 Production decision
Decision: hybrid private-server/container baseline plus public-cloud burst. It keeps sensitive data in the university environment and adds cloud capacity on result day. This is preferable to public-cloud-only for data sovereignty and to bare VMs for faster scaling.

Illustrative public-cloud cost assumptions:
- 4 cloud vCPUs for 12 hours and 8 GiB RAM.
- $0.10/vCPU-hour and $0.005/GiB-hour.
- Twice per year.

`(4 * 0.10 + 8 * 0.005) * 12 * 2 = $10.56/year`

This omits load balancer, egress, database and management charges. Exact provider pricing must be rechecked.

## Alternative
Public-cloud-only is faster to scale and requires no local hardware, but student information is under provider controls and egress/in-region compliance needs review. Cloud capacity can be added in minutes rather than hardware procurement lead times.
