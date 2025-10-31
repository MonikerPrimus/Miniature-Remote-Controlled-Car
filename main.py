import time
from machine import Pin, freq, PWM, Timer
from ir_rx.print_error import print_error
from ir_rx.nec import NEC_8
timer = Timer()
timer2 = Timer()

FLTurnVar = False
FRTurnVar = False
LTurnVar = False
RTurnVar = False
HLightVar = False
BLightVar = False

# Define the light pinouts
FrontLeftLed = Pin(9,Pin.OUT)
FrontRightLed = Pin(15,Pin.OUT)
Front1Led = Pin(17,Pin.OUT)
Front2Led = Pin(20,Pin.OUT)

BackLeftLed = Pin(28,Pin.OUT)
BackRightLed = Pin(16,Pin.OUT)
Back1Led = Pin(14,Pin.OUT)
Back2Led = Pin(10,Pin.OUT)

# Define the IR receiver pin and motor pins
pin_ir = Pin(8, Pin.IN)
ENA = PWM(Pin(21))
IN1 = Pin(26,Pin.OUT)
IN2 = Pin(4,Pin.OUT)
IN3 = Pin(5,Pin.OUT)
IN4 = Pin(6,Pin.OUT)
ENB = PWM(Pin(7))

# Speed of this car
speed = 65025 # 0 - 65025
ENA.duty_u16(speed)
ENB.duty_u16(speed)

Up = 82
Down = 24
Left = 8
Right = 90
Stop = 28
HeadLights = 25
LeftLights = 12
RightLights = 94

def decodeKeyValue(data):
    return data

            
def leftsignal(timer):
    FrontLeftLed.toggle()
    BackLeftLed.toggle()

def rightsignal(timer2):
    FrontRightLed.toggle()
    BackRightLed.toggle()

def headlights():
    Front1Led.value(1)
    Front2Led.value(1)

def backlights():
    Back1Led.value(1)
    Back2Led.value(1)

def backlightsoff():
    Back1Led.value(0)
    Back2Led.value(0)

def forward():
    global LTurnVar, FLTurnVar, RTurnVar, FRTurnVar
    IN1.off()
    IN2.on()
    IN3.off()
    IN4.on()
    backlightsoff()
    if LTurnVar and FLTurnVar:
        timer.deinit()
        FrontLeftLed.value(0)
        BackLeftLed.value(0)
        LTurnVar = False
    if RTurnVar and FRTurnVar:
        timer2.deinit()
        FrontRightLed.value(0)
        BackRightLed.value(0)
        RTurnVar = False
    FRTurnVar = False
    FLTurnVar = False
    
def backward():
    IN1.on()
    IN2.off()
    IN3.on()
    IN4.off()
    timer.deinit()
    timer2.deinit()
    FrontLeftLed.value(0)
    FrontRightLed.value(0)
    BackLeftLed.value(0)
    BackRightLed.value(0)
    backlights()
    
def left():
    global LTurnVar, FLTurnVar
    IN1.off()
    IN2.on()
    IN3.on()
    IN4.off()
    backlightsoff()
    timer2.deinit()
    FrontRightLed.value(0)
    BackRightLed.value(0)
    if not LTurnVar:
        timer.init(mode=Timer.PERIODIC, period=450, callback=leftsignal)
        LTurnVar = True
        FLTurnVar = True
        
def right():
    global RTurnVar, FRTurnVar
    IN1.on()
    IN2.off()
    IN3.off()
    IN4.on()
    backlightsoff()
    timer.deinit()
    FrontLeftLed.value(0)
    BackLeftLed.value(0)
    if not RTurnVar:
        timer2.init(mode=Timer.PERIODIC, period=450, callback=rightsignal)
        RTurnVar = True
        FRTurnVar = True

def stop():
    global LTurnVar, RTurnVar
    IN1.off()
    IN2.off()
    IN3.off()
    IN4.off()
    if LTurnVar:
        timer.deinit()
        LTurnVar = False
    if RTurnVar:
        timer2.deinit()
        RTurnVar = False
    FrontLeftLed.value(0)
    FrontRightLed.value(0)
    BackLeftLed.value(0)
    BackRightLed.value(0)
    backlights()

def callback(data, addr, ctrl):
    global LTurnVar, RTurnVar, FLTurnVar, FRTurnVar, HLightVar
    if data < 0:
        pass
    else:
        print(data)
        if data == Up:
            backward()
        elif data == Down:
            forward()
        elif data == Left:
            left()
        elif data == Right:
            right()
        elif data == Stop:
            stop()
            
        elif data == LeftLights:
            if not LTurnVar:
                timer.init(mode=Timer.PERIODIC, period=450, callback=leftsignal)
                LTurnVar = True
            elif LTurnVar:
                timer.deinit()
                FrontLeftLed.value(0)
                BackLeftLed.value(0)
                LTurnVar = False
        elif data == RightLights:
            if not RTurnVar:
                timer2.init(mode=Timer.PERIODIC, period=450, callback=rightsignal)
                RTurnVar = True
            elif RTurnVar:
                timer2.deinit()
                FrontRightLed.value(0)
                BackRightLed.value(0)
                RTurnVar = False
        elif data == HeadLights:
            if not HLightVar:
                headlights()
                HLightVar = True
            elif HLightVar:
                Front1Led.value(0)
                Front2Led.value(0)
                HLightVar = False
                
ir = NEC_8(pin_ir, callback)  
ir.error_function(print_error)

try:
    while True:
        pass
except KeyboardInterrupt:
    ir.close()
