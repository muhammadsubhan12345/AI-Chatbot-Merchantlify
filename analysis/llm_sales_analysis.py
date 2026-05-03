from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o-mini")

def analyze_sales_with_llm(query, data):

    prompt = ChatPromptTemplate.from_template("""
You are a business analyst AI.

User Question:
{query}

Sales Data:
{data}

Your task:
- Analyze the data
- Explain clearly why sales are low or high
- Give business insights
- Be concise

Answer:
""")

    chain = prompt | llm

    response = chain.invoke({
        "query": query,
        "data": data
    })

    return response.content