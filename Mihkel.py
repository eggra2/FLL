from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch #voib olla hub_menu

hub = PrimeHub(
    top_side=Axis.Z,
    front_side=Axis.X)

#fundamentals
work = 'Ture'
drive = "straigth"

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

db.distance_control.target_tolerances(5,2)
db.heading_control.target_tolerances(7,4)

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

def run6():
    """Seemned. Start Sinine x=6 Y=1"""
    db.reset()
    tooriist_vasak.reset_angle(0)
    db.settings(250)
    db.straight(330)
    #tooriist_vasak.run_angle(300, -150)
    tooriist_vasak.run_until_stalled(-300,duty_limit=60)
    wait(600)
    db.straight(-400)
    resetVasak()
    return

def run5():#X=8
    """Teeb Garden ja JungleRoots. Masin Sinine x telg 8'nda joone peale X=8 Y=0"""
    #Go to compost
    db.reset()
    db.straight(51)
    db.turn(-52.5)
    db.straight(620)
    db.turn(0,absolute=True)
    db.straight(88)
    db.turn(-90,absolute=True)
    #run into compost
    db.settings(straight_acceleration=1000,straight_speed=100,turn_rate=400)
    db.straight(75)
    db.settings(straight_acceleration=3000,straight_speed=450,turn_rate=400)
    #get back bump and seed
    db.straight(-170)
    wait(200)
    db.settings(straight_acceleration=1800,straight_speed=400,turn_rate=400)
    db.straight(46)
    db.turn(50)
    db.straight(-60)
    db.use_gyro(False)
    db.turn(-20)
    db.stop()
    db.turn(10)
    db.use_gyro(True)
    db.settings(150)
    db.straight(-350,wait=False)
    wait(1400)
    db.settings(400)
    db.arc(600,distance=-550)
    return

def run4(): #x=3, y=0, sinine
    #sõida lapse juurde
    db.distance_control.target_tolerances(13,6)
    db.heading_control.target_tolerances(17,7)
    db.straight(20)
    db.turn(-15)
    db.straight(685)
    db.turn(54)
    db.straight(140)
    db.stop()
    tooriist_parem.run_angle(100,135)
    tooriist_parem.run_angle(300,-135,wait=False)
    db.straight(-120)
    #tagasi ja ring
    db.turn(-90)
    db.straight(-147)
    db.turn(50)
    db.settings(200)
    db.straight(-300,wait=False)
    wait(1400)
    db.settings(450)
    db.straight(-300)

    return

def altrun4(): #x=3, y=0, sinine
    #sõida lapse juurde
    db.use_gyro(False)
    db.reset()
    db.straight(40)
    db.turn(-15)
    db.straight(700)
    db.turn(45,absolute=True)
    db.straight(150)
    db.stop()
    tooriist_parem.run_angle(100,135)
    tooriist_parem.run_angle(300,-135,wait=False)
    db.straight(-130)
    #tagasi ja ring
    waitforButtonPress()
    db.turn(-40,absolute=True)
    waitforButtonPress()
    db.straight(-180)
    waitforButtonPress()
    db.turn(-10,absolute=True)
    db.settings(200)
    db.straight(-300,wait=False)
    wait(1400)
    db.settings(450)
    db.straight(-300)
    db.stop()
    return

def asdrun3():#x=16
    """Leaves, pushes compost and vert leaves, and puu tugi, x=16 y=0"""
    db.reset()
    tooriist_parem.reset_angle(0)
    tooriist_vasak.reset_angle(0)
    tooriist_vasak.run_angle(60,60,wait=False)
    tooriist_parem.run_angle(400,-150,wait=False)
    db.straight(760)
    db.turn(-40)
    #pickup leaves
    db.straight(80)
    tooriist_vasak.run_angle(300,170)
    tooriist_vasak.run_angle(200,-210,wait=False)
    #move to compost while dropping leaves
    db.arc(580,-50)
    #drive slowly into compost
    db.settings(straight_speed=175)
    db.straight(-220)
    tooriist_vasak.run_angle(700,210)
    db.settings(straight_speed=400)
    db.straight(100)
    db.settings(straight_speed=300,turn_acceleration=1000,turn_rate=500)
    tooriist_parem.run_angle(150,140,wait=False)
    #move towards ant and mycelium
    db.turn(110)
    db.straight(280)
    db.turn(70)
    db.straight(380)
    db.turn(45)
    db.straight(130)
    db.turn(-90)
    #drive into ant
    db.use_gyro(False)
    db.settings(straight_speed=100)
    db.straight(150)
    db.straight(-2)
    db.turn(6)
    db.settings(straight_speed=400)
    #Loo white cum up
    tooriist_parem.dc(-100)
    wait(200)
    tooriist_parem.stop()
    #mine puu tuge juurde
    db.use_gyro(True)
    db.straight(-100)
    db.turn(90,absolute=True)
    tooriist_parem.run_target(600,0,wait=False)
    db.straight(280)
    db.turn(-4)
    db.straight(130)
    #loo puu tuge yles
    tooriist_parem.dc(-100)
    wait(150)
    tooriist_parem.stop()
    tooriist_parem.run_target(600,0)
    db.straight(-60)#-45
    db.turn(26)#30
    db.straight(20)
    wait(500)
    #vota seeme
    tooriist_parem.run_angle(50,-50)
    wait(200)
    #tooriist_parem.stop()
    tooriist_parem.run_target(600,0)
    db.settings(turn_rate=100)
    db.turn(170,absolute=True)
    db.straight(700)
    return


