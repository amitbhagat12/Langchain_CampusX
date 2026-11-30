from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-6-luna") 
# max_completion_tokens parameter is used for controlling the maximum number of tokens in the generated response. It helps to limit the length of the output and manage token usage effectively.

result = model.invoke("What is the capital of Bhutan?")

print(result.content)

