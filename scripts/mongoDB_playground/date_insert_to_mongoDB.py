from pymongo import MongoClient
import pandas as pd
import os

client = MongoClient('mongodb+srv://20109685_db_user:pKKoVQ0OBvQJfjgp@cluster0.izzelht.mongodb.net/')
db = client['TOEFL_READING_ARTICLE']
collection = db['articles_collection']

base_dir = os.path.dirname(os.path.abspath(__file__))

csv_file_1 = os.path.join(base_dir,"..","..","original_data","TOEFL_Reading_content.csv")
csv_file_2 = os.path.join(base_dir,"..","..","original_data","TOEFL_Reading_content (1).csv")

df_1 = pd.read_csv(csv_file_1)
df_2 = pd.read_csv(csv_file_2)

df = pd.concat([df_1,df_2], ignore_index=True)

df = df.drop_duplicates(subset=["Title"], keep="first").reset_index(drop=True)

collection.create_index("file_name", unique=True)

for index, row in df.iterrows():
    title = str(row["Title"])
    content = str(row["Content"])

    collection.update_one(
        {"file_name": title},
        {"$set": {"content": content}},
        upsert=True
    )
    print(f"Inserted document with ID: {collection.find_one({'file_name': title})['_id']}")