def run3():  # x=16
    """Leaves, pushes compost and vert leaves, and puu tugi, x=16 y=0"""
    db.reset()
    tooriist_parem.reset_angle(0)
    tooriist_vasak.reset_angle(0)
    tooriist_parem.run_angle(400, -170, wait=False)
    db.straight(780-10)
    db.turn(-42)#poora vahem -1
    tooriist_vasak.run_angle(300, -160)
    # pickup leaves
    db.straight(90)
    resetVasak()
    # move to compost while dropping leaves
    tooriist_vasak.run_angle(200,-180,wait=False)
    db.arc(660, -45)
    # drive slowly into compost
    db.turn(-90,absolute=True)
    db.settings(straight_speed=175)
    db.straight(-200)
    tooriist_vasak.run_angle(300,170)
    db.settings(straight_speed=400)
    db.straight(100)
    db.settings(straight_speed=300, turn_acceleration=1000, turn_rate=500)
    # move towards ant and mycelium
    db.turn(20,absolute=True)
    db.straight(280)
    db.turn(90,absolute=True)
    resetParem()
    db.straight(385)
    db.turn(135,absolute=True)
    db.straight(165)
    db.turn(45,absolute=True)
    # drive into ant
    db.use_gyro(False)
    db.settings(straight_speed=100)
    db.straight(110)
    db.straight(-7)
    db.turn(6)
    db.settings(straight_speed=400)
    # Loo white cum up
    tooriist_parem.dc(-100)
    wait(200)
    tooriist_parem.stop()
    # mine puu tuge juurde
    db.use_gyro(True)
    db.straight(-100)
    db.turn(90, absolute=True)
    tooriist_parem.run_target(600, 0, wait=False)
    db.straight(280)
    db.turn(82,absolute=True)
    db.straight(120)
    # loo puu tuge yles
    tooriist_parem.dc(-100)
    wait(150)
    tooriist_parem.stop()
    tooriist_parem.run_target(600, 0)
    db.straight(-60)  # -45
    db.turn(27)  # 30
    db.straight(40)
    wait(500)
    db.straight(-25)
    db.turn(6)
    # vota seeme
    tooriist_parem.run_angle(50, -65)
    tooriist_parem.run_target(600, 0)
    db.settings(turn_rate=100)
    db.turn(170, absolute=True)
    db.straight(620)
    return

def oldrun2():#Starting pos on all vasakult 4 ruut(parem külg)
    """Root, BigTree ja Antleaf. Punane X=7 x=8 Y=0"""
    db.settings(
        straight_speed=350,#max 432, saab panna 450
        straight_acceleration=900,#max 5000
        turn_rate=300,#max 370, saab panna 400
        turn_acceleration=300)#max 5000
    tooriist_parem.reset_angle(0)
    tooriist_vasak.reset_angle(0)
    tooriist_vasak.run_angle(400,-170)
    db.straight(100)
    db.turn(45)
    db.straight(80)
    db.turn(-45)
    db.straight(565)
    #loo yles
    tooriist_parem.dc(100)
    wait(200)
    tooriist_parem.brake()
    resetParem()
    db.straight(20)
    #reveal leaves
    tooriist_vasak.run_angle(50,178)
    wait(700)
    tooriist_vasak.run_angle(60,-70)
    tooriist_vasak.run_angle(300,-120)
    #move back
    db.straight(-90-30)
    db.turn(-90)
    db.straight(-270+3)
    #line up to tree
    db.turn(0,absolute=True)
    tooriist_parem.run_until_stalled(-600,duty_limit=16)
    tooriist_parem.run_angle(300,50)
    db.settings(straight_speed=150)
    db.straight(145)
    tooriist_parem.run_angle(300,45)
    #ram tree
    db.settings(straight_speed=450)
    db.straight(250)
    db.settings(200)
    wait(400)
    for _ in range(2):
        db.straight(-50)
        db.straight(140)
    db.settings(400)
    db.arc(-400,distance=-150)
    db.straight(-900,wait=False)
    wait(2200)
    db.stop()
    return

