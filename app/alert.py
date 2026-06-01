import winsound

def fire_alert():
    frequency = 1000
    duration = 500
    winsound.Beep(frequency, duration)