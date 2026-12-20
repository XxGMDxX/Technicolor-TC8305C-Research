# UART

## Phase 5 log evidence

The sanitized local capture `b.log` contains readable TC8305.E boot output at **115200 8N1 with no flow control**. The same capture includes attempts at 57600, 38400, 19200 and 9600, but the reliable BCM3383 and Technicolor boot records are from 115200.

Confirmed markers include `BCM3383A2 TP0`, Technicolor BootLoader `2.1.8`, and initialization of `/dev/ser0` and `/dev/ser1`. The log also contains an unrelated earlier ZTE U-Boot session, which was excluded.

This confirms the capture speed for the working console. It does not confirm the PCB header pinout, voltage level, connector orientation or which serial device is exposed on each physical pin. Related TC7200 documentation remains `DOCUMENTED`, not `CONFIRMED` for this unit.

