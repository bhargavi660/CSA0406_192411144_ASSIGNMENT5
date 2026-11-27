# A5 - Cloud Architecture

## A5.1 Model decision
IaaS provides VMs and maximum control, PaaS supplies managed runtime, and SaaS supplies an application without infrastructure management. A hybrid design uses private infrastructure for baseline/database or burst cloud capacity for result day.

```mermaid
flowchart LR
  U[Students] --> DNS[DNS]
  DNS --> LB[Load balancer]
  LB --> K8S[Kubernetes / 3-6 replicas]
  K8S --> DB[(Managed PostgreSQL)]
  K8S --> LMS[LMS mock service]
  K8S --> LOG[Central logs]
  B[Private server room] -. burst/vpn .-> LB
```

## A5.2 Kubernetes primitives
A Deployment maintains replicas. A ReplicaSet replaces deleted pods. Requests reserve scheduling resources; limits cap CPU/memory. Services provide stable addressing and load balancing. HPA scales from resource metrics, and readiness/liveness probes give rollout and self-healing safety.

## Alternative: fixed VMs vs Kubernetes autoscaling

Assumptions: fixed 8-VM cluster for a 2-hour peak, 0.70 VM use, 4 vCPU/8 GiB per VM, cloud cost $0.10/vCPU-hour and $0.005/GiB-hour. Kubernetes/VM cost model is illustrative and not a measured public-cloud invoice.
