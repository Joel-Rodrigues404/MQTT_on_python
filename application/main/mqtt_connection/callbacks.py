from ...configs.broker_configs import mqtt_broker_config

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f'Cliente contectado com sucesso: {client}')
        client.subscribe(mqtt_broker_config["TOPIC"])
    else:
        print(f'Erro ao me conectar!!!, codigo = {rc}')

def on_subscribe(client, userdata, mid, granted_qos):
    print(f'Cliente subscribe at {mqtt_broker_config["TOPIC"]}')
    print(f'QOS: {granted_qos}')

def on_message(client, userdata, message):
    print(f'Mensagem recebida!!')
    print(client)
    print(message.payload)
