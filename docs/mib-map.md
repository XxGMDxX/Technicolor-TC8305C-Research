# MIB map

| Family | Root | Phase-3 result | Notes |
|---|---|---:|---|
| IF-MIB | `1.3.6.1.2.1.2.2` / `.31.1.1` | 656 varbinds | Interface tables; read-only queries used |
| IP-MIB | `1.3.6.1.2.1.4` | address/ARP observed | Route tables returned no rows |
| BRIDGE-MIB | `1.3.6.1.2.1.17` | 0 | Not observed through standard tree |
| Q-BRIDGE-MIB | `1.3.6.1.2.1.17.7` | 0 | Not observed through standard tree |
| Thomson | `1.3.6.1.4.1.2863` | 202 | Private branch responds; exact private leaf names not asserted |
| Broadcom | `1.3.6.1.4.1.4413` | 377 | Private branch responds; product-specific MIB attribution pending |
| CableHome | `1.3.6.1.4.1.4491.2.4` | 175 | Public J.192 family; exact firmware mapping remains partial |

The project stores OIDs and observed ASN.1 types in sanitized evidence. It does not publish credentials or private values.
