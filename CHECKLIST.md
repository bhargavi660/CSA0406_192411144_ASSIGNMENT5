# Assignment Checklist

| Sub-task | Status | Evidence / reason |
|---|---|---|
| A1.1 Linux architecture | DONE | `A1/NOTES.md` |
| A1.2 CFS/cache/proc/sys | DONE | `A1/NOTES.md`, `A1/outputs/`, `00-environment/linux-env.txt` |
| A1.3 FHS/VFS/permissions | DONE/PARTIAL | Design and chmod/stat evidence in `A1/NOTES.md` and `A1/outputs/permission-stat.txt`; sudo chown not run without sudo. |
| A1 alternative Windows vs Linux | DONE | `A1/NOTES.md` |
| A2.1 users/systemd/logging | DONE/PARTIAL | Unit/logrotate design in `A2/NOTES.md`; systemctl unavailable in WSL. |
| A2.2 network/DNS/Nginx/ufw/SSH | DONE/PARTIAL | Design and Nginx/unit files exist; nginx/ufw execution unavailable. |
| A2.3 backup/rotation/disk automation | DONE/PARTIAL | Scripts in `B1/`, manual test outputs in `B1/outputs/`; cron daemon unavailable/no sudo. |
| A2 alternative Ansible | DONE | `A2/playbook.yml`, `A2/NOTES.md` |
| A3.1 hypervisor/flags | DONE/PARTIAL | `A3/NOTES.md`, `00-environment/linux-env.txt`; separate VM was not created. |
| A3.2 benefits/costs | DONE | `A3/NOTES.md` |
| A3 alternative VirtualBox vs KVM | DONE/PARTIAL | Comparison complete; no VM benchmark. |
| A4.1 namespaces/cgroups/layers | DONE/PARTIAL | `A4/NOTES.md`, `A4/outputs/`; `unshare` result captured. |
| A4.2 containers vs VMs | DONE | `A4/NOTES.md`, `B3/outputs/` |
| A4 alternative separate VMs | DONE | `A4/NOTES.md` |
| A5.1 IaaS/PaaS/SaaS/cloud design | DONE | `A5/NOTES.md` |
| A5.2 Kubernetes primitives | DONE/PARTIAL | Manifests and design complete; live cluster unavailable. |
| A5 alternative fixed VM vs Kubernetes | DONE/PARTIAL | Cost model complete; live autoscaling not measured. |
| B1.1 system metrics | DONE/PARTIAL | `B1/outputs/`; iostat, ss and cron limitations recorded. |
| B1.2 shell scripts/cron | DONE/PARTIAL | Scripts and manual outputs in `B1/outputs/`; crontab daemon unavailable. |
| B1.3 systemd/Nginx/ufw | PARTIAL/NOT EXECUTED | Unit/conf files complete; WSL lacked systemd init and nginx/ufw. Run on Linux with: `sudo apt install nginx ufw python3-flask python3-pip`, `sudo systemctl enable --now result-portal`, `sudo ufw allow 22/tcp`, `sudo ufw allow 80/tcp`, `sudo ufw allow 443/tcp`, `sudo ufw enable`. |
| B1.4 compare implementation to design | DONE | `B1/NOTES.md`, `report/Assignment5_Report.docx` |
| B1 complete-code access script | DONE | `B1/access_log_summary.sh`, exact diff `B1/outputs/access_diff.txt` |
| B1 alternative central logging | DONE/PARTIAL | Script and timing in `B1/central_logging_measure.sh`, `B1/outputs/central-log-measure.txt`; ELK/Loki not run. |
| B2 Dockerfile complete-code | DONE | `B2/Dockerfile` |
| B2 build/run/ps/curl/whoami/images/history | DONE | `B2/outputs/` |
| B2 Compose/PostgreSQL/named volume persistence | DONE | `B2/outputs/compose-persistence-*.txt` |
| B2 resource limits/stats | DONE | `B2/docker-compose.yml`, `B3/outputs/docker-stats.txt` |
| B2 slim/full variants and size | DONE/PARTIAL | `B2/outputs/docker-images-sizes.txt`; Docker Scout needs login and Trivy is absent. |
| B3.1/B3.2 direct/container benchmark | DONE/PARTIAL | `B3/outputs/`; VM measured alternative not available. |
| B3.3 3 replicas/delete/scale/HPA | NOT EXECUTED | `kind` and `minikube` unavailable. Run kind or minikube plus: `kind load docker-image simats/result-portal:1.0 --name result-day`; `kubectl apply -f B3/deployment.yaml -f B3/service.yaml -f B3/hpa.yaml`; `kubectl delete pod <pod>`; `kubectl scale deployment/result-portal --replicas=6`. |
| B3.4 trade-off | DONE | `B3/NOTES.md`, report |
| B3 alternative Compose scale vs Kubernetes | DONE/PARTIAL | Compose persistence/recovery evidence exists; server-node failure simulation not executed. |
| B4.1 LMS and resource limits | DONE | `B2/docker-compose.yml`, `B2/outputs/compose-ps.txt` |
| B4.2 capacity calculation | DONE | `B4/NOTES.md` |
| B4.3 production decision/cost | DONE/PARTIAL | `B4/NOTES.md`; illustrative cost, not provider invoice. |
| B4 alternative public cloud only | DONE/PARTIAL | Cost/privacy model complete; no live cloud bill or provisioning. |
| README | DONE | `README.md` |
| Final report | DONE/PARTIAL | `report/Assignment5_Report.docx`; PDF export attempted if LibreOffice/pandoc is available. |
