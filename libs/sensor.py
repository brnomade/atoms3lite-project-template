class Sensor():

    def __init__(self, device, mqtt):
        self.mqtt = mqtt
        self.registers = {}
        self.device = device

    def register(self):
        raise NotImplementedError("Subclass must implement the register method")

    def collect_status(self):
        self.registers["Latest Update"] = self.device.time_now()

    def display(self):
        for key in self.registers.keys():
            print(f"{key}: {str(self.registers[key])}")

    def publish_data(self):
        for key in self.registers.keys():
            self.mqtt.publish(key, self.registers[key])
