from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch #voib olla hub_menu

hub = PrimeHub(
    top_side=Axis.Z,
    front_side=Axis.X)

#fundamentals
welcome_to_the_team = {
    "work": "True",
    "drive": "straight",
    "Mihkel": "gay",
    "whole_team": "lgbtq pro max+ 5g",
    "Kevin Ennemuist": ["catboy", "SMASH"],
    "Egert": ["Egg", "Cock und ball Torture machine"],
    "Beijing": "Wassap",
    "Team": "North Korea supporters kawaii",
    "Jaak": "FURRY",
    "Jakov": "FEMBOY THE 9-th",
    "Trevori": ["Perepea", "furry femboy twink", "Mega Epsitine"],
    "jass": "maskott",
    "Sass": ["lendav cuc und pallen", "niger"]
}
#other not so important things
num = 1
pressed = []

axle_lenght = 123.8#140#133.7
wheel_diameter = 49.2

parem_mootor = Motor(Port.B, Direction.CLOCKWISE,profile=7)#profile on mitu kraadi see saab off olla. default 11
vasak_mootor = Motor(Port.F, Direction.COUNTERCLOCKWISE,profile=7)
tooriist_parem = Motor(Port.A,profile=8)
tooriist_vasak = Motor(Port.E,profile=8)

#sensor = ColorSensor(Port.C)
db = DriveBase(vasak_mootor, parem_mootor, wheel_diameter, axle_lenght)
db.use_gyro(True)
db.settings(
    straight_speed=400,#max 432, saab panna 450
    straight_acceleration=1500,#max 5000
    turn_rate=400,#max 370, saab panna 400
    turn_acceleration=600)#max 5000

db.distance_control.target_tolerances(4,1)
db.heading_control.target_tolerances(3,1)

def resetParem(speed=600, angle=0):
    """Resets parem tooriist to zero angle"""
    tooriist_parem.run_target(speed, angle)
    return

def resetVasak(speed=600, angle=0):
    """Resets vasak tooriist to zero angle"""
    tooriist_vasak.run_target(speed, angle)
    return

def resetRiist(speed=400,angle=0):
    """Resets both tooriist motors to zero angle"""
    tooriist_parem.run_target(speed,angle,wait=False)
    tooriist_vasak.run_target(speed,angle,wait=False)
    while not (tooriist_parem.done() and tooriist_vasak.done()):
        pass
    return

def waitforButtonPress():
    """Waits for any button press to proceeed(except centre)."""
    while not any(hub.buttons.pressed()):
        wait(10)
        pass
    return

def run6():#sinine
    """Seemned. Start Sinine x=6 Y=1"""
    db.reset()
    tooriist_vasak.reset_angle(0)
    db.settings(250)
    db.straight(330)
    #tooriist_vasak.run_angle(300, -150)
    tooriist_vasak.run_until_stalled(-300,duty_limit=60)
    wait(600)
    db.use_gyro(False)
    db.straight(-400)
    resetVasak()
    return

def run5():#sinine x=16
    """Start X = 16, Y = 0, Sinine"""
    tooriist_parem.reset_angle(0)#toorist parem alla et kergem setupida
    #laheb garden
    db.straight(50)
    db.turn(-60)
    db.straight(540-8)
    db.turn(0,absolute=True)
    db.straight(230+5)
    db.turn(-90, absolute=True)
    db.settings(100)
    db.straight(70-4)
    db.settings(50)
    db.straight(-10)
    #loo kiiresti sisse
    db.settings(450,5000)
    db.straight(-120+5)
    db.settings(400,1000)
    db.straight(34)
    db.turn(0,absolute=True)
    db.straight(-120)
    db.turn(-40,absolute=True)
    db.straight(-90)
    tooriist_parem.run_angle(200, -95)
    db.arc(600,-60)
    return

