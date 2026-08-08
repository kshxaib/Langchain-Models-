from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

result = llm.invoke("Explain the current weather in India and Pakistan in short and simple.")

print(result.content)