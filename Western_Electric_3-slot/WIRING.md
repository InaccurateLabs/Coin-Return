[Coin Return](../README.md) · [Phones & relays](../docs/phones.md) · [v1 reference](../docs/hardware-coin-board.md) · [Build v1](../docs/build-coin-board.md) · [Assembled v1](../docs/coin-board-v1-assembled.md) · [v2 reference](../docs/hardware-coin-board-v2.md) · [Build v2](../docs/build-coin-board-v2.md) · [Firmware](../docs/payphone-firmware.md) · [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial)

# Western Electric 3-slot payphone: wiring and bring-up

The goal is to get the phone working as a plain rotary phone on an [Analog Redial](https://github.com/InaccurateLabs/Analog-Redial) line, then add a ringer, then a coin relay.

![Wiring diagram](wiring-diagram.png)

<img src="3-slot-inside.jpg" width="480" alt="The opened Western Electric 3-slot payphone: induction coil at the top, hookswitch on the right, coin hopper at the bottom">

*The back half with the front removed. The 101A coil is at the top, the hookswitch contacts are on the right, and the coin hopper is at the bottom.*

The phone has a 101A induction coil and a 452B capacitor in place of the external subscriber set. The wiring was traced from photos and matches the standard Western Electric 302 circuit, so confirm it with a meter as you go.

## The coil's terminals

As mounted, the coil is upside down. Looking at the phone:

| Position | Terminal | Wire there now | Goes to |
|---|---|---|---|
| Top left | C | green | capacitor |
| Top right | GN | orange cloth | hookswitch GN |
| Lower left (two joined screws) | L1 | slate | hookswitch R; **the spare screw takes the phone line** |
| Lower right | R | red and white | handset (microphone and receiver) |
| Bottom (two joined screws) | L2 / Y | nothing | **the loose red lug and the other side of the phone line** |

| The coil as mounted, with the hookswitch below | The coil's markings |
|---|---|
| <img src="3-slot-coil-hookswitch.jpg" width="400" alt="The 101A coil above the hookswitch contacts, with the loose red lug between them"> | <img src="3-slot-coil-closeup.jpg" width="400" alt="Close-up of the 101A induction coil, turned so its L2 and Y markings read upright"> |
| The loose red lug is just below the coil's left side | Turned upside down from how it's mounted, so the lettering reads the right way up |

## Checklist

Do steps 1 to 4 with no phone line connected.

### 1. Before changing anything

- [ ] Photograph the wiring.
- [ ] Check that no bare lug or loose strand touches the metal case.

### 2. Check the wiring (meter on continuity, front half off)

- [x] Loose red lug to hookswitch **Y**: beeps.
- [ ] Coil **L1** to hookswitch **R**: beeps.
- [ ] Coil **GN** to hookswitch **GN**: beeps.
- [ ] Hookswitch **BBX** to **BB**: beeps.
- [ ] **BK post** (the bracket screw with green, yellow and black) to the front half's **BKX** finger, front fitted or using the slate wire's far end: beeps.
- [ ] **Y** to **SL**: open with the handset hung up, beeps with it lifted.
- [ ] **GN** to **BBX**: open with the handset hung up, beeps with it lifted.

### 3. Check the coil and capacitor

- [ ] Coil: L1 to R, R to GN, and GN to C each show a low resistance. None is open.
- [x] Capacitor: lift the green wire off **C**, short the capacitor's two leads together for a second, then measure it on the capacitance range. Measured: **5 µF** (no published value found for the 452B; an old leaky capacitor can read high, so do the ohms check below too).
- [ ] Capacitor on the highest ohms range: the reading climbs toward open. A steady low reading means it's shorted: replace it.
- [ ] Put the green wire back on **C**.

### 4. Make connection 3

- [x] Put the loose red lug on either **L2 / Y** screw.
- [ ] Front half still off: add two temporary clip leads that stand in for the dial, **SL to the BK post** and **BB to W**.
- [ ] Measure **L1 to L2**: open with the handset hung up. Lifted, it reads a resistance that jumps around when you blow into or tap the microphone.
- [ ] If it reads open when hung up and not a dead short when lifted, go on.

### 5. Connect the phone line (connections 1 and 2)

- [ ] Unplug the cord from Analog Redial. Wire the cord's middle pair (usually red and green) to **L1** and **L2 / Y**. Polarity doesn't matter.
- [ ] Plug it in with the handset hung up. The board shows the line on hook.
- [x] Lift the handset: the board shows off hook, and you hear dial tone. (Silent until a 1 was dialed: see the table below.)
- [ ] Talk: you hear yourself faintly in the receiver.

Don't touch the terminals while the line is plugged in: ringing puts about 90 V peak on them.

### 6. Fit the front half and dial

- [ ] Unplug the line, remove both clip leads, and fit the front half so its fingers meet the springs.
- [ ] Plug in and lift the handset: dial tone again.
- [x] Dial: the dial tone stops and the board reads the right digits (321 rang the other line, 211 recorded).
- [ ] Drop a coin: you should hear the bell or gong in the receiver.

### If something doesn't work

| Symptom | Look at |
|---|---|
| Never goes off hook | Red lug to Y, then the Y to SL hookswitch contact, then the microphone (a dead one breaks the loop: short its red and black to test) |
| Worked with clip leads, dead with the front on | The spring fingers for SL (upper Y) and BKX, or the dial pulse contact: clean them |
| Off hook, but silent | GN to BBX contact, BB to W through the dial, the receiver |
| Silent until you turn the dial | A dirty dial contact. Turning it wipes the contact: exercise the dial, then clean the BB to W contact and the pulse contact between SL and BKX |
| No dial tone after cleaning the hookswitch | A contact blade got bent: ease it back until Y to SL closes with the handset lifted |
| Always off hook | L1 and L2 shorted, or a lug touching the case |
| Dial tone, but dialing does nothing | Dial pulse contact between the front's Y and BKX |
| Weak or hollow sound | Capacitor, or a tired carbon microphone (tap it) |

## Coin sound pickup

The coins strike a bell and a gong in the front half. A pickup next to them (the brass button with two brown wires) should put that sound on the line. In Western Electric's circuit it runs in series with the coin chute's electromagnet: finger **R**, terminal **E**, electromagnet, terminal **A**, pickup, finger **BKX**. That is how the diagram above draws it.

In this phone's photos both brown wires end at **A** and **E**, and nothing runs from there to the **R** and **BKX** fingers, so the pickup looks disconnected. Unplug the phone line for all of this.

| The coin chute, inside the front half | The five contact fingers |
|---|---|
| <img src="3-slot-coin-chute.jpg" width="400" alt="The coin chute with its electromagnet at the top, the round pickup on the left, the bell on the right, and terminals A and E below"> | <img src="3-slot-contact-fingers.jpg" width="400" alt="Terminals A and E with brown and green wires, above five contact fingers"> |
| Electromagnet at the top, pickup (round, with brown wires) on the left, bell on the right, terminals **A** and **E** below | Top to bottom: **W**, **Y** (yellow), **BB** (blue), **R** (red) and **BKX** (two black wires) |

*Both photos were taken before the changes below.*

- [x] Add the missing wire from terminal **E** to finger **R** (red-white in the original, orange-white here).
- [x] Take the brown wire off **E**. Measure from it to terminal **A**: this is the pickup alone. Measured: **22.5 Ω**.
- [x] Measure **A** to **E**: the electromagnet alone. Measured: **96 Ω**.
- [x] Find the right finger for the brown wire: the bottom one of the five, with the **two black wires**, next to the red one. It reads near 0 Ω to the **Y** finger (yellow wire) with the dial at rest, and opens in pulses as the dial returns.
- [x] That finger reads **open to the case**.
- [x] Connect the freed brown wire to that finger's screw.
- [x] Measure the case to **L1**, **L2 / Y** and the **BK post**: all open. The case must never be part of the phone circuit, because ringing puts about 90 V peak on the line.
- [ ] Route the new wires clear of the case and the coin path.
- [x] Plug in, lift the handset, dial 211 and drop a coin: the bell is in the recording (a nickel rings at 1184 Hz), though too quiet to notice in the receiver.

## Later: ringer

- [ ] Connect a ringer in series with a 1 µF, 250 V or higher film capacitor, from **L1** to **L2 / Y**. It stays across the line, ahead of the hookswitch.
- [ ] Mount it in the coin box compartment, which leaves the coin relay's place free.

## Later: coin relay

- [ ] Find a 233-type coin relay, ideally with its hopper and trigger.
- [ ] Wire its coil to the Coin Return board only, not to the phone line. The older two-coil Western Electric relays need at least 60 to 70 V DC and at most 110 V. Positive collects and negative refunds, as wired in the original phone.
- [ ] Leave the relay's dial-shorting contacts (1 and 2) unconnected, or the dial won't work until a coin drops.
- [ ] The hopper trigger contact closes when a coin is waiting, so it can serve as a coin-present input.

## Sources

- [101A coil terminal markings](https://www.oldphoneshop.com/products/western-electric-101a-induction-coil.html)
- [230-type coin collector wiring](https://telephonecollectors.info/index.php/browse/technical-library/western-electric-1/coin-collectors/14781-coin-collectors-230-type) and [302 subset wiring](https://telephonecollectors.info/index.php/browse/technical-library/western-electric-1/subscriber-s-sets/2155-subscriber-s-sets-302subset-tl)
- [Coin relay voltages](https://mvtelonline.appspot.com/items/Articles/6261499903344640)
- [A 233G with its network and ringer in the coin box](https://thompdale.com/payphone/payphone.htm)
- [Northern Electric 233 with its relay refitted and the ringer moved to the coin box](https://www.islandregister.com/phones/ne233.html)
