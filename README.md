# IHU (I Hear You)

Children with autism may wander off and be unable to ask for help. IHU is my early attempt to build a wearable that tells a trusted adult where they are.

<img src="prototype.jpg" width="250"> <img src="gps.jpg" width="250"> <img src="esp32.jpg" width="250">

## What works now
- ESP32 reads data from a GY-NEO6MV2 GPS module
- Position fix obtained on a balcony (accuracy still needs work)
- Python script parses GGA sentences and calculates distance (tested on sample data)

## Not done yet
- SOS button
- Cellular module and sending location to a server
- Safe zone alerts on the device (distance is calculated only in Python so far)
- Mobile app for parents
- Battery power
- Wearable case
- Indoor positioning

## Wiring
| GPS | ESP32 |
|-----|-------|
| TX  | GPIO16 |
| RX  | GPIO17 |
| VCC | 3V3 |
| GND | GND |

## Files
- `gps_fix.ino`: ESP32 sketch
- `gps_parser.py`: GGA parser and distance calculation
