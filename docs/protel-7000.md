# Protel 7000 payphone (the project's second phone)

A smart (COCOT) payphone on a Protel model 7000 electronic chassis, bought 2026-12. It's on
line 1 of the bench fixture board ("electrical", J8). Anything not measured yet is marked
**[verify]**. The summary rows for this phone are in [../README.md](../README.md#payphone-types).

![Inside the phone: Protel chassis on the left, coin relay and coin switches on the right](pics/protel7000_inside.jpg)

*Inside the phone. The chassis is on the left: program button, upper-housing DB25, NiCad lead
(red/black), telephone line (RJ11), trigger switch (4-wire) and relay (3-wire) headers. On the
right is the QTI coin relay above the coin switches' orange fingers, with the hopper below.*

![The chassis board out of its case](pics/protel7000_board.jpg)

*The chassis board out of its case. Left: EPROM DD7018-00-69A and the Protel ASIC. Right: the
power section, with a relay, a transformer, a backup cell holder and the NiCad pack (white,
bottom right).*

> **Doesn't work with Analog Redial's coin features while its chassis is fitted.** The chassis
> counts the coins itself (its electronic coin validator; it says each coin's value, "5 cents"),
> and works the coin relay, so the coin board can't. This one's chassis also never closed the
> loop (no dial tone, \*3 loop-current test fails: its line switch T2 is never driven). The plan is
> to bypass it with a 2110V coinless phone board and a keypad adapter board (section 8).

## 1. Identification

| | |
|---|---|
| Chassis | Protel **model 7000** "Electronic Chassis" (label also reads "ISS 5" **[verify]**) |
| Board | PCB marked **ISS 1 26970**, **PRN85272** |
| Firmware | EPROM labelled **DD7018-00-69A** |
| Housing | GTE / Quadrum style (single slot, coin return lower right) **[verify]** |
| Coin relay | QTI, label reads **HD5000180P** (partly legible) **[verify]**: two coils, left collect, right return |
| Coin detection | coin switches (three orange fingers: nickel, dime, quarter) to the chassis's **Trigger switch** header. The chassis also has an **Electronic coin validator** port; whether anything is plugged into it **[verify]** |
| Ringer | **no bell**: it rings through the beeper on the chassis board (an electronic ringer). Protel sold a double-gong bell ringer assembly that mounts on the chassis |
| Power | runs from the line. The NiCad pack (4.8 V when good) charges from the line and powers the circuitry and the coin relay. The board also has a backup cell, a **3.6 V lithium LS 14250** (1/2 AA, not rechargeable), that keeps the settings and rates |

## 2. Chassis connectors

From the photo and Protel's manual (Appendix A, chassis front view):

| Label | What it is |
|---|---|
| Electronic coin validator | optional ECS II scanner or Mars MS-16 validator (only with that interface fitted) |
| Program button | enters program mode (red button) |
| Handset transmitter Lo / Hi / Med | transmit level switch: up = low, centre = high, down = medium |
| Upper housing (DB25) | the keypad, hook switch and handset, through the upper housing's cable |
| Ni-Cad battery | the pack's connector (red/black) |
| Telephone line (RJ11, "JA") | to the terminal block, and from there to Analog Redial |
| Trigger switch (4-pin) | the coin switches. Protel's setup sheet: green ground, white quarter, red dime, blue nickel (the first phone's colours) |
| Relay (3-pin) | the escrow (coin) relay: green, red, white from left to right |
| GND tab | chassis ground |

## 3. Coin relay

Two coils (left collect, right return) on three wires: **green, red, white**. The collect coil
is on **white and red**. The **green** wire goes to a microswitch that opens or closes when the
relay fires. Protel's troubleshooting notes for the 7000 say the red-green pair should go short
when the flag is raised and when the relay operates. So green-red may be a position switch that
the chassis reads, rather than a coil **[verify]**.

**Readings so far:** 27 k for each coil, 127 k green-white, 280 k green-red, all drifting while
the meter was on them. They were taken with the plug on the chassis, so they include its
circuit (a capacitor charging makes a reading drift). **To do:** unplug the 3-pin connector and
measure green-red, green-white and red-white on a low range.

**Drive voltage:** not known. The chassis has a relay and a transformer next to a large
capacitor, so it probably boosts the 4.8 V pack to a higher voltage to fire the relay, as the coin
board does for the first phone (87 V) **[verify]**. To find out, put a meter (or the scope) across
the relay plug during the diagnostic relay test (\*1 and \*2, section 5) **with a coin in**.
Expect a high voltage there.

**On the coin board** (if the chassis is bypassed):
- If the relay turns out to be two coils with a common, wire it to **J11** with the common on
  pin 2 and fit **J10**. In that mode the common is always the positive end.
- If it is one polarized coil plus a position switch, as on the first phone, use **J2**.
- It looks like G-Tel's **Elcotel 48V Dual-Solenoid Relay & Hopper** (90-12517, for GTE-style
  housings), so it is probably a 48 V relay **[verify]**. The coin board's J14 alone (no J7-J9)
  gives 52 V, the nearest setting. Start at 19 V (J14 off) with short pulses, then fit J14.

