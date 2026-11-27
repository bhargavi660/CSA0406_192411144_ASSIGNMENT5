#!/bin/bash
set -u

echo '=== Linux distribution ==='
cat /etc/os-release
echo '=== uname ==='
uname -a
echo '=== CPU ==='
lscpu | grep -E 'Architecture|CPU\(s\)|Model name|Virtualization|Hypervisor vendor|L1d|L1i|L2|L3'
echo '=== Memory ==='
free -h
echo '=== Disk ==='
df -h /
echo '=== Versions ==='
for c in gcc python3 docker kubectl minikube kind ab wrk hey nginx ufw iostat crontab systemctl journalctl; do
  if command -v "$c" >/dev/null 2>&1; then
    echo "[$c]"
    "$c" --version 2>&1 | head -n 2 || true
  else
    echo "$c: NOT FOUND"
  fi
done
echo '=== virtualization flags ==='
grep -E -m1 'vmx|svm' /proc/cpuinfo || echo 'vmx/svm: NOT FOUND'
echo '=== cgroup ==='
cat /proc/self/cgroup
findmnt -t cgroup2 2>/dev/null || true
