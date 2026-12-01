from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.9, max_retries=5)  # replace with a model you have access to
result = model.invoke("what is the capital of India?")
print(result.content)