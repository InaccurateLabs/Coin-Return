[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# HB-1301-B phone board (GTE / Quadrum payphone)

The **HB-1301-B** is the original main board in the project's first payphone, a GTE / Quadrum 120B style set (40-pin DIP, two CP Clare reed relays, a 310 V gas tube; date code week 51, 1997). It is bypassed now: the phone's coin switches and coin relay are wired to the Coin Return board instead (see the [project README](../README.md)).

This folder holds what was made from the HB-1301-B so the Coin Return board could be mounted in the phone: a dimensional copy of the board, and the 3D-printed bracket that fits it.

| Item | What it is for |
|---|---|
| `HB-1301-B_PCB/` | A KiCad copy of the HB-1301-B: its outline, its five M3 mounting holes and its three connectors (Molex KK 396: phone line 3-pin, coin switches 4-pin, coin return relay 3-pin), measured from the original. No circuit: it is a drawing, used to place the bracket's holes and to check that the phone's cables reach |
| `HB-1301-B_PCB/HB-1301-B_main_board.step` | The 3D model of that KiCad board, exported for Onshape |
| `Mounting_bracket/HB-1301-B_mounting_bracket.step` | The mounting bracket, exported from Onshape. It screws to the phone where the HB-1301-B mounts, and Coin Return v1 mounts on it |
| `Mounting_bracket/HB-1301-B_mounting_bracket.stl` / `.3mf` | The same bracket ready to slice and print |
| `Mounting_bracket/HB-1301-B_mounting_bracket.png` | A picture of the bracket from Onshape |
| [Onshape document](https://cad.onshape.com/documents/19b488bcd4b6d52f2a0f4c2c/w/161de73136f862d54b93454e/e/e4f100b39ab84c1771e40133) | The bracket's source design: edit it there, then export the STEP, STL and 3MF again |

![The mounting bracket in Onshape](Mounting_bracket/HB-1301-B_mounting_bracket.png)

*The bracket in Onshape: a flat plate with three cut-outs, standoffs on the back and a larger hole for the phone's mounting screw.*

![Coin Return v1 mounted in the Quadrum payphone on the bracket](../docs/pics/coin_board_mounted.jpeg)

*Coin Return v1 mounted in the phone on the bracket.*

## Still to find out

- Whether the HB-1301-B is smart (counts coins itself) or dumb (central-office controlled), and whether the phone sends coin tones on the line. It only matters for someone running the phone on its own board.
