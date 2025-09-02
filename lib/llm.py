import requests
import json

setting = {"model": "openai/gpt-oss-20b", "endpoint": "http://localhost:1234"}

def iter_response(messages):
    model = setting["model"]
    url = f"{setting['endpoint']}/v1/chat/completions"
    with requests.post(url, json={
            "messages": messages,
            "model": model,
            "stream": True,
            "max_tokens": 8192,
        }, stream=True) as response:
        response.raise_for_status()
        for chunk in response.iter_lines():
            if chunk == b'data: [DONE]':
                break
            if chunk:
                message = chunk.decode('utf-8')[5:].strip()
                chunk_data = json.loads(message)
                if 'choices' in chunk_data:
                    yield chunk_data['choices'][0]["delta"].get("content", "")
                else:
                    break

def chat_completion(messages):
    response_text = ""
    for chunk in iter_response(messages):
        response_text += chunk
    return response_text

if __name__ == "__main__":
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write a poem about AI."}
    ]
    print(chat_completion(messages))