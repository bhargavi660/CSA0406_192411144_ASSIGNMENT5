# A4 - Containers and Cgroups

## A4.1 Isolation
Namespaces separate process IDs, users, mounts, networking and UTS identities. Cgroups limit CPU, memory and I/O. Container images are ordered read-only layers over a writable container layer.

`lsns`, `unshare --pid --mount-proc`, `/proc/self/cgroup`, and `/sys/fs/cgroup` were checked in WSL. No isolated `unshare` or namespace mutation was executed because WSL permits this environment only through restricted operations.

## A4.2 Containers vs VMs

| Property | Container | VM |
|---|---|---|
| Start-up | Seconds | Tens of seconds or more |
| Memory | Shared OS kernel | Guest OS RAM |
| Isolation | Namespace/cgroup | Hardware-assisted guest boundary |
| Portal use | Stateless replicas | Database or host isolation |

## Alternative: separate portal and DB VMs
A VM-per-tier design improves boundary isolation but requires guest OS RAM and patching for each VM. Containers use less memory and scale faster; production database isolation can use a managed database or a dedicated VM depending on compliance.
