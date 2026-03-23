# import requests
# import os

# USE_OPENAI = False

# def generate_stream(context, question, history):

#     prompt = f"""
# You are a strict assistant.

# ONLY answer from the context below.
# If not found, say:
# "I could not find this information in the provided knowledge base."

# Context:
# {context}

# Question:
# {question}
# """

#     if USE_OPENAI:
#         yield "OpenAI not configured"
#     else:
#         res = requests.post(
#             "http://localhost:11434/api/generate",
#             json={
#                 "model": "mistral",
#                 "prompt": prompt,
#                 "stream": True
#             },
#             stream=True
#         )

#         for line in res.iter_lines():
#             if line:
#                 try:
#                     yield eval(line.decode())["response"]
#                 except:
#                     continue

import requests
import json

def generate_stream(context, question, history):

    prompt = f"""
You are a strict assistant.

ONLY answer from the context below.
If not found, say:
"I could not find this information in the provided knowledge base."

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": True
        },
        stream=True
    )

    for line in response.iter_lines():
        if line:
            try:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    yield data["response"]
            except:
                continue