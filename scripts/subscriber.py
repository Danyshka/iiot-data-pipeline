import paho.mqtt.client as mqtt
broker = "localhost"
port = 1883
topic = "factory/line1/sensor1"


def on_message(client, userdata, msg):
    print(f'Получено из {msg.topic}: {msg.payload.decode()}')


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(broker, port)


client.subscribe(topic)
print(f"Слушаем топик {topic}...")

client.loop_forever()