import pymongo
from pymongo.mongo_client import MongoClient
from pymongo.operations import SearchIndexModel
import time

client = MongoClient('mongodb+srv://20109685_db_user:pKKoVQ0OBvQJfjgp@cluster0.izzelht.mongodb.net/')

database = client['TOEFL_READING_ARTICLE']
collection = database['articles_collection']

# Create index model, then create the search index
search_index_model = SearchIndexModel(
    definition={
        "fields":[
            {
                "type": "vector",
                "path": "plot_embedding_voyage_3_large",
                "numDimensions": 2048,
                "similarity": "dotProduct",
                "quantization": "scalar"
            }
        ]
    },
    name = "vector_index",
    type = "vectorSearch"
    )

result = collection.create_search_index(search_index_model)
print("New search index named" + result + " is  building.")

#Wait for initial sync to complete
print("Polling to check if the index is ready. This may take a few minutes...")
predicate = None
if predicate is None:
    predicate = lambda index: index.get("queryable") is True

while True:
    indices = list(collection.list_search_indexes(result))
    if len(indices) and predicate(indices[0]):
        print("Index is ready!")
        break
    time.sleep(5)

print(result + " is ready for use.")

client.close()