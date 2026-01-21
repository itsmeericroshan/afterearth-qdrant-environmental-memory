from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

# Connect to local Qdrant
client = QdrantClient(host="localhost", port=6333)

COLLECTION = "environmental_memory"

# Recreate collection (simple and fine for demo)
client.recreate_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(size=4, distance=Distance.COSINE),
)

# Insert some dummy "environment memory"
points = [
    PointStruct(
        id=1,
        vector=[0.1, 0.2, 0.3, 0.4],
        payload={"event": "Forest cleared in 2015", "impact": "Flood in 2020"},
    ),
    PointStruct(
        id=2,
        vector=[0.11, 0.19, 0.29, 0.41],
        payload={"event": "Lake polluted in 2012", "impact": "Water shortage in 2019"},
    ),
]

client.upsert(collection_name=COLLECTION, points=points)

# Query using NEW API
results = client.query_points(
    collection_name=COLLECTION,
    prefetch=[],
    query=[0.1, 0.2, 0.3, 0.39],
    limit=1,
)

print("\n🌍 Query Result:")
for r in results.points:
    print(r.payload)
