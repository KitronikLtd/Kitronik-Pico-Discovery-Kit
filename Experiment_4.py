import machine, time

# Buttons are wired from the pin to GND, so pressed = 0
ButtonA = machine.Pin(0, machine.Pin.IN, machine.Pin.PULL_UP)
ButtonB = machine.Pin(1, machine.Pin.IN, machine.Pin.PULL_UP)

Buzzer = machine.PWM(machine.Pin(15))
Buzzer.duty_u16(32767)
Frequency = 1000
Buzzer.freq(Frequency)

prevA = prevB = 0
while True:
    a, b = not ButtonA.value(), not ButtonB.value()
    if a and not prevA and Frequency < 2000:
        Frequency += 50
        Buzzer.freq(Frequency)
        print(Frequency)
    if b and not prevB and Frequency > 100:
        Frequency -= 50
        Buzzer.freq(Frequency)
        print(Frequency)
    prevA, prevB = a, b
    time.sleep_ms(20)   # also debounces
