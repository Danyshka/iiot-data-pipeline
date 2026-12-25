import json
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import os
from dotenv import load_dotenv

load_dotenv()


mqtt_broker = "localhost"
mqtt_topic = "factory/line1/sensor1"


influx_url = "http://localhost:8086"
influx_token = os.getenv("INFLUX_TOKEN")
influx_org = "193afd5348578564"
influx_bucket = "sensor_data"


influx_client = InfluxDBClient(
    url=influx_url,
    token=influx_token,
    org=influx_org
)
buckets_api = influx_client.buckets_api()
for b in buckets_api.find_buckets().buckets:
    print("Found bucket:", b.name, "OrgID:", b.org_id)
write_api = influx_client.write_api(write_options=SYNCHRONOUS)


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
        print(f"Saved to DB: Temp={data['temperature']}, Vib={data['vibration']}")

    except Exception as e:
        print(f"Error writing to DB: {e}")


mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_client.on_message = on_message
mqtt_client.connect(mqtt_broker, 1883)
mqtt_client.subscribe(mqtt_topic)

print("DB writer started. Listening to MQTT...")
mqtt_client.loop_forever()