**Home** · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) · [Phones & relays](docs/phones.md) · [Hardware v1](docs/hardware-coin-board.md) · [Build v1](docs/build-coin-board.md) · [Hardware v2](docs/hardware-coin-board-v2.md) · [Build v2](docs/build-coin-board-v2.md) · [Firmware](docs/payphone-firmware.md)

<h1 align="center">
  <img src="docs/assets/logo.svg" alt="Coin Return" width="480">
</h1>

<p align="center">
  <b>Put real coins back into a real payphone.</b><br>
  An open source add-on board for <a href="https://github.com/InaccurateLabs/Analog-Redial">Analog Redial</a>: it reads a payphone's coin switches and fires its coin relay to collect or return the coins.</p>

<p align="center">
  <a href="#what-is-this">What it is</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-it-works-with">What it works with</a> ·
  <a href="#boards-and-status">Boards</a> ·
  <a href="#build-one">Build one</a> ·
  <a href="#documentation">Docs</a>
</p>

> ⚠️ **The Coin Return board makes up to 119 V DC and stores it in a capacitor: it can injure or kill.** Read [Safety first](docs/hardware-coin-board.md#safety-first-high-voltage) before you build or power one. It is provided as is.

## What is this?

Coin Return is a small circuit board that gives a coin payphone its coins back. It plugs into an [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) board, and together they run a real payphone: lift the handset, hear a message asking for coins, drop them in, and the board counts each one. When the call connects the coins are **collected** into the coin box, and when you hang up first they are **returned** to the chute, just as they were on the street.

What the board does:

- **Reads the phone's coin switches:** nickel, dime and quarter, plus a spare fourth input. Each has its own LED.
- **Fires the coin relay in either direction.** It makes the high voltage itself from 5 V: about 19 V for 12-24 V relays, up to 119 V for high-voltage ones, set by jumpers.
- **Is controlled over I²C** by Analog Redial or any other 3.3 V I²C controller. Dial tone, messages, credit and the call itself stay on the main board.
- **Works with loop-start phones today (v1).** The next version, v2, adds **ground start** as an option, for coin-first phones ([details](#boards-and-status)).
- **Checks its own work:** an optional ADS1115 measures the high voltage and the coil current, so the firmware knows the relay really fired.

It is open source (MIT license): the KiCad hardware, the firmware and these docs are all here, and meant to be modified for the phone you have.

![The Coin Return v1 board](docs/pics/coin-board-v1.jpg)

*Coin Return v1: the high-voltage supply, polarity relay and coin switch inputs.*

<p align="center">
  <a href="https://youtu.be/cJAOSn4Oe7c"><img src="https://img.youtube.com/vi/cJAOSn4Oe7c/maxresdefault.jpg" alt="Watch Coin Return running a payphone, on YouTube" width="480"></a><br>
  <a href="https://youtu.be/cJAOSn4Oe7c">Watch the video</a>
</p>

## How it works

![Coin Return block diagram](docs/pics/coin-return-overview.png)

1. The phone's **coin switches** close as each coin drops past them. The Coin Return board reads them and Analog Redial adds up the credit.
2. A two-stage boost converter makes the high voltage from the main board's 5 V, and stores it in a capacitor.
3. To **collect** or **return**, the main board tells the Coin Return board over I²C to send a short pulse of high voltage through the coin relay, in one direction or the other.
4. The high voltage never leaves the Coin Return board except on the short wires to the relay. The cable to the main board carries only 5 V, ground and I²C.

## What it works with

It is designed for **standard coin switches** and a **coin relay**, as found in many single-slot payphones.

Here is v1 in the first phone, a GTE / Quadrum, on a 3D-printed bracket (`HB-1301-B_phone_board/Mounting_bracket/`), wired to the phone's coin switches and coin relay:

![Coin Return v1 mounted in the Quadrum payphone](docs/pics/coin_board_mounted.jpeg)

**Coin switches:** plain contacts that close for a moment as a coin passes. The board reads direct coin switches like these, one per coin value.

![A payphone coin switch: three contact leaves, each pushed by an orange actuator](docs/pics/coin-switches.jpg)

**Coin relays:** the electromagnet that swings the flap under the coin hopper, to the coin box or the return chute. Which one the phone has decides the voltage:

| Relay | Type | Runs at | Found in |
|---|---|---|---|
| <img src="docs/pics/coin-relay-quadrum.jpg" width="220" alt="HD550002C coin relay in a Quadrum payphone"> | **HD550002C** (QTI): one polarized coil, collect or return by reversing the polarity | **87 V** in the phone (the Coin Return board's J14 + J7 setting) | GTE / Quadrum 120B style. **Working** |
| <img src="docs/pics/coin-relay-dual-solenoid.jpg" width="220" alt="Dual-solenoid coin relay"> | **Dual solenoid**: two coils, one to collect and one to return | **TBD** (Protel's manual says 48 V) | Protel 7000. Not tried yet |

More relays and phones will be added as they are measured. What each kind of phone needs, and the measured settings, are on [Phones & relays](docs/phones.md).

Phones that count the coins themselves (Elcotel, Protel, Intellicall and other "smart" COCOT phones) can't use the Coin Return board while their own controller is fitted: remove or bypass it first.

## Boards and status

| Board | Status |
|---|---|
| **v1** ([hardware](docs/hardware-coin-board.md), [build](docs/build-coin-board.md)) | **Working: the one to build.** It counts coins, collects and returns them on a GTE / Quadrum 120B style phone with an Analog Redial v6. No other phone has been tried. Loop start only |
| **v2** ([hardware](docs/hardware-coin-board-v2.md), [build](docs/build-coin-board-v2.md), [README](Payphone_coin_board_v2/README.md)) | **Next version, not built or tested yet.** Everything v1 does, plus ground start as an option, an on-board 3.3 V regulator, and every surface-mount part placed by JLCPCB |
| **v3** ([README](Payphone_coin_board_v3/README.md)) | In design, do not use. v2 with shorter, wider high-voltage capacitors |

**Which one does my phone need?** It depends on how the phone asks for dial tone:

- **Loop start: v1 is enough.** You lift the handset and get dial tone, like a home phone. The GTE / Quadrum phone works this way, and so does a coin phone converted to dial-tone-first.
- **Ground start: this needs v2.** A **coin-first** phone (its card says to deposit a coin before listening for dial tone) asks for dial tone by grounding one wire of the line. v2 has a detector for that and a relay that grounds the other wire, on their own terminal block (J15). It is optional: leave J15 unconnected and v2 runs a loop-start phone just as v1 does. The Analog Redial firmware for ground start isn't written yet. Background: [ground start](docs/ground-start.md).

Bought an assembled Coin Return v1? Start with [wiring and bring-up](docs/coin-board-v1-assembled.md).

**Main board:** any [Analog Redial board](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/board.md) for the Payphone tab (coin required, messages, the coin counter). The Coin Return board plugs into the **J11** I²C header on [v6](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/hardware-smd6.md) and later.

## Build one

1. **Get a board:** order **v1**. Its KiCad and JLCPCB fab files are in [`Payphone_coin_board_v1/`](Payphone_coin_board_v1/). v2's are in [`Payphone_coin_board_v2/`](Payphone_coin_board_v2/), but wait until it has been built and tested before ordering it. (The folders keep the name the project started with.)
2. **Build it:** [Build Coin Return v1](docs/build-coin-board.md) ([v2's guide](docs/build-coin-board-v2.md) is ready for when it is). It ends with the first power-up.
3. **Wire it to your phone:** [Phones & relays](docs/phones.md) says what each phone needs, and the board's coin switch and relay connectors are in the hardware reference.
4. **Set it up:** the Payphone tab in Analog Redial's web UI ([how to set it up](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/setup.md#10-payphones), [firmware notes](docs/payphone-firmware.md)). Don't have a main board yet? [Start with Analog Redial](https://github.com/InaccurateLabs/Analog-Redial#readme).

## Documentation

| Doc | Covers |
|---|---|
| [docs/phones.md](docs/phones.md) | which phones and relays work, how each reports coins, the phones measured so far |
| [docs/hardware-coin-board-v2.md](docs/hardware-coin-board-v2.md), [docs/hardware-coin-board.md](docs/hardware-coin-board.md) | the boards: safety, connectors, settings, parts |
| [docs/build-coin-board-v2.md](docs/build-coin-board-v2.md), [docs/build-coin-board.md](docs/build-coin-board.md) | step-by-step builds |
| [docs/coin-board.md](docs/coin-board.md) | how the board works: output stage wiring pin by pin, parts and PCB layout |
| [docs/payphone-firmware.md](docs/payphone-firmware.md) | the Payphone tab (coin tones, coin required, messages, log) and the Coin Return board's driver |
| [docs/protel-7000.md](docs/protel-7000.md) | the second phone, a Protel 7000: chassis, coin relay, diagnostic codes, running it with or without its own board |
| [docs/ground-start.md](docs/ground-start.md) | ground start, the option v2 adds for coin-first phones |
| [docs/keypad-adapter.md](docs/keypad-adapter.md) | the keypad adapter board (not finished) for phones whose own controller has to come out |

Also in this repo: a **Western Electric 3-slot** rotary payphone ([wiring and bring-up](Western_Electric_3-slot/WIRING.md)), working as a phone with its coins counted by their bell and gong, without a Coin Return board, the **HB-1301-B phone board** (`HB-1301-B_phone_board/`, [README](HB-1301-B_phone_board/README.md): the first phone's original board drawn in KiCad, and the 3D-printed bracket for the Coin Return board), the **instruction cards** for the phone's panels (`instruction_cards/`), and the **firmware**, which lives in the [Analog Redial repo](https://github.com/InaccurateLabs/Analog-Redial) ([`firmware/components/payphone/`](https://github.com/InaccurateLabs/Analog-Redial/tree/main/firmware/components/payphone/) and [`coinboard/`](https://github.com/InaccurateLabs/Analog-Redial/tree/main/firmware/components/coinboard/)).

## License

MIT. See [LICENSE](LICENSE). Open source hardware and software: copy it, change it, build it.

## References

- [telesfor.org payphone wiki](https://telesfor.org/payphones/doku.php?id=smart): the best single reference found. Smart (COCOT) payphones by maker ([Elcotel](https://telesfor.org/payphones/doku.php?id=smart:elcotel), [Protel](https://telesfor.org/payphones/doku.php?id=smart:protel), [Ernest](https://telesfor.org/payphones/doku.php?id=smart:ernest), [Millennium](https://telesfor.org/payphones/doku.php?id=smart:millennium)) with documents and programming, [single-slot coin-line phones](https://telesfor.org/payphones/doku.php?id=coin:1slot) and their board names, [instruction cards](https://telesfor.org/payphones/doku.php?id=cards), [locks](https://telesfor.org/payphones/doku.php?id=locks) and a [rate file tool](https://payphones.telesfor.org/ratefile/).
- Douglas A. Kerr, [Operation of traditional coin telephones](https://telesfor.org/payphones/lib/exe/fetch.php?media=coin:coin_telephone-traditional-i16.pdf) (PDF, linked from telesfor.org): how coin lines, coin relays and totalizers work.

## Other payphone projects

People keep payphones running, or put them back on a network, in many places. These are worth reading for ideas on hardware, phone service and keeping a phone legal and cheap to run:

- [PhilTel](https://philtel.org/about/): Philadelphia. Free calls within North America from refurbished payphones with coinless boards, an Asterisk server and an ATA at each site; its [docs are open source](https://github.com/philtelco/philtel-docs).
- [Futel](https://futel.net): Portland, Oregon.
- [Talk To Me](http://talktomenyc.com/): New York City.
- [RandTel](https://randtel.co/): central Vermont.
- [Good Phone Project](https://www.goodphoneproject.com/): Monroe County, New York.
- [0DIAL](https://0dial.net/): Canada.
- [OIRCT](https://oirct.org/): France.

(PhilTel's About page links to the others.)
