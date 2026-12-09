# Technicolor TC8305C Research

[![Status](https://img.shields.io/badge/status-active%20research-blue)](research/roadmap.md)
[![Version](https://img.shields.io/badge/version-v0.3.0-informational)](CHANGELOG.md)
[![Privacy](https://img.shields.io/badge/evidence-sanitized-success)](SECURITY.md)

English documentation for independent hardware, firmware, networking and SNMP research on the Technicolor TC8305C / TC8305.E and Broadcom BCM3383 platform. See [README.es.md](README.es.md) for Spanish.

## Scope

This repository documents an ongoing investigation. It is not a firmware release, an OpenWrt port, or a claim that Ethernet WAN is supported. The project records what is confirmed on one unit, what is supported by external documentation, and what remains hypothetical.

## Known device

| Component | Identification | Confidence |
|---|---|---|
| Commercial model | Technicolor TC8305C | device evidence |
| Internal model | TC8305.E | device evidence |
| Hardware revision | 1.5 | device evidence |
| Firmware | 10.E6.36.02.00 | device evidence |
| Bootloader | 2.1.8_Technicolor | device evidence |
| SoC | Broadcom BCM3383 | device UI/SNMP; external corroboration separate |
| CPU | 600 MHz | device UI |
| RAM / flash | 128 MB / 64 MB | device UI |
| Switch | BCM53124S | device UI; datasheet capabilities are external |
| Wi-Fi | BCM4331 | device SNMP/UI |
| Ethernet | Four Gigabit CPE interfaces | device SNMP/UI |
| DOCSIS / PacketCable | 3.0 / 1.5 | device SNMP/UI |

## Architecture currently known

```mermaid
flowchart LR
  CM[DOCSIS / cable modem path] --> SoC[BCM3383]
  SoC --> Switch[BCM53124S switch]
  Switch --> LAN[eth0-eth3: four Ethernet CPE ports]
  SoC --> WiFi[BCM4331 / wln0-wln8]
  SoC --> Mgmt[wan0: WAN-Man, SNMP type other]
```

The diagram is intentionally incomplete. Standard SNMP route, bridge and Q-BRIDGE tables returned no rows in the phase-3 capture; this is not proof that equivalent internal functions do not exist.

## Current findings

- Administrative web access and diagnostic pages were identified.
- SNMP responds and PySNMP enumerated 1,445 varbinds across standard and private trees.
- Interfaces include `wan0`, `eth0`â€“`eth3`, `Hal31`, `Hal33`, `rdo0` and `wln0`â€“`wln8`.
- Four Ethernet interfaces appear as CPE ports; `wan0` appears as type `other`.
- Thomson, Broadcom and CableHome private OID branches respond.
- Ethernet WAN remains unconfirmed.
- Public TC7200/BCM3383 work is useful as reference material, not proof of firmware compatibility.

## Documentation

- [Hardware](docs/hardware.md) Â· [Firmware](docs/firmware.md) Â· [Network architecture](docs/network-architecture.md)
- [Services](docs/network-services.md) Â· [Web interface](docs/web-interface.md) Â· [SNMP](docs/snmp-analysis.md) Â· [MIB map](docs/mib-map.md)
- [BCM3383](docs/bcm3383.md) Â· [BCM53124S](docs/bcm53124s.md) Â· [Ethernet WAN](docs/ethernet-wan.md)
- [OpenWrt research](docs/openwrt-research.md) Â· [References](docs/references.md)
- [Phase 1](research/phase-01.md) Â· [Phase 2](research/phase-02.md) Â· [Phase 3](research/phase-03.md) Â· [Findings](research/findings-index.md) Â· [Roadmap](research/roadmap.md)

## Safety and compatibility

Do not flash TC7200 or other BCM3383 images onto this device. Board wiring, pinmux, boot signatures, partitions and vendor configuration may differ. All experiments must be read-only unless separately reviewed and authorized.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New evidence must be sanitized and labeled `CONFIRMED`, `DOCUMENTED`, `HYPOTHESIS`, `INCONCLUSIVE`, `NOT OBSERVED`, `PENDING`, `CORRECTED` or `DEPRECATED`.

## License status

Licensing is proposed but not finalized: original documentation is intended for CC BY 4.0 and original tools for MIT, subject to maintainer approval. Third-party code, firmware and documentation retain their original terms.

