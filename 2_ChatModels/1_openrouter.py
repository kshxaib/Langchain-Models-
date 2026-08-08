from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenRouter(model="openai/gpt-oss-20b:free", temperature=0.7)

result = llm.invoke("Something the about weather in India.")

print(result.content)