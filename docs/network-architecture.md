# Network architecture

The observed architecture contains a DOCSIS/cable path, BCM3383 host platform, BCM53124S switch, four Ethernet CPE ports and BCM4331 wireless interfaces. SNMP names `wan0` as `WAN-Man Interface` with type `other`; the four physical Ethernet interfaces are `eth0`–`eth3`.

This is an observation of management-plane names, not a complete datapath diagram. Standard route, bridge and Q-BRIDGE walks returned no rows in phase 3.
