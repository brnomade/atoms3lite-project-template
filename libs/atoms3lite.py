import secrets
from hardware import RGB, Pin, I2C
import network
import time
import ntptime

time.timezone("GMT0")
ntptime.settime()  # syncs RTC to UTC


class AtomS3Lite:
    default_sleep_gap = 1
    default_low_bright = 0
    default_high_bright = 60
    default_pool_interval = 120

    def __init__(self):
        self.i2c = I2C(0, scl=Pin(1), sda=Pin(2), freq=100000)
        self.rgb = RGB()
        self.wlan_sta = network.WLAN(network.STA_IF)
        self.pool_interval = AtomS3Lite.default_pool_interval  # seconds

    @staticmethod
    def time_now():
        now = time.localtime()
        return "%04d-%02d-%02dT%02d:%02d:%02dZ" % (
            now[0],  # year
            now[1],  # month
            now[2],  # day
            now[3],  # hour
            now[4],  # minute
            now[5]  # second
        )

    def blink_green(self):
        self.rgb.set_brightness(AtomS3Lite.default_high_bright)
        self.rgb.fill_color(0x009900)  # green
        time.sleep(AtomS3Lite.default_sleep_gap)
        self.rgb.fill_color(0x99ff99)  # white
        time.sleep(AtomS3Lite.default_sleep_gap)
        self.rgb.set_brightness(AtomS3Lite.default_low_bright)

    def blink_red(self):
        self.rgb.set_brightness(AtomS3Lite.default_high_bright)
        self.rgb.fill_color(0xff0000)  # red
        time.sleep(AtomS3Lite.default_sleep_gap)
        self.rgb.set_brightness(AtomS3Lite.default_low_bright)

    def blink_white(self):
        self.rgb.set_brightness(AtomS3Lite.default_high_bright)
        self.rgb.fill_color(0x99ff99)  # white
        time.sleep(AtomS3Lite.default_sleep_gap)
        self.rgb.set_brightness(AtomS3Lite.default_low_bright)

    def connect_to_wifi(self):
        print("...setting up WLAN access")
        self.wlan_sta.active(False)
        self.wlan_sta.active(True)
        self.wlan_sta.connect('NotBT_DinGrocu_1200', 'Faj5RDVMS6fexKGzpC#')
        while not (self.wlan_sta.isconnected()):
            self.blink_red()
        for count in range(2):
            self.blink_green()

    def i2c_in_use(self):
        return self.i2c

    def pool_interval_in_use(self):
        return self.pool_interval

    def set_pool_interval(self, new_interval):
        self.pool_interval = new_interval

    def sleep(self, duration = None):
        if not duration:
            print("...sleeping for %s seconds" % self.pool_interval)
            time.sleep(self.pool_interval)
        else:
            print("...sleeping for %s seconds" % duration)
            time.sleep(duration)