## 4. Running it on its own chassis (the easiest way)

The chassis counts the coins, speaks its prompts, works the relay and dials out. Analog Redial
only gives it a line. On the Payphone tab, set Phone type to **"Its own smart board, working and
programmed"**: that turns off Analog Redial's own coin features for the line.

1. **Replace the NiCad pack.** It read **0.6 V** (a good one reads about 4.8 V), and a pack that flat
   rarely recovers. G-Tel's 7000 manual lists a pack below 4.8 V as a cause of no dial tone.
   - **Protel 4.8 V battery** from G-Tel (payphone.com): NiMH, listed for the 310, 2000/6000,
     7000/9000 and 4000/8000 boards; Molex SL plug; 2 1/4" long, 1/2" high; $13.75 in 2026.
   - Or a generic 4.8 V pack of 4 × 1/3 AA cells (telesfor.org's size for the 7000), with the old
     pack's plug moved over. NiMH works in place of NiCad on a trickle charge from the line.
   - Then leave it on the line: others report it takes a few days to charge.
   - While you're in there, check the backup cell on the board: an LS 14250 (3.6 V lithium,
     1/2 AA), which keeps the settings and rates. Below about 3.3 V, replace it (Saft LS14250 or
     similar, with the same tabs or leads).
   - **Without the pack** it gives no dial tone (G-Tel's manual: "battery not plugged in"). While
     the new pack charges elsewhere, four AA NiMH cells in a holder, on the pack's plug, stand in.
     Don't use a bench supply: the chassis charges whatever is on that plug.
2. **Connect the line with the right polarity.** The phone checks it. If the loop current test
   (\*3, below) warbles, swap the two wires at the terminal block.
3. **Run the diagnostics** (section 5).
4. **If it says it was never initialised** (three beeps right after the 9), or a voice keeps saying
   **"Error 1"** (a RAM error, reported by philtel.org on another 7000): enter program mode and dial
   **00** + a 10-digit number + **\***. Any number will do. That loads the default configuration, with
   no computer needed.
5. **Rates.** Rates normally come from Protel's ExpressNet software by modem, after initialising
   (section 7). If the old settings are still in memory, it may just work as programmed. Check
   with a test call: dial a 7-digit number, and it should ask for money.

Things to watch on Analog Redial's line:
- **Loop current.** The AG1171 gives about 25 mA, and the phone charges its pack from the line.
  The \*3 test shows whether it sees enough.
- **Answer.** How the chassis decides a call was answered (and so collects) on a plain line is
  not known **[verify]**. Analog Redial doesn't reverse the line's polarity on answer.
- **Incoming calls.** It may answer them with modem tone after a set number of rings.

## 5. Diagnostics (Protel manual, Appendix H)

**Entering:**
1. Open the housing to reach the program button.
2. With the handset on hook, press and hold the program button.
3. Still holding it, lift the handset.
4. Wait for one beep, then release the button.
5. Dial **9** (pause) **0** (pause) **2** (pause).

**Three beeps right after the 9** mean the phone hasn't been initialised: initialise it (section 7),
then try again.

| Test | How | Pass | Fail |
|---|---|---|---|
| Keypad | press each key except \* | each key is read back | |
| Coin recognition | drop coins | each coin is announced | |
| Escrow relay, refund | drop a coin, dial **\*1** | voice says "Refunding", coin returns | two beeps |
| Escrow relay, collect | drop a coin, dial **\*2** | the coin is collected | two beeps |
| Alarm switch | open the coin box, vault door or upper housing | a tone | |
| Loop current | dial **\*3** | voice says "Thank you" | warble: tip and ring reversed, or no loop current seen |
| Coin ground (coin lines only) | drop a coin, dial **\*4** | coin collected or refunded | two beeps |
| Exit | dial **\* #** | three beeps | |

telesfor.org notes that on some 7000s the relay test runs the other way round (\*1 collects, \*2
refunds). Write down which way this phone goes.

**Operational test** (the manual's, after the diagnostics, with the coin box out):
1. Lift the handset and listen for dial tone.
2. Press **#** three times. The volume should change on the first two presses and return to normal on the third.
3. Dial a local 7-digit number. Deposit the price less 10¢, wait for the "10¢ more" prompt, then
   deposit 10¢. When it's answered and you hang up, the coins should be collected.
4. Dial again, deposit the full price, and hang up at once. The coins should be refunded.

**Useful service codes** (in program mode: press the button, lift the handset, release at the beep):
- **\* # 3**: reads back the phone's number, then calls the computer.
- **\* # 6**: says the date and time of the last successful update.
- **\* # 2** (reporting command, off hook): calls the computer.
- **2**, then hang up: clears flags such as "signal unit bad".

## 6. Resetting

- **Soft reset, to the defaults:** program mode, then **00** + any 10-digit number + **\***. This
  needs no computer.
- **Full reset (memory cleared):** unplug the line, the 4.8 V pack and the LS 14250, and leave it
  for a few minutes. The settings live in battery-backed RAM, so this clears them, along with any
  firmware update the phone took by modem (it goes back to the EPROM's DD7018). Then refit both
  batteries, connect the line, and do the soft reset.

## 7. Initialising and programming (needs a computer and a modem)

From Protel's sheet "How to initialize a Protel phone" and the manual (section "Initializing the Phone").
In program mode:

| Dial | Does |
|---|---|
| **00** + 10-digit number + **\*** | sets the payphone's number (plain business line, "B1") |
| **01** + 10-digit number + **\*** | the same, for a coin line |
| **25** + the computer's number + **\*** | the number the phone calls for downloads |
| **28 01 01 00 24 \*** | if the computer calls the phone |
| **1861 \*** | 1200 bps FSK (if the computer is set to 1200) |
| **946** | only in a Protel Ascension housing |
| **\* # 3** | reads back its number and calls the computer for a download |

Hang up after it reads its number back. The phone then calls the computer for its rates and options.

Keypad register codes from a user's programming sheet on telesfor.org. They're from one phone,
so treat them as examples:
- **1371 \***: sets register 137 to 1.
- **13301 \***: 1200 baud.
- **293 1111 \***: coin box security code.

The software is ExpressNet III (MS-DOS); default login PROTEL / PROTELX3. It needs a real
analog line or a line emulator: telesfor.org reports a VoIP adapter connects and then drops.
Whether two Analog Redial lines can carry the modem call **[verify]**.

## 8. Bypassing the chassis (if it can't be made to work)

Without the chassis the phone has no electronics of its own. The keypad, hook switch and handset
reach the chassis only through the upper-housing DB25, and it's the chassis that makes the
touch tones, the hybrid and the ringer. To use the phone without it:

1. **Handset, hook switch and keypad.**
   - Trace the DB25 pinout. The keypad is a plain 3 x 4 row/column matrix on seven pins at the
     red-stripe end (philtel.org's pinout, in [keypad-adapter.md](keypad-adapter.md)); the
     hookswitch and handset pins are still to find.
   - The plan: a 2110V coinless phone board (G-Tel, $29) as the phone circuit, with a keypad
     adapter board between it and the keypad: [keypad-adapter.md](keypad-adapter.md).
   - Wire the parts to an ordinary phone's circuit: a cheap touch-tone phone's board (network and
     DTMF dialler) is the simplest.
   - Its tip and ring then go to Analog Redial.
2. **Coins:** the trigger switch's 4-wire cable to the coin board's **J3**, if the switches are
   plain contacts, which the orange fingers suggest **[verify]**.
3. **Coin relay:** to the coin board, as in section 3.
4. **Ringer:** none. Pick a donor phone with an electronic ringer (a piezo sounder on its board) and
   mount it in the housing, or fit a bell (see below).

A working chassis doesn't help here: it owns the coin switches, the relay and the voice prompts
(set with ExpressNet and a modem, not from the keypad), so the coin board can't run the coins
while it's fitted. With the chassis, Analog Redial only gives it a line ("Its own smart board" in
the Payphone tab).

## 9. A ringer

The phone has no bell: the chassis rings through the beeper on its board, so it only rings while
the chassis works. Analog Redial rings the line at 20-30 Hz, so any bell ringer that works on a
real line will work here:
- Protel's double-gong **bell ringer assembly** for the 7000 chassis.
- Any phone's bell ringer (for example from a Western Electric 500/2500) wired across tip and ring
  **through a capacitor** (1 µF on Analog Redial, 0.47 µF traditional, 2.2 µF for a quiet bell; 250 V, non-polarised). Without the capacitor the coil
  would draw loop current.
- Mount it in the lower housing. On the bench, ring line 1 from the Diagnostics page.

## 10. Sources

- telesfor.org, [Protel](https://telesfor.org/payphones/doku.php?id=smart:protel) and its
  [documents](https://telesfor.org/payphones/doku.php?id=smart:protel:docu): the Flash 7000
  installation manual (FL7000IUG2.0), the init sheet, a keypad programming sheet, ExpressNet.
- philtel.org, [Fixing a Protel payphone, part 1](https://philtel.org/2022/06/27/fixing-a-protel-pt1.html):
  a 7000 brought back with a new battery, a new keypad and initialisation.
- G-Tel (payphone.com): [Protel 4.8 Volt Battery](https://payphone.com/Protel-4.8-Volt-Battery.html),
  [Protel 7000 refurbished board](https://payphone.com/Protel-7000-Refurbished-Board.html),
  [310/7000 instruction manual](https://payphone.com/files/attachments/17424/310-7000%20Instruction%20Manual-Version3.3.pdf).

## 11. Log

- **2026-12-06:**
  - Connected to the fixture board's line 1.
  - NiCad pack 0.6 V. With the handset up, a quiet beep about once a second (likely the chassis's own sound, not Analog Redial's).
  - The fixture logged one off-hook and its off-hook alert, then on-hook.
  - Relay readings taken in circuit (section 3).
