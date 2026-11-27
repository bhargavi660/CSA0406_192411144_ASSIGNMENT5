# A3 - Virtualisation

## A3.1 Hypervisor types
Type-1 runs directly on host hardware. Type-2 runs inside a host OS and is useful for development. Full virtualisation is hardware-assisted; paravirtualisation exposes explicit hypervisor interfaces. The real WSL `/proc/cpuinfo` contains `vmx`, and `lscpu` reports Microsoft as the hypervisor vendor. Evidence: `../00-environment/linux-env.txt`.

| Type | Isolation | Overhead | Use |
|---|---|---|---|
| Type 1 | Strong | Low | Production |
| Type 2 | Host-dependent | Higher | Lab/desktop |

## A3.2 Benefits and costs
VMs provide isolation, consolidation, snapshots and migration, but require RAM for guest OS, virtualisation overhead and possible licences.

## Alternative: VirtualBox vs KVM
VirtualBox is a type-2 hypervisor and adds host-OS memory/driver cost. KVM is a type-1-style Linux hypervisor integrated with the kernel. VirtualBox is acceptable for CPU-light teaching labs; KVM is more suitable for production, especially for I/O-bound database workloads. VM alternatives remain NOT EXECUTED in this environment because nested VM startup was not attempted with a separate hypervisor manager.
