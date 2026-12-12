import json
import subprocess
import requests
import os
 
import sys
from pathlib import Path

current_dir = Path(__file__).resolve().parent
os.chdir(current_dir)
for _ in range(3):
  current_check_dir = Path.cwd()
  
  # 1. 只取得當前目錄的「檔案名稱」清單
  file_names = [f.name for f in current_check_dir.iterdir() if f.is_file()]
  print (file_names)
  # 2. 如果有找到 'x'，直接跳出迴圈（停止 cd ..）
  if 'root_path.py' in file_names:
      sys.path.append(str(current_check_dir))
      print(f'found{current_check_dir}')
      break
  else:
    print(current_check_dir)
  os.chdir(current_check_dir.parent)
from root_path import * 
sys.path.append(str(main))
import setting_funtion as settings
sys.path.append(str(tool))
import tool
sys.path.append(str(current_dir))

messages = []
OLLAMA_URL = settings.chat.url_api()
MODEL_NAME = settings.chat.model_name()
 
tools_file = current_dir  / 'tools_list.json'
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
  
