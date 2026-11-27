# B1 Notes

This task deploys a minimal Flask result portal and captures operating-system evidence. The access-log script uses the exact TODO 1 and TODO 2 commands and produces the required totals.

Real Linux process, memory, VM, disk and network commands are in `outputs/`. The access-log script matched `access_expected.txt` exactly. Cron line and manual run are captured; systemd/nginx/ufw could not be executed in WSL because systemd is not the init system and sudo packages are unavailable.

Central logging alternative: `central_logging_measure.sh` measures grep across ten simulated files versus one aggregated file. A centralized log server improves cross-server search, at the cost of storage, memory, network and deployment effort.
