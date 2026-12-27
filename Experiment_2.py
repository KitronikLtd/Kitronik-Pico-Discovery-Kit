import machine
#Setup the onboard LED Pin as an output
LED = machine.Pin(25,machine.Pin.OUT) 
#Button is wired from the pin to GND, so pressed = 0
Button = machine.Pin(0,machine.Pin.IN,
		     machine.Pin.PULL_UP)

while True:
    LED.value(not Button.value())
