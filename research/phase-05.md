# Phase 5 — UART and boot log analysis

## Scope

The complete local `b.log` was reviewed for console speed, firmware identity, startup architecture and Ethernet WAN evidence. The raw log remains private.

## Results

| Finding | Status | Evidence |
|---|---|---|
| Working console speed | CONFIRMED | Readable BCM3383 and Technicolor boot records at 115200 8N1, no flow control |
| Firmware identity | CONFIRMED | TC8305.E, HW 1.5, firmware 10.E6.36.02.00 and bootloader 2.1.8_Technicolor |
| Image metadata | CONFIRMED | TC8305.E image filename and 2019-07-22 build timestamp |
| Ethernet architecture | CONFIRMED | Four managed Ethernet switch LAN interfaces added to the eRouter forwarder |
| WAN architecture | CONFIRMED | DOCSIS CableModem interface initialized as the named WAN interface |
| NAT subsystem | CONFIRMED | NAT session manager initialization observed |
| RJ45 Ethernet WAN | INCONCLUSIVE | No selectable Ethernet uplink, external Ethernet DHCP client or uplink VLAN mapping in the capture |

## Interpretation

The firmware is an eRouter gateway with a DOCSIS WAN path and four switch LAN paths. The boot log strengthens the conclusion that the physical RJ45 ports are LAN-side in the observed firmware configuration. It does not prove that undocumented or disabled code paths are impossible.

## Privacy

No raw log, MAC address, serial number, credential, cookie, SSID, public address or local lease data is included in the repository.

## Remaining work

PCB pinout, UART voltage, bootloader interaction, firmware extraction and any controlled Ethernet-port experiments remain pending.

