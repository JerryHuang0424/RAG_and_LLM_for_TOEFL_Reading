from pymongo import MongoClient
from openai import OpenAI
import time

# 1. 连接 MongoDB
client = MongoClient("你的Atlas连接字符串")
db = client["your_database"]
collection = db["your_collection"]

# 2. 初始化 OpenAI
openai_client = OpenAI()  # 确保你已经设置了 OPENAI_API_KEY 环境变量
# 3. 找出没有 embedding 的文档
documents = collection.find(
    {"plot_embedding": {"$exists": False}},
    {"plot": 1}
)

for doc in documents:
    text = doc.get("plot", "")
    
    if not text.strip():
        continue

    # 4. 生成 embedding
    response = openai_client.embeddings.create(
        model="text-embedding-3-large",
        input=text
    )

    embedding = response.data[0].embedding

    # 5. 写入数据库
    collection.update_one(
        {"_id": doc["_id"]},
        {"$set": {"plot_embedding": embedding}}
    )

    print(f"Updated document {doc['_id']}")
    time.sleep(0.5)  # 防止速率限制

client.close()