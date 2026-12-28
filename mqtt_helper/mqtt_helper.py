import machine
from time import sleep
from umqttsimple import MQTTClient, MQTTException

class MQTTHelper:
    def __init__(self, mqtt_server, mqtt_port, mqtt_user, mqtt_passw, client_id, topic_pub):
        self.mqtt_server = mqtt_server
        self.mqtt_port = mqtt_port
        self.mqtt_user = mqtt_user
        self.mqtt_passw = mqtt_passw
        self.client_id = client_id
        self.topic_pub = topic_pub
        self.client = None
        try:
            self.client = MQTTClient(self.client_id, self.mqtt_server, self.mqtt_port, self.mqtt_user, self.mqtt_passw)        
        except OSError as e:
            print('Failed to Initialize MQTT broker.')

    def mqtt_connect(self):
        try:
            self.client.connect()
            print('Connected to %s MQTT broker' % (self.mqtt_server))
        except OSError as e:
            print('Failed to connect to MQTT broker. Reconnecting...')
            self.restart_and_reconnect()
        except MQTTException as e:
            # Broker lehnt die Anmeldung ab (z.B. falsches Passwort). Ein Neustart
            # hilft hier nicht, deshalb Fehler an den Aufrufer weitergeben.
            self.client.sock.close()
            raise OSError('MQTT broker {} rejected the connection (return code {}), check user and password'.format(self.mqtt_server, e.args[0]))

    def restart_and_reconnect(self):
        sleep(5)
        machine.reset()

    def mqtt_disconnect(self):
        if self.client is not None:
            self.client.disconnect()
            print('Disconnected from %s MQTT broker' % (self.mqtt_server))

    def mqtt_publish(self, topic, message, retain=False, qos=0):
        if self.client is not None:
            try:
                self.client.publish(topic, message, retain, qos)
                print("Published: ", message, " to topic: ", topic)
            except OSError as e:
                print("Failed to publish message. Reconnecting...")
                self.restart_and_reconnect()
        else:
            print("MQTT client is not connected. Cannot publish message.")

    def mqtt_set_callback(self, callback):
        if self.client is not None:
            self.client.set_callback(callback)
            print("MQTT callback set.")
        else:
            print("MQTT client is not connected. Cannot set callback.")

    def mqtt_subscribe(self, topic, qos=0):
        if self.client is not None:
            self.client.subscribe(topic, qos)
            print("Subscribed to topic: ", topic)
        else:
            print("MQTT client is not connected. Cannot subscribe to topic.")

    def mqtt_check_msg(self):
        if self.client is not None:
            try:
                self.client.check_msg()
            except OSError as e:
                print("Failed to check messages. Reconnecting...")
                self.restart_and_reconnect()
        else:
            print("MQTT client is not connected. Cannot check messages.")
