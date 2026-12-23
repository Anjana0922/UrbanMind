
from pathlib import Path
import networkx as nx

PROJECT_DIR = Path(__file__).resolve().parent.parent

GRAPH_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "knowledge_graph"
    / "urbanmind_infrastructure_graph.graphml"
)

graph = nx.read_graphml(GRAPH_FILE)

print("URBANMIND GRAPH VERIFICATION")
print("--------------------------------")

expected = {
    "Road": 1591,
    "Drainage": 122,
    "AuditObservation": 8,
    "StudyArea": 1
}

actual = {}

for _, data in graph.nodes(data=True):
    node_type = data.get("node_type", "Unknown")
    actual[node_type] = actual.get(node_type, 0) + 1

for node_type, expected_count in expected.items():
    actual_count = actual.get(node_type, 0)

    print(
        f"{node_type}: {actual_count} "
        f"(Expected: {expected_count})"
    )

    if actual_count != expected_count:
        print("WARNING: Count mismatch!")

print("\nTotal nodes:", graph.number_of_nodes())
print("Total relationships:", graph.number_of_edges())

print("\nVerification completed!")
