[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Keypad adapter v1 (not finished: do not use)

> ⛔ **Routed and ordered, but not built or tested yet.** The keypad pins come from philtel.org and haven't been checked on a real phone yet.

For a smart payphone (a Protel 7000, for example) whose own controller has to come out so the Coin Return board can run the coins: this board connects the phone's keypad (DB-25), hookswitch and handset to an off-the-shelf 2110V coinless phone board, which then is the telephone on an [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) line.

Full description, pinouts and what still has to be measured: [docs/keypad-adapter.md](../docs/keypad-adapter.md). The 2110V board it plugs into: [docs/2110V.md](../docs/2110V.md).

| File | What it is |
|---|---|
| `Keypad_adapter_v1.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project |
| `Keypad_adapter_v1_schematic.pdf` | the schematic as a PDF |
