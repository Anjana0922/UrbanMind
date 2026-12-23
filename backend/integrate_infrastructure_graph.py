
import json
from pathlib import Path

import networkx as nx
import shapefile


PROJECT_DIR = Path(__file__).resolve().parent.parent

GRAPH_FILE = (
    PROJECT_DIR / "datasets" / "processed" /
    "knowledge_graph" / "kwa_knowledge_graph.graphml"
)

ROAD_FILE = (
    PROJECT_DIR / "datasets" / "processed" /
    "roads" / "Kottayam_roads.shp"
)

DRAINAGE_FILE = (
    PROJECT_DIR / "datasets" / "raw" /
    "drainage" / "Kottayam_drains.geojson"
)

OUTPUT_FILE = (
    PROJECT_DIR / "datasets" / "processed" /
    "knowledge_graph" / "urbanmind_infrastructure_graph.graphml"
)


def add_road_nodes(graph):

    reader = shapefile.Reader(str(ROAD_FILE))
    fields = [field[0] for field in reader.fields[1:]]

    road_count = 0

    for index, record in enumerate(reader.iterRecords(), start=1):

        attributes = dict(zip(fields, record))

        road_code = str(attributes.get("ER_ID", "")).strip()

        # Use a unique ID for every source record.
        road_node_id = f"road_feature::{index:05d}"

        graph.add_node(
            road_node_id,
            node_type="Road",
            source_record_number=index,
            er_id=road_code,
            name=str(attributes.get("RoadName", "")),
            road_category=str(attributes.get("RoadCatego", "")),
            road_owner=str(attributes.get("RoadOwner", "")),
            block_id=str(attributes.get("BLOCK_ID", "")),
            district_code=str(attributes.get("DISTRICT_I", "")),
            source="Kerala road network dataset"
        )

        graph.add_edge(
            "area::Kottayam",
            road_node_id,
            relationship="CONTAINS_ROAD"
        )

        road_count += 1

    return road_count


def add_drainage_nodes(graph):

    with open(DRAINAGE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    drainage_count = 0

    for index, feature in enumerate(data["features"], start=1):

        properties = feature.get("properties", {})
        osm_id = properties.get("@id", f"unknown_{index}")

        drainage_node_id = f"drainage_feature::{index:05d}"

        graph.add_node(
            drainage_node_id,
            node_type="Drainage",
            osm_id=str(osm_id),
            name=str(properties.get("name", "Unnamed drainage")),
            waterway=str(properties.get("waterway", "")),
            geometry_type=feature.get("geometry", {}).get("type", ""),
            source="OpenStreetMap"
        )

        graph.add_edge(
            "area::Kottayam",
            drainage_node_id,
            relationship="CONTAINS_DRAINAGE"
        )

        drainage_count += 1

    return drainage_count


def main():

    if not GRAPH_FILE.exists():
        raise FileNotFoundError("Existing KWA graph not found.")

    if not ROAD_FILE.exists():
        raise FileNotFoundError("Kottayam road dataset not found.")

    if not DRAINAGE_FILE.exists():
        raise FileNotFoundError("Kottayam drainage dataset not found.")

    # Always load the original KWA graph.
    graph = nx.read_graphml(GRAPH_FILE)

    graph.add_node(
        "area::Kottayam",
        node_type="StudyArea",
        name="Kottayam",
        district="Kottayam",
        state="Kerala",
        country="India"
    )

    roads_added = add_road_nodes(graph)
    drainage_added = add_drainage_nodes(graph)

    nx.write_graphml(graph, OUTPUT_FILE)

    # Count nodes by type.
    summary = {}

    for _, attributes in graph.nodes(data=True):
        node_type = attributes.get("node_type", "Unknown")
        summary[node_type] = summary.get(node_type, 0) + 1

    print("URBANMIND INFRASTRUCTURE GRAPH")
    print("--------------------------------")
    print("Road records added:", roads_added)
    print("Drainage features added:", drainage_added)

    print("\nNode type summary:")

    for node_type, count in sorted(summary.items()):
        print(f"{node_type}: {count}")

    print("\nTotal graph nodes:", graph.number_of_nodes())
    print("Total graph relationships:", graph.number_of_edges())

    print("\nExpanded graph saved to:")
    print(OUTPUT_FILE)

    print("\nIntegration completed successfully!")


if __name__ == "__main__":
    main()
