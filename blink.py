import time
from machine import Pin, freq, PWM, Timer
from ir_rx.print_error import print_error
from ir_rx.nec import NEC_8

pin_ir = Pin(8, Pin.IN)
led = Pin(9, Pin.OUT)
timer = Timer()
LTurnVar = False

def leftsignal(timer):
    led.toggle()
    
def decodeKeyValue(data):
    return data


def callback(data, addr, ctrl):
    if data < 0:
        pass
    else:
        print(data)
        if data == 24:
            left()
        elif data == 28:
            timer.deinit()

def left():
    if not LTurnVar:
        timer.init(mode=Timer.PERIODIC, period=450, callback=leftsignal)


ir = NEC_8(pin_ir, callback) 
ir.error_function(print_error)

try:
    while True:
        pass
except KeyboardInterrupt:
    ir.close()
