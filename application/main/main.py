import time
from ..configs.broker_configs import mqtt_broker_config
from .mqtt_connection.mqtt_client_connection import MQTTClientConnection

def start():
    mqtt_client_connection = MQTTClientConnection(
        mqtt_broker_config['HOST'],
        mqtt_broker_config['PORT'],
        mqtt_broker_config['CLIENT_NAME'],
        mqtt_broker_config['KEEPALIVE']
    )

    mqtt_client_connection.start_connection()

    while True: time.sleep(0.001)
