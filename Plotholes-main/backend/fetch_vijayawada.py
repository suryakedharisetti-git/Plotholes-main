import osmnx as ox
import os
import json

def fetch_data():
    place_name = "Vijayawada, Andhra Pradesh, India"
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    
    print(f"Fetching street network for {place_name}...")
    # Download the street network
    G = ox.graph_from_place(place_name, network_type='drive')
    
    # Save as GraphML
    graph_path = os.path.join(base_dir, 'vijayawada_graphml.graphml')
    ox.save_graphml(G, graph_path)
    print(f"Saved graph to {graph_path}")
    
    print(f"Fetching boundaries for {place_name}...")
    # Download the boundaries
    gdf = ox.geocode_to_gdf(place_name)
    
    # Ensure it has the properties expected by the frontend/backend or adapt them
    # The current app expects 'neighborhood' and 'borough' in properties
    # We'll just add them if missing, using the place name
    
    # Convert to GeoJSON structure
    geojson_data = json.loads(gdf.to_json())
    
    # Post-process to ensure properties exist
    for feature in geojson_data['features']:
        props = feature['properties']
        if 'neighborhood' not in props:
            props['neighborhood'] = props.get('name', 'Vijayawada')
        if 'borough' not in props:
            props['borough'] = 'Vijayawada'
            
    geojson_path = os.path.join(base_dir, 'vijayawada_neighborhoods.geojson')
    with open(geojson_path, 'w') as f:
        json.dump(geojson_data, f)
    print(f"Saved boundaries to {geojson_path}")

if __name__ == "__main__":
    fetch_data()
