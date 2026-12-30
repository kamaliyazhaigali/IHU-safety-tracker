import math
def parse_gga(line):
 parts = line.split(",")
 if parts[2] =="":
    return None
# широта
 lat_raw = parts[2]
 lat_deg = float(lat_raw[:2])
 lat_min = float(lat_raw[2:])
 lat = lat_deg + lat_min / 60
 if parts[3] == "S":
    lat = -lat

# долгота
 lon_raw = parts[4]
 lon_deg = float(lon_raw[:3])
 lon_min = float(lon_raw[3:])
 lon = lon_deg + lon_min / 60
 if parts[5] == "W":
    lon = -lon
 return lat, lon
def distance_m(lat1, lon1, lat2, lon2):
   R = 6371000
   p1 = math.radians(lat1)
   p2 = math.radians(lat2)
   dp = math.radians(lat2 - lat1)
   dl = math.radians(lon2 - lon1)
   a = math.sin(dp/2)**2 + math.cos(p1) * math.cos(p2) * math.sin(dl/2)**2
   return 2 * R * math.asin(math.sqrt(a)
                            )
print(parse_gga("$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47"))
print(parse_gga("$GPGGA,131330.00,,,,,0,03,65.18,,,,,,*6C"))
print(distance_m(0, 0, 0, 1))