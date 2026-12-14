import json
import subprocess
import requests
import os
 
import sys
from pathlib import Path


from main import setting_funtion as settings

from main.tool import tool


messages = []
OLLAMA_URL = settings.chat.url_api()
MODEL_NAME = settings.chat.model_name()

tools_file =  Path(os.getcwd()) / 'main/tool/tools_list.json'
with open(tools_file, 'r') as file:
    tools = json.load(file)
#^-------- change to dir------------^

def payload_packer(prompt, tools_list=None, sysprompt=None, force_tool=None):
  messages = [{"role": "user", "content": prompt}]
  if sysprompt:
    messages.insert(0, {"role": "system", "content": sysprompt})

  payload = {
      "model": MODEL_NAME,
      "messages": messages,
      "tools": tools_list,
      "stream": False,
  }
  if force_tool:
    payload["tool_choice"] = force_tool
  return payload

def call(payload):
  while True:
    try:
      response = requests.post(OLLAMA_URL, json=payload).json()
      break
    except requests.exceptions.RequestException as e:
      print(f"Request failed: {e}. Retrying...")
  
  if "choices" in response:
    return response["choices"][0].get("message", {})
  return response.get("message", {})

def chat_with_agent(prompt,tools=tools):
  
  payload = payload_packer(prompt, tools)

  message = call(payload)

  if message.get("tool_calls"):
    messages.append(message)
    messages.extend(tool.main(message))#call tool function

    final_payload = payload_packer(prompt, tools)
    final_response = requests.post(OLLAMA_URL, json=final_payload).json()
    #print(final_payload)
    return(f"\n[Agent]: {final_response.get('message', {})}")

  else:
    return(f"\n[Agent]: {message.get('content')}")
  
