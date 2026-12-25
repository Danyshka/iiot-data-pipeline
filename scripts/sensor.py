import paho.mqtt.client as mqtt
import time
import json
import random


broker = "localhost"
port = 1883
topic = "factory/line1/sensor1"


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(broker, port)


print("Sensor simulator started. Publishing data...")


try:
    while True:
        data = {"temperature": round(random.uniform(20.0, 30.0), 2),
            "vibration": round(random.uniform(0.1, 5.0), 2)}
        
        payload = json.dumps(data)
        client.publish(topic, payload)

        print(f"Published to {topic}: {payload}")
        time.sleep(2)

except KeyboardInterrupt:
    print("\nSensor stopped.")
    client.disconnect()
