#include <TinyGPSPlus.h>
#include <HardwareSerial.h>

TinyGPSPlus gps;
HardwareSerial gpsSerial(2);

void setup() {
  Serial.begin(115200);
  gpsSerial.begin(9600, SERIAL_8N1, 16, 17);
}

void loop() {
  while (gpsSerial.available()) gps.encode(gpsSerial.read());

  static unsigned long t = 0;
  if (millis() - t > 2000) {
    t = millis();
    Serial.print("Sats: ");
    Serial.print(gps.satellites.value());
    if (gps.location.isValid()) {
      Serial.print("  Lat: ");
      Serial.print(gps.location.lat(), 6);
      Serial.print("  Lng: ");
      Serial.println(gps.location.lng(), 6);
    } else {
      Serial.println("  no fix");
    }
  }
}
  
