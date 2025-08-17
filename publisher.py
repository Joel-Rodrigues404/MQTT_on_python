import paho.mqtt.client as mqtt

mqtt_client = mqtt.Client(client_id="meu_Publisher")
mqtt_client.connect(host="localhost", port=1883)

mqtt_client.publish(topic="/messages", payload='{"Minha": "Mensagem"}')

