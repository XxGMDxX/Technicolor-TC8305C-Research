# Findings index

| ID | Phase | Status | Finding |
|---|---:|---|---|
| TC8305-HW-001 | 01 | CONFIRMED | Unit reports TC8305.E, HW 1.5, BCM3383, BCM53124S and BCM4331. |
| TC8305-FW-001 | 01 | CONFIRMED | Firmware is 10.E6.36.02.00 and bootloader is 2.1.8_Technicolor. |
| TC8305-WEB-001 | 02 | CONFIRMED | Administrative pages implement gateway NAT/port-forwarding functions. |
| TC8305-SVC-001 | 02 | CONFIRMED | Port 8080 serves Mongoose HTTPd functionality. |
| TC8305-SVC-002 | 02 | PENDING | Ports 8081 and 8888 lack conclusive service identification. |
| TC8305-SNMP-001 | 03 | CONFIRMED | PySNMP read-only enumeration succeeded. |
| TC8305-SNMP-002 | 03 | CONFIRMED | Interfaces include wan0, eth0–eth3, Hal31, Hal33, rdo0 and wln0–wln8. |
| TC8305-SNMP-003 | 03 | NOT OBSERVED | Standard route, bridge and Q-BRIDGE tables returned no rows. |
| TC8305-WAN-001 | 03 | INCONCLUSIVE | Ethernet WAN was not demonstrated. |
| TC8305-BCM-001 | 03 | DOCUMENTED | BCM53124S has generic switch/IMP/VLAN capabilities. |
| TC8305-OPENWRT-001 | 03 | HYPOTHESIS | TC7200/BCM3383 source may guide offline analysis but is not a compatible firmware base. |
| TC8305-UART-001 | 05 | CONFIRMED | A readable TC8305.E boot capture was obtained at 115200 8N1 with no flow control. |
| TC8305-UART-002 | 05 | CONFIRMED | The boot log initializes `/dev/ser0` and `/dev/ser1`; physical pin mapping remains unverified. |
| TC8305-FW-002 | 05 | CONFIRMED | The boot log independently reports the expected model, firmware, bootloader and image filename. |
| TC8305-FW-003 | 05 | CONFIRMED | Startup registers four managed Ethernet switch LAN interfaces, a DOCSIS CableModem WAN interface, an eRouter forwarder and a NAT session manager. |
| TC8305-WAN-002 | 05 | INCONCLUSIVE | The log provides no evidence of a selectable RJ45 Ethernet WAN, external Ethernet DHCP client or Ethernet uplink VLAN mapping. |

