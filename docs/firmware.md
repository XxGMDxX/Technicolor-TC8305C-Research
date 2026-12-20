# Firmware

The audited unit reports firmware `10.E6.36.02.00`, bootloader `2.1.8_Technicolor`, DOCSIS 3.0 and PacketCable 1.5. The boot log identifies the image as `TC8305.E-10.E6.36.02.00-190722-S-FF9-D_sto.bin` and shows a 2019-07-22 build timestamp. Build metadata includes `switch53124`, `managedswitch`, `linux_on_tp1`, `dualflash`, `nandflash`, `WIFI_4331_2G_HP` and `novlan`.

Startup creates a DOCSIS CableModem WAN interface, four managed Ethernet switch LAN interfaces, Wi-Fi LAN interfaces, an eRouter forwarder and a NAT session manager. These are confirmed firmware components. The log does not demonstrate a physical RJ45 Ethernet WAN mode, an external Ethernet DHCP client or a configurable VLAN uplink.

No proprietary firmware image is redistributed here. Firmware compatibility with TC7200 or other BCM3383 devices is unproven.

