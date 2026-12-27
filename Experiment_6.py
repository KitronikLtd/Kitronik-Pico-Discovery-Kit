import machine
import utime
import _thread

# Setup digital input for button (wired to GND, so pressed = 0)
ButtonA = machine.Pin(0, machine.Pin.IN, machine.Pin.PULL_UP)

# Setup 3 digital outputs to drive LEDs
Red = machine.Pin(10, machine.Pin.OUT)
Yellow = machine.Pin(11, machine.Pin.OUT)
Green = machine.Pin(12, machine.Pin.OUT)

# Setup a PWM output
Buzzer = machine.PWM(machine.Pin(15))
Buzzer.duty_u16(0)      # start with the buzzer off
Frequency = 1000        # 1 kHz
Buzzer.freq(Frequency)

# Control variables
Beeping = False
LastPress = 0

# Thread routine: runs forever on the second core, beeps only when Beeping is True
def Beep():
    OnTime = 50
    print("Start Beeping Thread")
    while True:
        if Beeping:
            Buzzer.duty_u16(32767)
            utime.sleep_ms(OnTime)
            Buzzer.duty_u16(0)
            utime.sleep_ms(1000 - OnTime)
        else:
            utime.sleep_ms(10)

def ButtonAIRQHandler(pin):
    global Beeping, LastPress
    now = utime.ticks_ms()
    if utime.ticks_diff(now, LastPress) < 200:   # ignore contact bounce
        return
    LastPress = now
    Beeping = not Beeping
    print("Start Beep" if Beeping else "Stop Beep")

# Start the beep thread once
_thread.start_new_thread(Beep, ())

# Setup the IRQ: pressed pulls the pin to GND, so trigger on the falling edge
ButtonA.irq(trigger=machine.Pin.IRQ_FALLING, handler=ButtonAIRQHandler)

# Main loop runs the LEDs in a chase pattern
while True:
    Red.toggle()
    utime.sleep_ms(100)
    Yellow.toggle()
    utime.sleep_ms(100)
    Green.toggle()
    utime.sleep_ms(100)