def run4(): #x=16, y=0, sinine
    """Child Dropper and circle"""
    #sõida lapse juurde
    db.distance_control.target_tolerances(13,6)
    db.heading_control.target_tolerances(17,7)
    db.straight(740)
    db.turn(45,absolute=True)
    #soida sisse ja kukuta laps
    db.straight(90)
    tooriist_parem.run_angle(100,135)
    tooriist_parem.run_angle(300,-135,wait=False)
    #mine ronga juurde
    db.straight(-110)
    db.turn(-45,absolute=True)
    db.straight(-180)
    db.turn(0,absolute=True)
    #vii rongas konksu peale
    db.straight(-200)
    db.turn(-10,absolute=True)
    db.use_gyro(False)
    db.straight(-300)
    return

def run3():#x=16 punane
    db.reset()
    tooriist_parem.reset_angle(0)
    tooriist_vasak.reset_angle(0)
    db.settings(400,1000)
    tooriist_parem.run_angle(300,-170,wait=False)
    tooriist_vasak.run_angle(300,170,wait=False)
    db.straight(787)
    db.turn(-45,absolute=True)
    tooriist_vasak.run_until_stalled(-300,duty_limit=20)
    db.straight(80-15)
    db.straight(-18)
    tooriist_vasak.dc(83)
    wait(200)
    tooriist_vasak.run_until_stalled(300,duty_limit=20)
    db.arc(610, -45)
    db.settings(200)
    db.straight(-180)
    db.settings(400)
    #Teine pool koodist alustab kompostist
    db.straight(100)
    db.turn(45,absolute=True)
    db.straight(320)
    db.turn(90,absolute=True)
    db.straight(300+20)
    db.turn(135,absolute=True)
    db.straight(150-80)
    db.turn(45,absolute=True)
    #reset parem tooriist
    tooriist_parem.run_angle(500,150)
    tooriist_parem.run_until_stalled(300,duty_limit=16)
    tooriist_parem.stop()
    tooriist_parem.reset_angle(0)
    #drive into ant
    db.settings(100)
    db.straight(140-20)
    db.settings(400)
    tooriist_parem.dc(-100)
    wait(200)
    tooriist_parem.stop()
    #Goto tree
    db.straight(-40)
    db.turn(90,absolute=True)
    resetParem()
    db.straight(360-10)
    #tuge puule
    tooriist_parem.dc(-60)
    wait(150)
    resetParem()
    #vaja vahem tagasi ja rohkem keerata
    db.straight(-130+10)
    db.turn(111,absolute=True)
    db.settings(100)
    db.straight(100+30)
    db.straight(-40)
    db.settings(turn_acceleration=500,turn_rate=100)
    db.turn(60)
    db.settings(450)
    db.use_gyro(False)
    db.straight(600)
    return