def run2():
    """x=8 punane"""
    #run to tree
    db.reset()
    db.settings(straight_acceleration=1000,turn_acceleration=400)#x=8
    db.straight(640)
    db.turn(-90) 
    db.straight(-285)
    db.turn(0,absolute=True)
    #into tree
    db.settings(200)
    db.straight(140)#270
    db.straight(-100+20)
    db.straight(230-20)
    wait(600)
    db.use_gyro(False)
    for _ in range(3):
        db.straight(-30)
        db.straight(40)
    db.settings(75)
    db.straight(-200)
    #snake
    tooriist_parem.run_until_stalled(-600,duty_limit=16)
    tooriist_parem.run_angle(300, 40)
    db.settings(200)
    db.straight(90)
    #tooriist_parem.run_angle(400,65)
    tooriist_parem.dc(60)
    wait(1200)
    tooriist_parem.hold()
    db.use_gyro(False)
    db.straight(-20)
    tooriist_parem.run_angle(100,-10)
    db.turn(39)
    db.straight(-120)
    db.use_gyro(True)
    db.turn(45, absolute=True)
    db.settings(450)
    tooriist_vasak.run_angle(200,170,wait=False)
    db.straight(-800,wait=False)
    wait(1800)
    db.stop()
    return

def run1():
    """Droon ja banana tree. Start Punane X=4 Y=0
        Pullback tomba punansestjoonest hiina seinani x2"""
    db.reset()
    db.settings(straight_speed=300)
    tooriist_parem.hold()
    db.straight(670)
    wait(200)
    tooriist_parem.run_until_stalled(300,duty_limit=70)
    tooriist_parem.run_angle(300,-70)
    db.straight(-700,wait=False)
    wait(600)
    tooriist_parem.run_angle(450,120,wait=False)
    db.straight(-500)
    db.stop()

    # X=16 now bananatree
    waitforButtonPress()
    tooriist_parem.run_until_stalled(-700,duty_limit=40)
    tooriist_vasak.run_until_stalled(-400,duty_limit=20)
    tooriist_vasak.run_angle(300,70,wait=False)
    db.arc(400,distance=410)
    tooriist_vasak.run_angle(200,70,wait=False)
    db.settings(straight_speed=120)
    db.straight(-150,wait=False)
    wait(1000)
    db.settings(straight_speed=400)
    db.straight(-400)
    return

def run1alt():
    """Droon ja banana tree. Start Punane X=4 Y=1.25
        Pullback tomba punansestjoonest hiina seinani x2"""
    db.settings(straight_speed=300)
    tooriist_parem.hold()
    db.straight(670)
    wait(200)
    tooriist_parem.run_until_stalled(300,duty_limit=80)
    tooriist_parem.run_angle(300,-70)
    db.straight(-700,wait=False)
    wait(600)
    tooriist_parem.run_angle(450,120,wait=False)
    db.straight(-500)
    db.stop()

    # X=16 now bananatree
    waitforButtonPress()
    tooriist_parem.run_until_stalled(-700,duty_limit=40)
    tooriist_vasak.run_until_stalled(-400,duty_limit=20)
    tooriist_vasak.run_angle(300,70,wait=False)
    db.arc(400,distance=410)
    tooriist_vasak.run_angle(200,70,wait=False)
    db.settings(straight_speed=120)
    db.straight(-150,wait=False)
    wait(1000)
    db.settings(straight_speed=400)
    db.straight(-400)
    return

def test():
    """for testing things"""
    return

def ttest():
    """run 2.5 x=15 punane"""
    tooriist_parem.reset_angle(0)
    tooriist_vasak.reset_angle(0)
    tooriist_parem.run_angle(300,-155,wait=False,then=Stop.HOLD)
    db.straight(690)
    tooriist_parem.reset_angle(0)
    #tooriist_parem.run_angle(100,30)
    #wait(500)
    #tooriist_parem.run_angle(100,-30)
    tooriist_parem.dc(100)
    wait(170)
    resetParem()
    db.straight(30)
    tooriist_parem.dc(100)
    wait(170)
    return

"""Call functions here"""
"""todo run3"""

run3()

while False:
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
    db.stop()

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
