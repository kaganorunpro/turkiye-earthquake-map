import folium

earthquakes = [
    {"city": "Hatay", "magnitude": 7.8, "lat": 36.2021, "lon": 36.1600},
    {"city": "Kahramanmaras", "magnitude": 7.5, "lat": 37.5753, "lon": 36.9228},
    {"city": "Gaziantep", "magnitude": 6.4, "lat": 37.0662, "lon": 37.3833},
    {"city": "Adiyaman", "magnitude": 6.3, "lat": 37.7648, "lon": 38.2786},
    {"city": "Malatya", "magnitude": 5.9, "lat": 38.3552, "lon": 38.3095}
]

m = folium.Map(location=[38.0, 35.0], zoom_start=6)

for earthquake in earthquakes:
    folium.CircleMarker(
        location=[earthquake["lat"], earthquake["lon"]],
        radius=earthquake["magnitude"] * 2,
        popup=f'{earthquake["city"]}: Magnitude {earthquake["magnitude"]}',
        fill=True
    ).add_to(m)

m.save("turkiye_earthquake_map.html")

print("Map created successfully: turkiye_earthquake_map.html")
