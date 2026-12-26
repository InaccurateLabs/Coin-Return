[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Coin Return v3

> ⚠️ **Not finished, do not use.** This is [v2](../Payphone_coin_board_v2/) with C1 and C9 swapped to a bigger-diameter, shorter capacitor. The parts are not yet re-placed or re-routed, there are no fab files, and nothing has been built.

## What changes from v2

- **C1 and C9:** Chemi-Con **EKXJ201ELL121ML20S** (120 µF, 200 V, 16 mm can, 7.5 mm lead spacing, 21.5 mm seated height) instead of v2's EKXJ201ELL121MJ40S (10 mm, about 41.5 mm tall). The footprint is `Capacitor_THT:CP_Radial_D16.0mm_P7.50mm`, with the part number in the schematic's `MPN` field. The two cans need about 17 mm between centres.
- **To do:** place and route C1 and C9 (they still sit at v2's positions, so DRC reports courtyard overlaps and HV clearance errors there), then re-run DRC and the schematic parity check.

## Other open items carried over from v2

- J1/J6 pin order and J1 type: v3 was copied before v2's J1 changed (v2 now fits a vertical B5B-XH-A turned 180°, so J1 is 1 GND ... 5 +5 V and the cable is a reversed one). Decide what v3's J1 should be; see [v2's README](../Payphone_coin_board_v2/README.md).
- J3's footprint errata from v1 still applies.
