import json
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import os
from dotenv import load_dotenv

load_dotenv()

# --- 1. Настройки MQTT ---
mqtt_broker = "localhost"
mqtt_topic = "factory/line1/sensor1"

# --- 2. Настройки InfluxDB ---
influx_url = "http://localhost:8086"
influx_token = os.getenv("INFLUX_TOKEN")
influx_org = "193afd5348578564"
influx_bucket = "sensor_data"

# --- 3. Создаём клиента для InfluxDB ---
influx_client = InfluxDBClient(
    url=influx_url,
    token=influx_token,
    org=influx_org
)
buckets_api = influx_client.buckets_api()
for b in buckets_api.find_buckets().buckets:
    print("Вижу бакет:", b.name, "OrgID:", b.org_id)
write_api = influx_client.write_api(write_options=SYNCHRONOUS)

# --- 4. Функция обработки сообщений ---
def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        data = json.loads(payload)

        point = (
            Point("machine_status")
            .tag("line", "line1")
            .field("temperature", float(data["temperature"]))
            .field("vibration", float(data["vibration"]))
        )

        write_api.write(bucket=influx_bucket, org=influx_org, record=point)
        print(f"Сохранено в БД: Temp={data['temperature']}, Vib={data['vibration']}")

    except Exception as e:
        print(f"Ошибка записи в БД: {e}")

# --- 5. Создаём клиента для MQTT (другое имя!) ---
mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_client.on_message = on_message
mqtt_client.connect(mqtt_broker, 1883)
mqtt_client.subscribe(mqtt_topic)

print("Скрипт записи в БД запущен. Слушаю MQTT...")
mqtt_client.loop_forever()