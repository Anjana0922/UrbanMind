
import csv
from pathlib import Path
import networkx as nx

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input CSV
INPUT_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_observations_structured.csv"
)

# Output folder
OUTPUT_DIR = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "knowledge_graph"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "kwa_knowledge_graph.graphml"


def build_graph():

    # Create a directed graph
    graph = nx.DiGraph()

    # Read structured observations
    with open(INPUT_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    # Create a shared source-document node
    source_name = "IAR-Project-dn-kottayam.pdf"
    source_id = f"source::{source_name}"

    graph.add_node(
        source_id,
        node_type="SourceDocument",
        name=source_name
    )

    for record in records:

        # Create unique node IDs
        location_id = f"location::{record['location']}"
        project_id = f"project::{record['project_name']}"
        infrastructure_id = (
            f"infrastructure::{record['infrastructure_type']}"
        )
        observation_id = f"observation::{record['observation_id']}"

        # Location node
        graph.add_node(
            location_id,
            node_type="Location",
            name=record["location"]
        )

        # Project node
        graph.add_node(
            project_id,
            node_type="Project",
            name=record["project_name"]
        )

        # Infrastructure type node
        graph.add_node(
            infrastructure_id,
            node_type="InfrastructureType",
            name=record["infrastructure_type"]
        )

        # Audit observation node
        graph.add_node(
            observation_id,
            node_type="AuditObservation",
            observation_id=record["observation_id"],
            category=record["category"],
            description=record["description"],
            status=record["status"],
            affected_consumers=record["affected_consumers"],
            audit_date=record["audit_date"],
            source_page=record["source_page"],
            data_origin=record["data_origin"]
        )

        # Create relationships
        graph.add_edge(
            location_id,
            project_id,
            relationship="HAS_PROJECT"
        )

        graph.add_edge(
            project_id,
            infrastructure_id,
            relationship="INVOLVES_INFRASTRUCTURE"
        )

        graph.add_edge(
            project_id,
            observation_id,
            relationship="HAS_AUDIT_OBSERVATION"
        )

        graph.add_edge(
            observation_id,
            location_id,
            relationship="OBSERVED_AT"
        )

        graph.add_edge(
            observation_id,
            source_id,
            relationship="SUPPORTED_BY"
        )

    # Save graph
    nx.write_graphml(graph, OUTPUT_FILE)

    # Display summary
    print("KWA KNOWLEDGE GRAPH")
    print("--------------------------------")

    print("Input observations:", len(records))
    print("Total graph nodes:", graph.number_of_nodes())
    print("Total graph relationships:", graph.number_of_edges())

    print("\nNode types:")

    node_types = {}

    for _, attributes in graph.nodes(data=True):
        node_type = attributes["node_type"]
        node_types[node_type] = node_types.get(node_type, 0) + 1

    for node_type, count in sorted(node_types.items()):
        print(f"{node_type}: {count}")

    print("\nRelationship types:")

    relationship_types = {}

    for _, _, attributes in graph.edges(data=True):
        relationship = attributes["relationship"]
        relationship_types[relationship] = (
            relationship_types.get(relationship, 0) + 1
        )

    for relationship, count in sorted(relationship_types.items()):
        print(f"{relationship}: {count}")

    print("\nGraph saved to:")
    print(OUTPUT_FILE)

    print("\nKnowledge Graph created successfully!")


if __name__ == "__main__":
    build_graph()