def run2():#punane 1. x=8 2. x=15
    """x=8 punane"""
    #run to tree
    db.reset()
    tooriist_parem.reset_angle(0)
    db.settings(straight_acceleration=1000,turn_acceleration=400)#x=8
    db.heading_control.target_tolerances(4,3)
    db.straight(640)
    db.turn(-90) 
    db.straight(-280-17)
    db.turn(0,absolute=True)
    #into tree
    db.settings(200)
    db.straight(160)#270
    db.straight(-100+30)
    db.straight(230-20+5)
    db.use_gyro(False)
    db.settings(450,2000)
    db.heading_control.target_tolerances(7,4)
    for _ in range(2):
        db.straight(-30)
        db.straight(27)
    db.settings(75,1000)
    db.straight(-90)
    db.settings(250)
    db.straight(-110)
    #snake
    tooriist_parem.run_angle(400,-160)
    tooriist_parem.run_until_stalled(-600,duty_limit=16)
    tooriist_parem.run_angle(300, 40)
    db.settings(200)
    db.straight(90)
    tooriist_parem.dc(50)
    wait(800)
    tooriist_parem.hold()
    db.use_gyro(False)
    db.straight(-20)
    #tooriist_parem.run_angle(100,30)
    tooriist_parem.dc(-20)
    wait(100)
    tooriist_parem.hold()
    db.turn(39)
    db.straight(-120)
    db.use_gyro(True)
    db.turn(45, absolute=True)
    db.settings(450)
    tooriist_parem.stop()
    tooriist_parem.dc(20)
    db.straight(-800,wait=False)
    wait(1800)
    db.stop()
    tooriist_parem.stop()

    waitforButtonPress()# Reset robot x = 15
    tooriist_vasak.reset_angle(0)
    tooriist_parem.run_angle(300,-165,wait=False,then=Stop.HOLD)
    db.straight(690)
    tooriist_parem.reset_angle(0)
    tooriist_parem.dc(100)
    wait(170)
    tooriist_parem.stop()
    db.straight(20)
    tooriist_vasak.run_angle(200,120)
    tooriist_vasak.stop()
    tooriist_vasak.run_angle(50,80)
    wait(700)
    tooriist_vasak.run_angle(60,-70)
    tooriist_vasak.run_angle(300,-120)
    db.use_gyro(False)
    db.straight(-710)
    return

def run1():#x=4 punane
    """Droon ja banana tree. Start Punane X=4 Y=0
    Pullback tomba punansestjoonest hiina seinani x2"""
    db.reset()
    db.settings(straight_speed=300)
    tooriist_parem.hold()
    db.straight(660)
    tooriist_vasak.dc(15)
    wait(100)
    tooriist_vasak.stop()
    tooriist_parem.run_until_stalled(500,duty_limit=75)
    db.straight(-700,wait=False)
    wait(600)
    tooriist_parem.run_angle(450,120,wait=False)
    db.use_gyro(False)
    db.straight(-500)
    db.stop()

    # X=16 now bananatree
    db.use_gyro(True)
    waitforButtonPress()
    db.reset()
    tooriist_parem.dc(-40)
    wait(200)
    tooriist_vasak.run_until_stalled(-400,duty_limit=20)
    tooriist_vasak.run_angle(300,70,wait=False)
    db.arc(390,distance=400-20)
    tooriist_vasak.run_angle(400,40,then=Stop.HOLD)
    db.settings(straight_speed=50)
    tooriist_vasak.run_angle(50,20,wait=False)
    db.straight(-150,wait=False)
    wait(1400)
    db.settings(straight_speed=400)
    db.use_gyro(False)
    db.straight(-400)
    return

def test():
    """for testing things, DO NOT DELETE WITHOUT PREMISON"""
    return

"""Call functions here"""
while True:
    db.stop()
    tooriist_parem.stop()
    tooriist_vasak.stop()
    hub.display.char(str(num))

    pressed = []
    hub.system.set_stop_button(Button.BLUETOOTH)

    db.settings(
        straight_speed=400,#max 432, saab panna 450
        straight_acceleration=1500,#max 5000
        turn_rate=400,#max 370, saab panna 400
        turn_acceleration=600)#max 5000
    db.distance_control.target_tolerances(5,2)
    db.heading_control.target_tolerances(7,4)
    db.use_gyro(True)

    while not pressed:
        pressed = hub.buttons.pressed()
        wait(20)

    if Button.RIGHT in pressed:
        num += 1
        if num > 6: 
            num = 6

    elif Button.LEFT in pressed:
        num -= 1
        if num < 1: 
            num = 1

    elif Button.CENTER in pressed:
        db.reset()
        while hub.buttons.pressed():
            wait(20)
        hub.system.set_stop_button(Button.CENTER)
        if num == 1:
            run1()
        elif num == 2:
            run2()
        elif num == 3:
            run3()
        elif num == 4:
            run4()
        elif num == 5:
            run5()
        elif num == 6:
            run6()

    # Wait until the button is released
    while hub.buttons.pressed():
        wait(20)
