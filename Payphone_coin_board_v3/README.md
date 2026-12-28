[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Coin Return v3

> ⚠️ **Not finished, do not use.** This is [v2](../Payphone_coin_board_v2/) with C1 and C9 replaced by one shorter, wider capacitor. The layout isn't finished, there are no fab files, and nothing has been built.

## What changes from v2

- **C1:** one 220 µF 200 V capacitor (18 mm can, 25 mm tall, 26.5 mm at most, 7.5 mm lead spacing) instead of v2's two 120 µF ones (C1 and C9, 10 mm, about 41.5 mm tall). C9 is removed. The footprint is `Capacitor_THT:CP_Radial_D18.0mm_P7.50mm`, as on v1. See [Parts](#parts) for which one to order.
- **To do:** finish routing the HV track around C1, refill the zones, then re-run DRC and the schematic parity check.

## Parts

C1 has two sources. Both fit the same footprint. The KiCad files use the JLCPCB part.

| Ref | Value | If JLCPCB solders it (default) | If you order locally and hand-solder it |
|---|---|---|---|
| C1 | 220 µF 200 V, 18 × 25 mm, 7.5 mm leads | LCSC [C410335](https://jlcpcb.com/partdetail/C410335), Chemi-Con EKXG201ETD221MM25S | DigiKey [UCS2D221MHD1TN](https://www.digikey.com/en/products/detail/nichicon/UCS2D221MHD1TN/4332913), Nichicon |

If you hand-solder C1, leave it off the JLCPCB order (untick it in the BOM and placement files). It's **polarized**: the stripe goes to the GND pad. The other parts are the same as [v2's](../docs/build-coin-board-v2.md#3-parts-to-buy).

## Other open items carried over from v2

- J1/J6 pin order and J1 type: v3 was copied before v2's J1 changed (v2 now fits a vertical B5B-XH-A turned 180°, so J1 is 1 GND ... 5 +5 V and the cable is a reversed one). Decide what v3's J1 should be; see [v2's README](../Payphone_coin_board_v2/README.md).
- J3's footprint errata from v1 still applies.
