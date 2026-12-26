[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Coin Return v1

![The Coin Return v1 board](../docs/pics/coin-board-v1.jpg)

**Built and working on one payphone.** This is the board to build. One v1 runs a GTE / Quadrum payphone on an [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) v6 board: it reads the phone's coin switches and collects or returns the coins by firing the phone's coin relay (87 V, 100 ms). Other phones are untried.

It is for **loop-start** phones: lift the handset and there's dial tone. The next version, [v2](../Payphone_coin_board_v2/), adds **ground start** as an option for coin-first phones.

> ⚠️ **High voltage: up to 119 V DC, stored in a capacitor.** Read [Safety first](../docs/hardware-coin-board.md#safety-first-high-voltage) before you build or power one. It is provided as is.

## What it does

- **Talks I²C** to the main board (address 0x39, TCA9534A expander U1) over a cable to the J11 accessory header: straight to the first five v6 boards, **reversed to v6.1 and v7**.
- **Makes the relay voltage in two stages:** 5 V to 20 V (U2, MC34063), then 20 V up to 52-119 V (U3, UC3843), set by a shunt on the HV header. The voltage is stored in C1.
- **Fires the coin relay** either way: K1 picks the polarity (collect or return) and Q3 switches the pulse.
- **Reads the 5, 10 and 25 cent coin switches** (J3) through diodes D16-D19.
- **Measures** the high voltage, the 20 V rail and the firing current with an ADS1115 (U4), so the firmware can check a fire really happened.

## Files

| File | What it is |
|---|---|
| `Payphone_coin_board_v1.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project |
| `Payphone_coin_board_v1_schematic.pdf` | the schematic as a PDF |
| `jlcpcb/` | JLCPCB fab files: gerbers, BOM and placement |
| `coin_board_v1.step` | 3D model of the assembled board |

## Docs

- [Assembled board: wiring and bring-up](../docs/coin-board-v1-assembled.md): for a board that arrives built, including the cable to Analog Redial v6, v6.1 and v7
- [Build guide](../docs/build-coin-board.md): parts to order, step by step, with photos
- [Board reference](../docs/hardware-coin-board.md): connectors, settings, safety
- [Design notes](../docs/coin-board.md): how it works, pin by pin, and what the first board showed on the bench
- [Firmware](../docs/payphone-firmware.md): the Payphone tab and the Coin Return board driver

The 3D-printed mounting bracket is in `../HB-1301-B_phone_board/Mounting_bracket/` (see [its README](../HB-1301-B_phone_board/README.md)).
