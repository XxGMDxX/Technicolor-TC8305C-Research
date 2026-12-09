# AGENTS.md

## Mission

Maintain an evidence-based public research repository for the Technicolor TC8305C / TC8305.E, BCM3383, BCM53124S and related networking/firmware questions. This is ongoing research, not a finished firmware project.

## Ground truth

Separate device-confirmed observations from external documentation and hypotheses. Preserve contradictions and corrections. Never infer Ethernet WAN from generic switch silicon capability.

## Finding states

Use `CONFIRMED`, `DOCUMENTED`, `HYPOTHESIS`, `INCONCLUSIVE`, `NOT OBSERVED`, `PENDING`, `CORRECTED`, and `DEPRECATED`. Every significant finding should include ID, phase, date, component, evidence, source and limitations.

## Privacy

Before every commit, scan for credentials, cookies, tokens, serial numbers, MAC addresses, public IPs, SNMP engine IDs, SSIDs, private hostnames and proprietary dumps. Do not publish raw HTML, logs, compressed captures, firmware images, NAND/SPI dumps or configuration files unless sanitized and legally redistributable. Keep sensitive originals outside this repository.

## Required update workflow

1. Check the remote repository state and synchronize existing changes.
2. Read this file and `research/roadmap.md`.
3. Inspect new evidence and compare it with prior phases.
4. Record findings and contradictions.
5. Update phase documents, findings index, roadmap, both READMEs and CHANGELOG.
6. Verify links, references, JSON and privacy.
7. Create descriptive Conventional Commits.
8. Publish through the authorized GitHub integration.
9. Verify the remote branch, commit and release.

Do not delete prior results without recording the reason. Do not modify the physical device, perform SNMP SET, bypass authentication or flash firmware as part of documentation maintenance.

## Commit style

Use research-oriented Conventional Commits, for example `research: add phase 3 SNMP enumeration`, `docs: update Ethernet WAN feasibility`, `chore: sanitize diagnostic evidence`.
