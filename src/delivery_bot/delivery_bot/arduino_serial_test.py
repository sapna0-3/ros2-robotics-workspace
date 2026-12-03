
import serial
import time

# Connect to Arduino
arduino = serial.Serial('/dev/ttyUSB0', 9600, timeout=2)

# Wait for Arduino to initialize
time.sleep(2)

print("Connected to Arduino!")
print("Reading ultrasonic sensor...")

try:
    while True:
        data = arduino.readline().decode('utf-8', errors='replace').strip()

        if data:
            print(data)

except KeyboardInterrupt:
    print("Stopping sensor reading...")

finally:
    arduino.close()
    print("Serial connection closed.")
