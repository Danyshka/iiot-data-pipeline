# IIoT Data Pipeline (Industrie 4.0)

End-to-End IIoT-Datenpipeline zur Erfassung, Speicherung und Visualisierung von Sensordaten in Echtzeit.

## Architektur
Python Sensor-Simulator -> MQTT-Broker (Eclipse Mosquitto) -> Python Consumer -> InfluxDB (Time-Series DB) -> Grafana Dashboard

## Technologie-Stack
- **Python** (paho-mqtt, influxdb-client, python-dotenv)
- **Docker & Docker Compose**
- **MQTT** (Mosquitto)
- **InfluxDB 2.7** (Zeitreihendatenbank)
- **Grafana** (Visualisierung / Dashboards)

## Projektstruktur
- `docker-compose.yml` – startet Mosquitto, InfluxDB und Grafana inkl. persistenter Volumes
- `scripts/sensor.py` – simuliert einen Fabrik-Sensor und publiziert JSON-Daten via MQTT
- `scripts/db_writer.py` – abonniert MQTT-Topics und schreibt Messwerte in InfluxDB
- `scripts/subscriber.py` – einfacher MQTT-Test-Subscriber

## Schnellstart
1. Repository klonen
2. `.env` Datei in `scripts/` erstellen (Vorlage: `.env.example`) und den InfluxDB-Token eintragen
3. Infrastruktur starten:
   ```bash
   docker compose up -d
4. Python-Abhängigkeiten installieren:
   ```bash
   pip install paho-mqtt influxdb-client python-dotenv
5. Sensor und DB-Writer starten (in zwei separaten Terminals):
   ```bash
   python scripts/sensor.py
   python scripts/db_writer.py
6. Grafana öffnen: 
   http://localhost:3000 (Dashboard: "Factory Line 1")
