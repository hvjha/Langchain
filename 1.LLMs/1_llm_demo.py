# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv

# load_dotenv()
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.9)  # replace with a model you have access to
# result = llm.invoke("what is the capital of India?")
# print(result.content)


from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.9, max_retries=5)  # replace with a model you have access to
result = llm.invoke("what is the capital of India?")
print(result.content)