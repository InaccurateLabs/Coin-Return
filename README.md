**Coin Return** · [Phones & relays](docs/phones.md) · [v1 reference](docs/hardware-coin-board.md) · [Build v1](docs/build-coin-board.md) · [Assembled v1](docs/coin-board-v1-assembled.md) · [v2 reference](docs/hardware-coin-board-v2.md) · [Build v2](docs/build-coin-board-v2.md) · [Firmware](docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

<h1 align="center">
  <img src="docs/assets/logo.svg" alt="Coin Return" width="480">
</h1>

<p align="center">
  <b>Put real coins back into a real payphone.</b><br>
  An open source add-on board for <a href="https://github.com/InaccurateLabs/Analog-Redial">Analog Redial</a>: it reads a payphone's coin switches and fires its coin relay to collect or return the coins.</p>

<p align="center">
  <a href="#what-is-this">What it is</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#which-board">Which board</a> ·
  <a href="#which-payphones">Which payphones</a> ·
  <a href="#get-one-working">Get one working</a> ·
  <a href="#documentation">Docs</a>
</p>

> ⚠️ **The Coin Return board makes up to 119 V DC and stores it in a capacitor: it can injure or kill.** Read [Safety first](docs/hardware-coin-board.md#safety-first-high-voltage) before you build or power one. It is provided as is.

## What is this?

Coin Return is a small circuit board that gives a coin payphone its coins back. It plugs into an [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) board, and together they run a real payphone: lift the handset, hear a message asking for coins, drop them in, and the board counts each one. When the call connects the coins are **collected** into the coin box, and when you hang up first they are **returned** to the chute, just as they were on the street.

- **Reads the phone's coin switches:** nickel, dime and quarter, plus a spare fourth input.
- **Fires the phone's coin relay** in either direction. It makes the high voltage itself from 5 V: about 19 V for 12-24 V relays, or 52 to 119 V for high-voltage ones, set by jumpers.
- **Checks its own work:** an optional ADS1115 module measures the high voltage and the coil current, so the firmware knows the relay really fired.
- **Is controlled over I²C.** Dial tone, messages, credit and the calls themselves stay on the Analog Redial board. Any other 3.3 V I²C controller can drive it too, with your own software.

![The Coin Return v1 board, with its connectors labelled](docs/pics/Coin_Return_v1_annotated.jpg)

*Coin Return v1. The coin switches plug in at the top (J3), the coin relay on the right (J2), and Analog Redial on the left (J1).*

<p align="center">
  <a href="https://youtu.be/cJAOSn4Oe7c"><img src="https://img.youtube.com/vi/cJAOSn4Oe7c/maxresdefault.jpg" alt="Watch Coin Return running a payphone, on YouTube" width="480"></a><br>
  <a href="https://youtu.be/cJAOSn4Oe7c">Watch the video</a>
</p>

## How it works

![Coin Return block diagram](docs/pics/coin-return-overview.png)

1. Each coin closes one of the phone's **coin switches** as it drops. The Coin Return board reads them and Analog Redial adds up the credit. The coins wait in the phone's hopper.
2. To **collect** or **return** them, Analog Redial tells the board over I²C. The board boosts 5 V to the relay's voltage and stores it in a capacitor.
3. It sends a short pulse of that voltage through the **coin relay**, in one direction to collect or the other to return, and switches the high voltage off again.

The high voltage stays on the board and the short wires to the relay. The cable to Analog Redial carries only 5 V, 3.3 V, ground and I²C.

## Which board?

| Board | Status | Use it for |
|---|---|---|
| **v1** | **Built and working** on one phone, a GTE / Quadrum 120B style | **The one to build today.** Loop-start phones |
| **v2** | Next version: ordered, not built or tested yet | Loop-start phones, plus **ground start** as an option |
| **v3** | In design, do not use | v2 with one shorter, wider high-voltage capacitor |

**Loop start or ground start?** It depends on how the phone asks for dial tone:

- **Loop start (v1 is enough):** you lift the handset and get dial tone, like a home phone. The GTE / Quadrum phone works this way, and so does a dial-tone-first phone.
- **Ground start (needs v2):** a **coin-first** phone, whose card says to deposit a coin before listening for dial tone, asks for it by grounding one wire of the line. v2 can detect that, on its own terminal block (J15). Leave J15 empty and v2 runs a loop-start phone just as v1 does. The Analog Redial firmware for ground start isn't written yet. More: [ground start](docs/ground-start.md).

**You also need an Analog Redial board**, [v6](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/hardware-smd6.md) or later, which has the J11 connector Coin Return plugs into. Don't have one? [Start with Analog Redial](https://github.com/InaccurateLabs/Analog-Redial#readme), or read about it on [its Hackaday.io page](https://hackaday.io/project/206945-analog-redial-a-hackable-analog-telephone-system).

## Which payphones?

Coin Return works with phones that have **plain coin switches** and a **coin relay**, as many single-slot payphones do. Only the first phone, the GTE / Quadrum, has been tried so far.

| v1 in the GTE / Quadrum phone | Its coin switches |
|---|---|
| <img src="docs/pics/coin_board_mounted.jpeg" width="400" alt="Coin Return v1 mounted in the Quadrum payphone"> | <img src="docs/pics/coin-switches.jpg" width="400" alt="A payphone coin switch: three contact leaves, each pushed by an orange actuator"> |
| On a [3D-printed bracket](https://github.com/InaccurateLabs/Coin-Return/blob/main/HB-1301-B_phone_board/README.md) | Three contacts, each pushed by an orange finger as a coin passes |

**Coin switches** are contacts that close for a moment as a coin passes, one for each kind of coin.

**The coin relay** is the electromagnet that swings the flap under the hopper, toward the coin box or the return chute. It decides the voltage to set:

| Relay | Type | Voltage | Found in |
|---|---|---|---|
| <img src="docs/pics/coin-relay-quadrum.jpg" width="220" alt="HD550002C coin relay in a Quadrum payphone"> | **HD550002C** (QTI): one coil, with the polarity choosing collect or return | **87 V** (J14 + J7) | GTE / Quadrum 120B style. **Working** |
| <img src="docs/pics/coin-relay-dual-solenoid.jpg" width="220" alt="Dual-solenoid coin relay"> | **Dual solenoid**: one coil to collect, one to return | Not measured (Protel's manual says 48 V) | Protel 7000. Not tried yet |

**"Smart" payphones** (Protel, Elcotel, Intellicall and other COCOT phones) count the coins with their own controller. Coin Return can't run the coins until that controller is removed or bypassed.

[Phones & relays](docs/phones.md) has the measured settings, and what each kind of phone needs.

## Get one working

**With an assembled v1 board:** follow [wiring and bring-up](docs/coin-board-v1-assembled.md). There's nothing to solder.

**Building your own:**

1. **Order the v1 board** from JLCPCB, using the files in [`Payphone_coin_board_v1/`](https://github.com/InaccurateLabs/Coin-Return/tree/main/Payphone_coin_board_v1/) ([how to order](docs/hardware-coin-board.md#8-ordering-and-building)). The folders keep the name the project started with.
2. **Solder and test it** with the [v1 build guide](docs/build-coin-board.md): the parts to buy, each step with photos, and the first power-up.
3. **Connect your phone.** [Phones & relays](docs/phones.md) says what each one needs.
4. **Set it up** on the Payphone tab of Analog Redial's web page ([setup guide](https://github.com/InaccurateLabs/Analog-Redial/blob/main/docs/setup.md#10-payphones)).

## Documentation

| | Page | What's in it |
|---|---|---|
| **Coin Return v1** | [Assembled board: wiring and bring-up](docs/coin-board-v1-assembled.md) | cable, phone wiring, voltage, first power-up |
| | [Build guide](docs/build-coin-board.md) | parts to buy, soldering, tests, troubleshooting |
| | [Board reference](docs/hardware-coin-board.md) | safety, every connector and jumper, ordering |
| | [Design notes](docs/coin-board.md) | the circuit pin by pin, part values, PCB layout |
| **Coin Return v2** (not built yet) | [Board reference](docs/hardware-coin-board-v2.md), [build guide](docs/build-coin-board-v2.md) | what's new, connectors, assembly |
| | [Ground start](docs/ground-start.md) | what it is, v2's circuit, the firmware plan |
| **Payphones** | [Phones & relays](docs/phones.md) | which phones work, and measured settings |
| | [Payphone types](docs/payphone-types.md) | how each generation signals its coins; green box tones |
| | [Western Electric 3-slot](Western_Electric_3-slot/WIRING.md) | wiring one as a phone. Its coins are counted by their bell and gong, without a Coin Return board |
| | [Protel 7000](docs/protel-7000.md) | chassis, diagnostics, and bypassing it |
| **Firmware** | [Payphone firmware](docs/payphone-firmware.md) | the Payphone tab, settings and API. The code is in Analog Redial: [`payphone/`](https://github.com/InaccurateLabs/Analog-Redial/tree/main/firmware/components/payphone) and [`coinboard/`](https://github.com/InaccurateLabs/Analog-Redial/tree/main/firmware/components/coinboard) |
| **Extras** | [Keypad adapter](docs/keypad-adapter.md) (not finished), [2110V phone board](docs/2110V.md) | for phones whose own controller has to come out |
| | [Mounting bracket](https://github.com/InaccurateLabs/Coin-Return/blob/main/HB-1301-B_phone_board/README.md) | 3D-printed, for the GTE / Quadrum housing |
| | [Instruction cards](https://github.com/InaccurateLabs/Coin-Return/blob/main/instruction_cards/README.md) | editable cards for the phone's windows |

## License

MIT: see [LICENSE](LICENSE). The hardware, the docs and the [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) firmware are all open source, so copy it, change it, and adapt it to the phone you have.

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
