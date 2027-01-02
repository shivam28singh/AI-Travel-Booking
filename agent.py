from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr
import json

from tools.flight_schema import SEARCH_FLIGHTS_SCHEMA
from tools.flights import search_flights

load_dotenv(override=True)

openai = OpenAI()

def chat(message, history):
    messages = history + [{"role":"user","content":message}]
    response = openai.chat.completions.create(model="gpt-5.4-mini",messages=messages, tools=[SEARCH_FLIGHTS_SCHEMA])
    
    while response.choices[0].finish_reason=="tool_calls":
        
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        
        for tool_call in  message.tool_calls or []:
            name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            if name == "search_flights":
                result = search_flights(arguments["origin"],arguments["destination"],arguments["departure_date"],arguments["passengers"])
                messages.append({
                    "role":"tool",
                    "tool_call_id":tool_call.id,
                    "content":json.dumps(result),
                })
            else:
                raise ValueError(f"Unknown tool: {name}")

        response = openai.chat.completions.create(model="gpt-5.4-mini",messages=messages, tools=[SEARCH_FLIGHTS_SCHEMA])

    return response.choices[0].message.content or ""

if __name__ == "__main__":
    gr.ChatInterface(chat).launch(inbrowser=True)
