
from pathlib import Path
import networkx as nx

PROJECT_DIR = Path(__file__).resolve().parent.parent

GRAPH_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "knowledge_graph"
    / "kwa_knowledge_graph.graphml"
)

# Load the saved Knowledge Graph
graph = nx.read_graphml(GRAPH_FILE)

print("URBANMIND - KWA KNOWLEDGE GRAPH SEARCH")
print("--------------------------------------")

# Find available locations
locations = [
    (node_id, data["name"])
    for node_id, data in graph.nodes(data=True)
    if data.get("node_type") == "Location"
]

print("\nAvailable locations:")

for index, (_, name) in enumerate(locations, start=1):
    print(f"{index}. {name}")

# Get location from user
search_location = input("\nEnter a location name: ").strip().lower()

matched = [
    node_id
    for node_id, name in locations
    if search_location in name.lower()
]

if not matched:
    print("\nNo matching location found.")
else:
    for location_id in matched:

        print("\nLocation:", graph.nodes[location_id]["name"])
        print("\nRelated audit observations:")

        observations_found = False

        # Find observations connected to this location
        for observation_id in graph.predecessors(location_id):

            data = graph.nodes[observation_id]

            if data.get("node_type") == "AuditObservation":
                observations_found = True

                print("\nObservation ID:", data["observation_id"])
                print("Category:", data["category"])
                print("Description:", data["description"])
                print("Status:", data["status"])
                print("Source page:", data["source_page"])

        if not observations_found:
            print("No audit observations found.")

print("\nSearch completed.")
