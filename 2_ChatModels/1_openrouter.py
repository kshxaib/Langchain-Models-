from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenRouter(model="openai/gpt-oss-20b:free", temperature=0.7)

result = llm.invoke("Tell me something about DSA")

print(result.content)