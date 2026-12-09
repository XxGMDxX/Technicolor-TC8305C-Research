# SNMP analysis

Phase 3 used PySNMP SNMPv2c GET/GETBULK only. The sanitized capture recorded 1,445 varbinds across system, IF-MIB, IP-MIB, DOCS-CABLE-DEVICE-MIB, Thomson, Broadcom and CableHome roots.

Observed interface families: `wan0`, `eth0`–`eth3`, `Hal31`, `Hal33`, `rdo0` and `wln0`–`wln8`. `ipAddrTable` and `ipAddressTable` returned address data. `ipRouteTable`, `ipCidrRouteTable`, `BRIDGE-MIB` and `Q-BRIDGE-MIB` returned zero rows. This is classified `NOT OBSERVED`, not `ABSENT`.

See [mib-map.md](mib-map.md) and the local phase-3 report used to produce the public summary.
