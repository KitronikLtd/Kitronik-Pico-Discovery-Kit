# Pico 2 versions of the button experiments

The experiments in the main folder, and in the Discovery Kit book, wire each button from a GPIO pin to **3.3V** and use the Pico's internal **pull-down** resistor.

On the **Raspberry Pi Pico 2** (RP2350 chip) this doesn't work reliably. Because of a chip fault listed as **RP2350-E9** in the RP2350 datasheet, an input using the internal pull-down can latch HIGH after the first press and stay there. The button then appears permanently pressed.

The files in this folder avoid the problem by using the internal **pull-up** resistor, with each button wired from the GPIO pin to **GND**. They also work on the original Pico (RP2040), so you can use them on either board.

Experiment 1 doesn't use a button and needs no changes. Use the version in the main folder.

## Wiring change

Build each circuit as shown in the book, then make this one change:

> Move the button's wire that goes to the **3.3V** rail so that it goes to the **GND** rail instead.

The wire from the button to the GPIO pin stays where it is.

Check that the GND rail on your breadboard is connected to one of the Pico's GND pins. If your circuit also has a resistor from the button's GPIO pin to GND (an external pull-down), remove it. It would hold the pin low and make the button look pressed all the time.

| Experiment | Buttons | GPIO pins | Change |
|---|---|---|---|
| 2 | 1 | GP0 | Move the button's 3.3V wire to GND |
| 3 | 1 | GP0 | Move the button's 3.3V wire to GND |
| 4 | 2 | GP0 (A), GP1 (B) | Move both buttons' 3.3V wires to GND |
| 5 | 2 | GP0 (A), GP1 (B) | Move both buttons' 3.3V wires to GND |
| 6 | 1 | GP0 | Move the button's 3.3V wire to GND |
| 7 | 2 | GP0 (A), GP1 (B) | Move both buttons' 3.3V wires to GND |

LEDs and the buzzer are wired exactly as in the book.

## Code changes

With a pull-up the pin reads **1 when the button is released** and **0 when it is pressed**, which is the opposite of the book. Each file changes in these ways:

- `machine.Pin.PULL_DOWN` becomes `machine.Pin.PULL_UP`.
- Interrupts trigger on `machine.Pin.IRQ_FALLING` (the pin dropping to 0 on a press) instead of `IRQ_RISING`.
- Code that reads the button directly uses `not Button.value()`, so pressed still means `True`.

Experiments 4 and 6 also have small extra changes:

- **Experiment 4** checks the buttons in the main loop instead of using interrupts. It detects each new press and pauses 20 ms between checks, so contact bounce doesn't change the frequency several times per press.
- **Experiment 6** keeps the beep thread running and turns beeping on and off with each press. It ignores presses less than 200 ms apart to filter out contact bounce.
