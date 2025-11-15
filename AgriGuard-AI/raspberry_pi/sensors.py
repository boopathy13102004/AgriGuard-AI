import RPi.GPIO as GPIO
import time
from config import ULTRASONIC_TRIG, ULTRASONIC_ECHO

GPIO.setmode(GPIO.BCM)
GPIO.setup(ULTRASONIC_TRIG, GPIO.OUT)
GPIO.setup(ULTRASONIC_ECHO, GPIO.IN)

def get_distance():
    GPIO.output(ULTRASONIC_TRIG, True)
    time.sleep(0.00001)
    GPIO.output(ULTRASONIC_TRIG, False)

    start, stop = time.time(), time.time()
    while GPIO.input(ULTRASONIC_ECHO) == 0:
        start = time.time()
    while GPIO.input(ULTRASONIC_ECHO) == 1:
        stop = time.time()

    distance = (stop - start) * 34300 / 2
    return round(distance, 2)
