import weaviate

# 连接到本地 Weaviate 实例
client = weaviate.connect_to_local()

# 检查连接是否成功
print(client.is_ready())