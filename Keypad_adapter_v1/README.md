# Keypad adapter v1 (not finished: do not use)

> ⛔ **Schematic and placed parts only: the PCB isn't routed, and it hasn't been ordered or
> built.** The keypad pins come from philtel.org and haven't been checked on a real phone yet.

For a smart payphone (a Protel 7000, for example) whose own controller has to come out so the
coin board can run the coins: this board connects the phone's keypad (DB-25), hookswitch and
handset to an off-the-shelf 2110V coinless phone board, which then is the telephone on an
Analog Redial line.

Full description, pinouts and what still has to be measured:
[docs/keypad-adapter.md](../docs/keypad-adapter.md). The 2110V board it plugs into:
[docs/2110V.md](../docs/2110V.md).

| File | What it is |
|---|---|
| `Keypad_adapter_v1.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | the KiCad project |
| `Keypad_adapter_v1_schematic.pdf` | the schematic as a PDF |
