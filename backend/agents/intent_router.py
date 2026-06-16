import json
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def route_intent(question):
    
    prompt = f"""

You are an Enterprise AI Query Router.

Classify the query into:

QUERY TYPES:
- analytics
- forecast
- recommendation
- dashboard
- workflow
- report
- knowledge

DOMAIN RULES:
- domain must be one of: ticket, employee, order, fraud, enterprise
- If the query explicitly mentions ticket, employee, order, or fraud
  (or close synonyms like "fraud prevention", "refunds", "staff", "support tickets"),
  set domain to that specific value.
- Only use domain "enterprise" when the query asks about the business
  as a whole, multiple domains together, or an executive/dashboard view.

A query can contain MULTIPLE query types.

Examples:

Question:
Analyze ticket performance

Output:
{{
  "query_types":["analytics"],
  "domain":"ticket"
}}

Question:
Forecast ticket volume

Output:
{{
  "query_types":["forecast"],
  "domain":"ticket"
}}

Question:
Recommend actions for ticket backlog

Output:
{{
  "query_types":["recommendation"],
  "domain":"ticket"
}}

Question:
Analyze ticket performance and forecast next month

Output:
{{
  "query_types":["analytics","forecast"],
  "domain":"ticket"
}}

Question:
Analyze ticket performance, forecast next month and recommend actions

Output:
{{
  "query_types":["analytics","forecast","recommendation"],
  "domain":"ticket"
}}

Question:
Show me the executive dashboard

Output:
{{
  "query_types":["dashboard"],
  "domain":"enterprise"
}}
Return ONLY JSON.

Question:
Give fraud prevention recommendations

Output:
{{
  "query_types":["recommendation"],
  "domain":"fraud"
}}
Question:
{question}
"""

    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)

    except:

        return {
            "query_types":["knowledge"],
            "domain":"enterprise"
        }