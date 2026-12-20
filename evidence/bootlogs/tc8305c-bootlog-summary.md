# TC8305C boot log summary

This file is a sanitized summary of the local `b.log`. The raw capture is intentionally excluded because it contains device identifiers, local addresses and other environment-specific values.

## Confirmed observations

- A readable TC8305.E boot sequence is present at 115200 8N1 with no flow control.
- The console reports BCM3383A2 TP0 and Technicolor BootLoader 2.1.8.
- The reported model is TC8305.E, hardware revision 1.5, firmware 10.E6.36.02.00 and bootloader 2.1.8_Technicolor.
- The image name is `TC8305.E-10.E6.36.02.00-190722-S-FF9-D_sto.bin`.
- The startup sequence initializes `/dev/ser0` and `/dev/ser1`.
- The firmware registers four managed Ethernet switch LAN interfaces.
- The explicitly named WAN interface is the DOCSIS CableModem interface.
- An eRouter forwarder and NAT session manager are created.
- Mongoose listens on TCP port 8080 during startup.

## Ethernet WAN conclusion

The capture does not show a selectable RJ45 Ethernet WAN mode, an external Ethernet DHCP client, an Ethernet uplink VLAN mapping or a NAT rule bound to a physical Ethernet uplink. This is `INCONCLUSIVE`, not proof that hidden firmware code is absent.

## Exclusions and limits

The beginning of the capture contains an unrelated ZTE U-Boot session and is not evidence about the TC8305C. The summary does not publish MAC addresses, serial numbers, credentials, cookies, SSIDs, public addresses or raw log lines.

