# CSA0406-19241114-Assignment5

- Name: Bhargavi N
- Register number: 19241114
- Department: Information Technology, SIMATS Engineering
- Course: CSA04 - Operating Systems, Assignment 5 (CO5)
- Faculty: Dr. Jayasakthi Velmurugan
- Repository name: `CSA0406-19241114-Assignment5`
- GitHub Link: https://github.com/bhargavi660/CSA0406_192411144_ASSIGNMENT5

## Environment

- Host: Windows 10 Home 2009, Intel Core 7 150U, 12 logical CPUs
- Linux: Ubuntu 26.04 LTS under WSL2, kernel `6.18.33.2-microsoft-standard-WSL2`
- Python: 3.14.4 in WSL; Python 3.11.0rc2 on the Windows host
- Docker: 29.6.1
- Docker Compose: v5.3.0
- kubectl: v1.36.1
- GCC: 15.2.0 in Ubuntu; exact applicable command:
  `gcc -std=c11 -Wall -Wextra -pthread`
- GCC was not needed for the implementation, so no C source was compiled.

## Run

1. Start Docker Desktop.
2. Run `docker build -t result-portal -f B2/Dockerfile B1`.
3. Run `docker run -p 8000:8000 result-portal`.
4. Run `docker compose -f B2/docker-compose.yml up -d --build`.
5. Open `http://127.0.0.1:8000/health` and `http://127.0.0.1:8081/`.
6. Run `bash B1/access_log_summary.sh`.
7. Run `python B3/benchmark.py http://127.0.0.1:8000/health 10000 100 container`.
8. Apply Kubernetes manifests if `kind`/`minikube` and a metrics-server are available:
   `kubectl apply -f B3/deployment.yaml -f B3/service.yaml -f B3/hpa.yaml`

## Task results

- A1: Linux architecture, kernel mechanisms and real WSL observations documented.
- A2: Service, network, firewall, backup and Ansible design documented.
- A3: Hypervisor and VirtualBox/KVM comparison documented; VM execution is not available here.
- A4: Namespace/cgroup evidence captured and container/VM design compared.
- A5: Cloud architecture and fixed-VM/Kubernetes cost model documented.
- B1: Access-log script passed exact diff; direct Flask and metrics evidence captured.
- B2: Slim Docker image built as `portal`, named-volume persistence proven, and Compose stack ran.
- B3: Direct and container benchmark means are 202.52 and 219.07 req/s. VM/Kubernetes cluster execution is not available.
- B4: Peak estimate is 208.33 req/s; 3 replicas are recommended for throughput plus failure tolerance.
