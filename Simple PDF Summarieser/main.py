from dotenv import load_dotenv
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from langchain.messages import HumanMessage,SystemMessage
from langchain.agents import create_agent
console=Console()

load_dotenv()


@tool

def pdf_load():
    """Load the PDF"""
    path=input("Enter your pdf path : ")
    loader=PyPDFLoader(path)
    
    docs=loader.load()
    content='\n'.join(doc.page_content for doc in docs)
    return content

model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
agent=create_agent(
    model=model,
    tools=[pdf_load]
)

response=agent.invoke({
    "messages":[HumanMessage("Use the pdf_load tool to read the PDF and give me its summary.")]

})

print(response['messages'][-1].content[0]['text'])





