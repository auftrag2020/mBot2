# mBot2: drive forward 20 cm
# Upload with mBlock 5 (Python editor, "Upload" mode).
# Press button A on the CyberPi to start, so the robot doesn't drive off right after uploading.
import cyberpi
import mbot2

cyberpi.display.show_label("Forward 20 cm", 16, 0, 0, 0)
cyberpi.display.show_label("Press A to start", 16, 0, 20, 1)

while not cyberpi.controller.is_press('a'):
    pass

cyberpi.led.on(0, 255, 0)
mbot2.straight(20)  # distance in cm
cyberpi.led.off()
cyberpi.display.show_label("Done!", 16, 0, 40, 2)
