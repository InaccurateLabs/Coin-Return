[Coin Return](../README.md) · **Phones & relays** · [v1 reference](hardware-coin-board.md) · [Build v1](build-coin-board.md) · [Assembled v1](coin-board-v1-assembled.md) · [v2 reference](hardware-coin-board-v2.md) · [Build v2](build-coin-board-v2.md) · [Firmware](payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Phones & relays: what works with Coin Return

Which phones the Coin Return board can run, what each kind needs, and what has been measured on the ones tried so far:

| Phone | Status |
|---|---|
| [GTE / Quadrum 120B style](#gte--quadrum-120b-style-the-projects-first-phone) | **Working with Coin Return v1:** coins counted, collected and returned |
| [Western Electric 3-slot](../Western_Electric_3-slot/WIRING.md) | **Working as a phone, without a Coin Return board.** Coins are counted by their bell and gong; collect and return not tried |
| [Protel 7000](#protel-7000-the-projects-second-phone-details) | **Not working yet:** its own chassis has to be bypassed first |

Items marked **[verify]** haven't been measured.

## Payphone types

Payphones differ in how they report coins and how their coin relay is driven. The housing says little: a Quadrum is only a case, and the same case held many different boards. What matters is **what handles the coins**, and the Payphone tab's **Phone type** card asks for both, in that order ([`firmware/components/payphone/payphone_types.c`](https://github.com/InaccurateLabs/Analog-Redial/blob/main/firmware/components/payphone/payphone_types.c), see [payphone-firmware.md](payphone-firmware.md#phone-type)).

**What handles the coins** (the categories the firmware uses):

| Inside | Coins seen by | Relay worked by | [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)'s part |
|---|---|---|---|
| **Coin switches and relay wired to the Coin Return board** (own board removed or bypassed) | the Coin Return board | the Coin Return board, 19-119 V | everything: credit, messages, collect and return |
| **Smart (COCOT) board, working and programmed**: Elcotel, Protel, Intellicall, Ernest, AT&T Private Payphone, Nortel Millennium | the phone's board | the phone's board | **doesn't work with the Coin Return board**: only the line. A board that says each coin's value as it drops ("5 cents"), such as the Protel 7000 with its electronic coin validator, keeps the coins and relay to itself; to use the Coin Return board, remove or bypass it. Most need programming with their own software and a modem; an Elcotel 5 also needs a 6 V battery and line voltage for its escrow relay |
| **Coin-line totalizer** (the telephone companies' "dumb" phones: WE 1C, 1D, 2C, Gemini 4032C) | coin tones on the line (1700 + 2200 Hz) | on a real coin line, the exchange, with about ±130 V on the line; here, the Coin Return board if the relay's wires are moved to J2 (untried) | credit and messages from the tones. A coin-first board also waits for a ground start (Coin Return v2) |
| **No Coin Return board: used as a phone** (the phone's own coin parts left alone) | coin tones on the line, if the phone sends any (untried) | nobody: coins can't be collected or returned | dial tone, ringing and calls; optionally credit and messages from the tones |
| **Coinless** | - | - | nothing: a normal phone |

**Housings** in the menu, with the insides each is found with (usual first):

| Housing | Made | Insides |
|---|---|---|
| Quadrum / GTE 120B style (smart-phone housings; they differ in where the coin return lever is) | 1980s-2000s | Coin Return board, no Coin Return board, smart, coinless |
| Western Electric / AT&T single-slot (1C, 1D, 2C) | 1965-1990s | coin-line, no Coin Return board, smart (retrofits: Protel 4000/8000, Elcotel 5501), Coin Return board, coinless |
| Western Electric 3-slot (coins ring a bell and a gong, no tones) | 1920s-1960s | its own bell and gong, heard on the line |
| Nortel Millennium | 1990s-2000s | smart, no Coin Return board, coinless |
| Other, or not sure | | any; "not sure" sets nothing and shows every card |

Single-slot board names (from telesfor.org): first digit 1 wall, 2 flush, 3 electronic; letter A coin first, C coin first or dial tone first, D dial tone first, E postpay; last digit 1 rotary, 2 Touch-Tone, 3 manual. So a 1D2 is a wall-mounted, dial-tone-first, Touch-Tone phone.

Two choices have been tried: the Coin Return board, on the GTE / Quadrum phone, and the 3-slot's own bell and gong. The menu labels every other choice "untested" until a phone has been shown to work with it, and the Coin tones card carries the same label: no real phone's coin tones have been heard yet.

## Measured phones

One section per phone that has been measured. A measured phone is also a `KNOWN[]` entry in `firmware/components/payphone/payphone_types.c`, so choosing it on the Payphone tab fills in the Coin Return board's pulse and swap (when the entry has a swap). To add a phone, add a section here (and a `KNOWN[]` entry), mark anything not measured **[verify]**, and say in the last row where the numbers came from.

### GTE / Quadrum 120B style (the project's first phone)

| Item | Value |
|---|---|
| Housing | GTE / Quadrum, coin return lower right |
| Controller board | **HB-1301-B** (40-pin DIP, two CP Clare reed relays, 310 V gas tube); smart or dumb not known **[verify]** |
| Made | week 51, 1997 |
| Coin switches | passive contacts, a 4-wire Molex KK 396 cable to the Coin Return board's J3: green common, white quarter, red dime, blue nickel. Each closes for 40-95 ms per coin (nickel 44-95 ms, dime 44-51 ms, quarter about 40 ms, with up to 3 ms of chatter at first contact) |
| Coin tones on the line | not checked **[verify]** |
| Coin relay | **HD550002C** (QTI), one polarized coil, 3-wire Molex KK 396 cable (Coin Return board J2): white and green to the coil path, red not connected. About 1 k at rest, 0.1 ohm across the coil once operated |
| Relay voltage | 55 V no, 60 V yes on the bench (relay alone). **In the phone it needs 87 V** (about 67 mA through the 1.1 k coil) |
| Direction | white positive: lever left, **collect** (bench; confirm in the phone) **[verify]**; reversed: lever right, return |
| Switch-off | a contact on the white-green path opens as the relay operates, so it switches itself off |
| Coin Return board settings | relay on **J2**; J10 off; HV: **J14 + J7 (87 V)** (60 V and 78 V don't give the relay enough current with the phone's levers attached); pulse **100 ms** works (the armature moves at about 65-70 ms, seen as a dip in the coil current), 100-150 ms; swap **off**, the default (confirmed in the phone: collect and return both go the right way; on the bench alone, white positive collected, which looked like "on"); coin 4 is 0 (not fitted) |
| Tested | **yes**: collect and return in the phone, on answer and at hang-up (87 V, 100 ms) |
| Source | photos and bench tests |

### Protel 7000 (the project's second phone, [details](protel-7000.md))

| Item | Value |
|---|---|
| Housing | not recorded **[verify]** (Protel fitted the 7000 to GTE / Quadrum-style housings) |
| Controller board | **Protel model 7000** smart (COCOT) chassis, PCB marked ISS 1 26970, PRN85272: counts the coins, speaks its prompts, programmed by modem; electronic coin validator; NiCad pack inside (4.8 V when good) |
| Made | not recorded |
| Coin switches | an electronic coin validator; whether its 4-wire cable carries plain contacts the Coin Return board can read is not known **[verify]**. Protel's setup sheet: green ground, white quarter, red dime, blue nickel (the first phone's order) **[verify]**. Takes all US and Canadian coins |
| Coin relay | escrow relay, **two coils**: left collect, right return. 3-wire plug, left to right **green, red, white**: the collect coil is on white and red, the return coil also uses green. Which wire is the common: **[verify]** |
| Relay resistance | not measured yet: the readings so far (27 k each coil, 127 k green-white, 280 k green-red, drifting) were taken with the plug on the Protel board, so they include its circuit **[verify]** |
| Relay voltage | **TBD**: not measured. Protel's manual specifies an "industry standard (48V, 3-wire relay)", which its board makes from the 4.8 V pack **[verify]** |
| Coin Return board settings | relay on **J11**, common on pin 2 **[verify]**; J10 **on** (two coils) **[verify]**; HV: a 48 V relay needs **J14 alone (52 V)**: try J14 off (about 19 V) first **[verify]**; pulse and swap not known; coin 4 is 0 |
| Tested | **no** |
| Source | bench notes; Protel's Flash 7000 installation manual (FL7000IUG2.0, telesfor.org) |

Notes on the settings:

- **HV** is set by shunts, not by firmware: [coin-board.md](coin-board.md#part-1-design) Part 1, section 6 has the table. Without J14 it stays at about 19 V, for 12-24 V coils.
- **Pulse** and **Swap** are on the Payphone tab's Coin Return board card. Swap reverses which way Collect and Return drive the relay.
- **Coin 4** is the cents value of the fourth coin input (0 = only logged).

### What the GTE / Quadrum phone taught

- **The relay latches its flap down.** After a fire the white flap stays down, and the relay can't fire again while it is (its own contact is open): the firmware reports "no current (latched down?)". The next coin entering the chute pushes it back up. A stiff coin lever that wouldn't return caused the stuck-down states on the bench, and sent every coin straight to the box: it needed taking out and oiling.
- **Bench voltage isn't phone voltage.** The relay moved at 60 V on the bench, alone; in the phone, with its levers attached, it needs 87 V.
- **Too many coins jam the hopper** when released together, hence the coin limit (8 by default) on the Payphone tab.
- **The coin return lever** ("coin release") only widens the coin path to free a jam; it doesn't return the hopper's coins.
- **A reversed J3 plug** counts nickels but not dimes or quarters.
- **Marginal 3.3 V on the cable** (a bad crimp, or a clone module's small regulator) gives odd ADC readings and resets; Coin Return v2 has its own regulator for this.

### Still to find out for the first phone

- Whether the HB-1301-B board is smart (counts coins itself) or dumb (central-office controlled), and whether the phone sends coin tones on the line. It is bypassed now, so this only matters for someone running the phone on its own board.

