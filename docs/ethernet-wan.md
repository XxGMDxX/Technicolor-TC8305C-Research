# Ethernet WAN feasibility

## Current result: INCONCLUSIVE / NOT OBSERVED

The switch silicon is documented as capable of CPU/IMP and VLAN functions, but the audited firmware presents four RJ45-facing interfaces as Ethernet CPE. The boot log confirms four managed Ethernet switch LAN interfaces are registered with the eRouter forwarder, while the explicitly named WAN interface is the DOCSIS CableModem interface. It also confirms an eRouter forwarder and NAT session manager.

The log contains no confirmed RJ45 Ethernet WAN mode, external Ethernet DHCP acquisition, Ethernet uplink VLAN mapping or NAT rule bound to a selectable Ethernet WAN port. `wan0` is reported as `WAN-Man Interface` with SNMP type `other` and zero speed. No standard bridge or VLAN rows were returned.

Therefore, Ethernet WAN input, NAT over that input and port forwarding from an upstream Arris DMZ are not confirmed. The web interface confirms NAT/port-forwarding functions in gateway mode only.

