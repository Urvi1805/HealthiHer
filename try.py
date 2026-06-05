from flask import Flask, request, jsonify
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

app = Flask(__name__)
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model_name="mixtral-8x7b-32768", api_key=GROQ_API_KEY)

def get_health_recommendations(user_data):
    prompt = PromptTemplate(
        input_variables=["user_details"],
        template="Provide a personalized health guide for:\n{user_details}"
    )
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(user_details=user_data)

@app.route("/get_recommendation", methods=["POST"])
def get_recommendation():
    data = request.json
    user_details = data.get("user_details", "")
    recommendations = get_health_recommendations(user_details)
    return jsonify({"recommendations": recommendations})

if __name__ == "__main__":
    app.run(debug=True)
