# A2 - Users, Services and Automation

## A2.1 Identity and systemd
Create a dedicated `portal` account, a `portal` group, and avoid running Gunicorn as root. The unit in `../B1/result-portal.service` runs the app, restarts on failure, and uses a network dependency. `journalctl -u result-portal` provides service logs; logrotate rotates nginx and application files.

## A2.2 Network and firewall

| Zone | Address plan |
|---|---|
| Public | University firewall/LB public VIP |
| DMZ | 10.20.10.0/24 reverse proxies |
| Application | 10.20.20.0/24 portal containers |
| Database | 10.20.30.0/24 PostgreSQL, no public route |
| Management | 10.20.40.0/24 SSH bastion |

DNS points `results.university.edu` to the load balancer. Nginx terminates HTTP/HTTPS and proxies to Gunicorn. The baseline firewall rule set allows SSH only from the management range, 80/443 from the internet, and denies other inbound traffic. SSH key-only access is enabled with password authentication disabled.

## A2.3 Automation
Daily PostgreSQL dumps and logrotate run by cron; disk alerts execute shell scripts and write to a log. Backups are copied off-host and restored periodically.

## Alternative: Ansible vs shell scripts

| Servers | Shell setup/operation | Ansible setup/operation |
|---|---:|---:|
| 1 | Fastest for one host | Longer initial setup |
| 20 | Repeated commands and drift risk | One playbook, repeated idempotently |

Configuration drift is lower with Ansible. Its sample playbook is in `playbook.yml`.
