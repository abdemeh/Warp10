import requests
import time
import random

WARP10_URL = "http://127.0.0.1:8080/api/v0"
WRITE_TOKEN = "1fIZTGXrZOutauYrEHBnwdtUlvcKMbeJLT.2flEoxVSsBtzOG3OwodriDJkq9fd3V_YGU7o_WWY4tHvJM8.nUyEuB1C5Ow_4_JKkDcceqwvRJQIJYyV_BV"

def generate_server_data():
    print("Generation de donnees massives (Serveur Cloud) : CPU, RAM, Latency, Status, Geo, Mode...")
    metrics = []
    base_timestamp = int(time.time() * 1000000)
    
    datacenters = [
        {"name": "Paris-1",     "rack": "Rack-FR-01", "server": "Node-FR-A", "lat": 48.8566, "lon": 2.3522},
        {"name": "Frankfurt-1", "rack": "Rack-DE-01", "server": "Node-DE-A", "lat": 50.1109, "lon": 8.6821},
        {"name": "Madrid-1",    "rack": "Rack-ES-01", "server": "Node-ES-A", "lat": 40.4168, "lon": -3.7038}
    ]
    
    for dc in datacenters:
        cpu_load = random.uniform(40.0, 60.0)
        ram_usage = random.randint(4096, 8192)
        latency = random.uniform(10.0, 20.0)
        is_online = "T"
        lat, lon = dc["lat"], dc["lon"]
        cooling_mode = "'NORMAL'"
        
        labels = f"region=EU,datacenter={dc['name']},rack={dc['rack']},server={dc['server']}"
        
        for i in range(200):
            ts = base_timestamp - (200 - i) * 60000000
            
            cpu_load += random.uniform(-5.0, 5.0)
            cpu_load = max(0.0, min(100.0, cpu_load))
            metrics.append(f"{ts}// server.cpu.load{{{labels},metric=CPU}} {cpu_load:.2f}")
            
            ram_usage += int(random.uniform(-100, 100))
            ram_usage = max(1024, min(16384, ram_usage))
            metrics.append(f"{ts}// server.ram.usage{{{labels},metric=RAM}} {ram_usage}")
            
            latency += random.uniform(-1.0, 1.0)
            metrics.append(f"{ts}// server.network.latency{{{labels},metric=Latency}} {latency:.2f}")
            
            if random.random() < 0.03:
                is_online = "F" if is_online == "T" else "T"
            metrics.append(f"{ts}// server.status{{{labels},metric=Status}} {is_online}")
            
            if cpu_load > 85.0:
                cooling_mode = "'TURBO'"
            elif cpu_load < 20.0:
                cooling_mode = "'ECO'"
            else:
                cooling_mode = "'NORMAL'"
            metrics.append(f"{ts}// server.cooling.mode{{{labels},metric=Cooling}} {cooling_mode}")
            
            lat += random.uniform(-0.0001, 0.0001)
            lon += random.uniform(-0.0001, 0.0001)
            metrics.append(f"{ts}/{lat:.5f}:{lon:.5f}/ server.engineer.location{{{labels},metric=Geo}} 'Patroling'")
        
    payload = "\n".join(metrics)
    headers = {"X-Warp10-Token": WRITE_TOKEN}
    
    print("Sending Datacenter telemetry to Warp 10...")
    res = requests.post(f"{WARP10_URL}/update", headers=headers, data=payload)
    
    if res.status_code == 200:
        print("Success! Server metrics injected in Warp 10.")
    else:
        print(f"Error: {res.text}")

if __name__ == "__main__":
    generate_server_data()
