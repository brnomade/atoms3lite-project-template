from umqtt import MQTTClient
import secrets
import json

class MQTTHelper:

    def __init__(self, mqtt_client_name, model_name, manufacturer_name):
        self.client_name = mqtt_client_name
        self.model = model_name
        self.manufacturer = manufacturer_name
        self.mqtt_client = MQTTClient(self.client_name,
                                      secrets.mqtt_broker_address,
                                      port=secrets.mqtt_broker_port,
                                      user=secrets.mqtt_broker_user,
                                      password=secrets.mqtt_broker_password,
                                      keepalive=60)

    @staticmethod
    def encode_sensor_name(sensor_name):
        return sensor_name.replace(" ", "_").lower()

    @staticmethod
    def encode_client_name(client_name):
        return client_name.replace("-", "_").lower()

    @staticmethod
    def beautify_client_name(client_name):
        return client_name.replace("-", " ")

    def connect(self):
        print("...connecting mqtt client")
        self.mqtt_client.connect(clean_session=True)

    def disconnect(self):
        print("...disconnecting mqtt client")
        self.mqtt_client.disconnect()

    def prepare_payload(self, sensor_name, device_class):
        return {
            'name': sensor_name,
            'state_topic': f"%s/%s" % (self.encode_client_name(self.client_name), self.encode_sensor_name(sensor_name)),
            'device_class': device_class,
            'unique_id': f"%s_%s" % (self.encode_client_name(self.client_name), self.encode_sensor_name(sensor_name)),
            'device': {
                'identifiers': [self.encode_client_name(self.client_name)],
                'name': self.beautify_client_name(self.client_name),
                'model': self.model,
                'manufacturer': self.manufacturer
            }
        }

    def register_sensor(self, is_binary, sensor, payload ):
        if is_binary:
            prefix = "homeassistant/binary_sensor/%s/%s/config"
        else:
            prefix = "homeassistant/sensor/%s/%s/config"
        self.mqtt_client.publish(prefix % (self.encode_client_name(self.client_name), self.encode_sensor_name(sensor)),
            json.dumps(payload).encode(),
            qos=0,
            retain=True
        )

    def register_binary(self, sensor_name, device_class):
        self.connect()
        print("...registering mqtt configuration for binary sensor %s" % sensor_name)
        self.register_sensor(True, sensor_name, self.prepare_payload(sensor_name, device_class) )
        self.disconnect()


    def register_generic(self, sensor_name, unit_of_measurement, device_class, options=None):
        self.connect()
        print("...registering mqtt configuration for sensor %s" % sensor_name)
        payload = self.prepare_payload(sensor_name, device_class)

        if unit_of_measurement is not None:
            payload['unit_of_measurement'] = unit_of_measurement

        if options is not None:
            payload['options'] = options

        self.register_sensor(False, sensor_name, payload)
        self.disconnect()

    def publish(self, sensor_name, value):
        self.connect()
        print(f"...publishing data for '%s/%s' value %s" % (self.encode_client_name(self.client_name), self.encode_sensor_name(sensor_name), str(value)))
        self.mqtt_client.publish(f"%s/%s" % (self.encode_client_name(self.client_name), self.encode_sensor_name(sensor_name)),
                                 str(value),
                                 qos=0,
                                 retain=True)
        self.disconnect()
