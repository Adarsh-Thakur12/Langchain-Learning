from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-0.6B",
    # provider="featherless-ai",
    task="text-generation",
    # max_new_tokens=500
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("who is the prime minister of india?")

print(result)