from fastapi import FastAPI, Header
from utils.intent import detect_intent
from tools.sales_tool import fetch_sales
from analysis.sales_analysis import analyze_sales
from analysis.llm_sales_analysis import analyze_sales_with_llm

app = FastAPI()


@app.get("/chat")
def chat(query: str, authorization: str = Header(None)):

    token = authorization  

    intent = detect_intent(query)

    if intent == "sales":
        data = fetch_sales(token)
        answer = analyze_sales_with_llm(query, data)
        return {
            "query": query,
            "answer": answer
        }

    return {
        "answer": "I don’t understand this yet."
    }