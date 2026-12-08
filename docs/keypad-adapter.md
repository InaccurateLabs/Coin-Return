# Keypad adapter board (plan)

**Status: planning.** Nothing drawn or built yet. First target: the Protel 7000 payphone
([protel-7000.md](protel-7000.md)) with its Protel chassis bypassed.

## What it's for

A smart payphone's controller (the Protel chassis, for example) holds everything between the
upper housing and the line: the keypad scanning, the hookswitch circuit, the handset's speech
circuit and the ringer. Take the controller out so the coin board can run the coins, and those
jobs are left with nothing to do them. This board does them, so the phone works on an Analog
Redial line with the coin board:

```
 keypad + hookswitch + handset            coin switches + coin relay
        (DB-25 cable)                       (4-wire and 3-wire cables)
             |                                        |
     [keypad adapter] --- I2C (5-wire) --- [coin board] --- I2C --- Analog Redial J11 / J15
             |
        tip / ring (RJ11) ---------------------------------------- Analog Redial line
```

A separate board, mounted behind the keypad in the upper housing, keeps the coin board as it
is. Both share the I²C bus and could later be merged into one board.

## What it does

| Job | How | Firmware? |
|---|---|---|
| Keypad | The Protel keypad is a **plain 3 x 4 switch matrix**: 3 column wires and 4 row wires at the red-stripe end of its DB-25, one pin unused among them (philtel.org's pinout, below). Read by an I²C expander, polled about every 20 ms | yes: digits go straight into the line's dial collector, and the board plays each key's touch tone into the earpiece |
| Hook | The handset's reed switch lights the LED of an optoMOSFET (400 V class, such as AQV214 or TLP4227G), which closes the loop through the speech circuit. Analog Redial sees off-hook from the loop current, as with any phone. The reed switch itself never sees line voltage | no |
| Handset | A speech circuit between the handset and tip/ring: DC load for the loop current, earpiece and microphone coupled to the line, some sidetone | no |
| Ringer | Across tip and ring: a 1 µF 250 V film capacitor, a resistor, a bridge rectifier, a zener and a 12 V active piezo buzzer. It sounds only while the line rings, and the capacitor blocks DC, so it draws no loop current | no |
| Expander pin left over | spare keys (volume button), the coin box alarm switch, a buzzer of its own if wanted | optional |

The phone-line side (speech circuit, optoMOSFET output, ringer) follows the main board's
clearance rules: about 100 V peak while ringing, 0.8 mm from anything else.

## Parts to choose

- **Expander:** PCA9555 (16 bits, internal 100 k pull-ups), address 0x20 (A0-A2 to GND),
  clear of the main board's 0x38, the coin board's 0x39 and 0x48. Seven pins for the matrix,
  the rest spare. (The TCA9535 has no pull-ups; a TCA9534A at 0x3A would leave only one pin
  spare.)
- **I²C connectors:** two, in the coin board's pin order (1 GND, 2 SCL, 3 SDA, 4 +3.3 V,
  5 +5 V), so the cable runs main board → coin board → adapter.
- **DB-25:** female, to take the keypad cable that went into the Protel chassis (the keypad end
  is male).
- **Speech circuit:** chosen once the handset is measured. A carbon-equivalent microphone runs
  on loop current like a carbon one; an electret needs a bias circuit. A small line
  transformer (600:600) separates the handset from the line in either case.
- **RJ11** for tip and ring to Analog Redial.

## Firmware

- A driver for the expander: scan the matrix, debounce, report key down and key up.
- A setting for which line the adapter's phone is on. Digits from the keypad go into that line's
  dial collector as if heard as touch tones, and the key's tone plays into the earpiece while
  the key is down.
- The ringer needs nothing: the line's own ring drives it.

## Still to find out

1. **The rest of the DB-25:** which pins carry the hookswitch, the earpiece, the microphone, the
   volume button and any alarm switch. Protel's manual lists the hookswitch as part of the
   keypad assembly ("Protel standard w/25 pin interface").
2. **The handset:** resistance of the earpiece and of the microphone, both ways round.
3. **The coin switches:** with no power, does each coin path close a contact? If the electronic
   validator needs power to signal, the coin board needs an adaptation as well.
4. Space and mounting behind the keypad: measure the free area and the screw positions.

## Protel keypad pinout (philtel.org)

From [Use A Protel Keypad with the 2110V Coinless Board](https://philtel.org/2023/05/22/protel-keypad-2110v.html)
(2023). Its diagram shows the keypad's male DB-25 with the red-stripe end on the right; only the
last pins at that end are used. Pin numbers aren't given, so confirm with a meter:

| Pin position (from the red-stripe end) | Connects |
|---|---|
| top row, 1st | column 3 (3, 6, 9, #) |
| top row, 2nd | row 2 (4, 5, 6) |
| top row, 3rd | row 1 (1, 2, 3) |
| top row, 4th | column 2 (2, 5, 8, 0) |
| bottom row, 1st | row 3 (7, 8, 9) |
| bottom row, 2nd | not used |
| bottom row, 3rd | row 4 (\*, 0, #) |
| bottom row, 4th | column 1 (1, 4, 7, \*) |

The article's author found the pins with a continuity meter; it doesn't cover the hookswitch or
handset pins.
