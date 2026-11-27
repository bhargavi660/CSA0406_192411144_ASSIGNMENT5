# A1 - Linux Components

## A1.1 Layered architecture
```mermaid
flowchart TB
  U[Users and portal process] --> S[Shell and utilities]
  S --> L[System libraries / libc]
  L --> K[Linux kernel]
  K --> P[Process scheduler]
  K --> M[Virtual memory and page cache]
  K --> V[VFS and filesystems]
  K --> D[Device drivers]
  K --> N[Network stack]
  P --> H[CPU]
  M --> H
  V --> D
  D --> R[Storage and devices]
  N --> R
```

The kernel arbitrates processes, virtual memory, file objects, devices and sockets. CFS maps runnable processes into an RB tree ordered by `vruntime`; nice values change CPU weight. The page cache accelerates file reads/writes, while swapping moves inactive anonymous memory only when pressure requires it.

## A1.2 Measurements
The real WSL/Ubuntu inventory is at `../00-environment/linux-env.txt`. `/proc/meminfo`, `/proc/self/status`, `/proc/<pid>/status`, `sysctl vm.swappiness`, `/proc/self/cgroup`, and `/sys/fs/cgroup` outputs are in `../B1/outputs/` and `../A1/outputs/`.

Comparison/pseudocode:

```text
INPUT: runnable process set
1. IF process becomes runnable
2.     Set or update its vruntime
3.     Insert process in RB tree by vruntime
4. END
5. WHILE runnable queue is not empty
6.     Select leftmost process
7.     Run for time slice based on weight
8.     Update vruntime
9.     Reinsert process
10. END
OUTPUT: scheduling decision
```

| Mechanism | Benefit | Cost / risk |
|---|---|---|
| CFS | Fair scheduling | Context-switch and accounting overhead |
| Page cache | Faster repeated I/O | Memory pressure |
| Swap | Spare capacity | Disk latency / thrashing |
| `/proc` + `/sys` | Live observability | Sampling and interface overhead |

## A1.3 FHS, VFS and permissions
FHS places binaries in `/bin`, `/sbin`, libraries in `/lib`, configuration in `/etc`, variable data in `/var`, application data in `/srv`, and temporary files in `/tmp`. VFS presents multiple filesystem implementations through a common open/read/write interface. Owner, group and others receive independent read/write/execute bits; setuid can elevate execution and `sudo` should be restricted.

## Alternative: Windows Server vs Linux

| Item | Linux | Windows Server |
|---|---|---|
| Base memory | Lower in this environment and container-friendly | Higher GUI/service baseline |
| Disk footprint | Slim image measured in B2 | Larger published base footprint |
| Automation | Shell, systemd, Ansible, low package overhead | PowerShell, WMI, WinRM |
| Licence cost | OS licence $0 for many distributions | Requires a Windows Server licence; exact edition/CAL terms vary |

Published licence comparison should be refreshed before purchase. Linux is selected here because the measured stack is Linux-native, Docker/Kubernetes tooling is mature, and the OS licence cost is lower.
