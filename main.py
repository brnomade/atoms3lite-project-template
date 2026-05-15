import M5
from unit import TVOCUnit, ENVUnit, DLightUnit, PAHUBUnit
from utility import print_error_msg
from mqtthelper import MQTTHelper
from atoms3lite import AtomS3Lite
from sensor import Sensor

atom = None
sensor = None

class ExtendedSensor(Sensor):

    def __init__(self, device, mqtt):
        super().__init__(device, mqtt)

        # Example
        # self.env3 = ENVUnit(i2c=PAHUBUnit(i2c=device.i2c_in_use(), channel=0, address=0x74), type=3)
        #self.tvoc = TVOCUnit(PAHUBUnit(i2c=device.i2c_in_use(), channel=1, address=0x74))
        #self.dlight = DLightUnit(PAHUBUnit(i2c=device.i2c_in_use(), channel=2, address=0x74))

        # Example
        # self.dlight.configure(self.dlight.CONTINUOUSLY, self.dlight.H_RESOLUTION_MODE)


    def register(self):
        # self.mqtt.register_generic("Example", "%", "humidity")

    def collect_status(self):
        super().collect_status()

        # self.registers["Temperature"] = self.env3.read_temperature()


def setup():
    global atom, sensor

    M5.begin()

    atom = AtomS3Lite()
    atom.connect_to_wifi()
    atom.set_pool_interval(120)

    # Example
    # sensor = ETDSensor(atom, MQTTHelper('AtomS3Lite-TVOC-ECO2-ENVIII-DLIGHT', 'Atom S3 Lite', 'M5'))
    sensor.register()


def loop():
    global atom, sensor

    M5.update()
    try:
        print()
        atom.blink_white()
        print(atom.time_now(), " - Collecting data...")
        sensor.collect_status()
        sensor.display()
        print()
        print()
        print(atom.time_now(), " - Publishing data...")
        sensor.publish_data()
        print()
        atom.sleep()
    except Exception as error_in_loop:
        print(f"Read error: {error_in_loop}")
        atom.blink_red()


if __name__ == '__main__':
    try:
        setup()
        print()
        print(atom.time_now(), " - ATOM S3 Lite connection starting...")
        print()
        while True:
            loop()
    except (Exception, KeyboardInterrupt) as error_in_setup:
        try:
            print_error_msg(error_in_setup)
        except ImportError:
            print("please update to latest firmware")
    print()
    print(atom.time_now(), "- ATOM S3 Lite connection terminated.")
    print()
