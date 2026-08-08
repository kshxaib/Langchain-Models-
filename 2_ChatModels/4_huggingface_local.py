from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

os.environ['HF_HOME'] = "D:/huggingface/cache"

llm = HuggingFacePipeline.from_model_id(
    model_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",
    pipeline_kwargs={
    "temperature": 0.7,
    "max_new_tokens": 256,
}
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("Hello, how are you? and what is your name?")

print(result.content)