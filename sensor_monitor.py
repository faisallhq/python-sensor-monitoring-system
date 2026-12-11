import random
import csv
from datetime import datetime


# Sensor safety thresholds
MAX_TEMPERATURE = 60.0
MAX_MAGNETIC_FIELD = 100.0


def generate_sensor_readings():
    """Generate simulated sensor readings."""

    temperature = round(random.uniform(20, 75), 2)
    magnetic_field = round(random.uniform(20, 150), 2)

    return temperature, magnetic_field


def analyse_readings(temperature, magnetic_field):
    """Check whether sensor readings exceed safety limits."""

    alerts = []

    if temperature > MAX_TEMPERATURE:
        alerts.append("HIGH TEMPERATURE")

    if magnetic_field > MAX_MAGNETIC_FIELD:
        alerts.append("HIGH MAGNETIC FIELD")

    if alerts:
        status = "WARNING"
    else:
        status = "NORMAL"

    return status, alerts


def save_readings(records):
    """Save sensor readings to a CSV file."""

    with open("sensor_readings.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Temperature (C)",
            "Magnetic Field (uT)",
            "Status"
        ])

        writer.writerows(records)


def main():
    records = []

    print("SENSOR DATA MONITORING SYSTEM")
    print("--------------------------------")

    for number in range(1, 11):
        temperature, magnetic_field = generate_sensor_readings()

        status, alerts = analyse_readings(
            temperature,
            magnetic_field
        )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"\nReading {number}")
        print(f"Temperature: {temperature} C")
        print(f"Magnetic Field: {magnetic_field} uT")
        print(f"Status: {status}")

        for alert in alerts:
            print(f"ALERT: {alert}")

        records.append([
            timestamp,
            temperature,
            magnetic_field,
            status
        ])

    save_readings(records)

    print("\n--------------------------------")
    print("Monitoring completed.")
    print("Readings saved to sensor_readings.csv")


if __name__ == "__main__":
    main()
      
