# Investigación del Technicolor TC8305C

Documentación en español de una investigación independiente y continua sobre el Technicolor TC8305C / TC8305.E, la plataforma Broadcom BCM3383, SNMP, firmware, hardware y la viabilidad de Ethernet WAN.

Consulta el [README en inglés](README.md). El proyecto no es un firmware ni un port terminado de OpenWrt, y no afirma que Ethernet WAN esté soportada.

## Estado técnico

La unidad reporta el firmware `10.E6.36.02.00`, HW `1.5`, bootloader `2.1.8_Technicolor`, BCM3383, BCM53124S, BCM4331, 128 MB de RAM, 64 MB de flash y cuatro puertos Gigabit. SNMP enumera `wan0`, `eth0`–`eth3`, `Hal31`, `Hal33`, `rdo0` y `wln0`–`wln8`.

Los cuatro puertos Ethernet aparecen como interfaces CPE. `wan0` aparece como interfaz SNMP de tipo `other`; por ello, Ethernet WAN sigue sin confirmarse. La ausencia de filas en las tablas SNMP estándar de rutas, puentes (bridge) o VLAN no se interpreta como ausencia de esas funciones internas.

## Documentación

Consulta la documentación técnica enlazada desde [README.md](README.md), especialmente [Ethernet WAN](docs/ethernet-wan.md), [análisis SNMP](docs/snmp-analysis.md) y la [hoja de ruta](research/roadmap.md).

## Licencias

Se proponen CC BY 4.0 para la documentación original y MIT para las herramientas originales, pendientes de aprobación. Las fuentes de terceros conservan sus licencias.
