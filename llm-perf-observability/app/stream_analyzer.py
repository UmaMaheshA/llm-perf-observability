import requests
import json
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3:8b"

def stream_analysis(rows, columns, question):
    prompt = f"""
You are a performance test analyst.

Use ONLY the numbers provided.
Do NOT guess infrastructure causes.
Assume SLA = 2000 ms.

Generate EXACTLY 4 short bullet insights using only measurable facts.
Each insight must be on a NEW LINE.
Do NOT use bullet points or numbering - just plain sentences.
Do NOT use markdown.

Columns: {columns}
Rows: {rows[:15]}
Question: {question}

Return exactly 4 lines.
"""

    try:
        r = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "prompt": prompt, "stream": True},
            stream=True,
            timeout=60
        )
        r.raise_for_status()

        buffer = ""

        for line in r.iter_lines():
            if not line:
                continue

            try:
                obj = json.loads(line.decode("utf-8"))
                token = obj.get("response", "")
                if not token:
                    continue

                buffer += token

                # Process buffer for newlines
                while "\n" in buffer:
                    newline_idx = buffer.find("\n")
                    content = buffer[:newline_idx].strip()
                    buffer = buffer[newline_idx + 1:]

                    if content:
                        # Clean up any potential list markers the LLM might still generate
                        content = content.lstrip()
                        while content and (content[0] in '•-*· ◦ ▪●' or (content[0].isdigit() and len(content) > 1 and content[1] in '. ')):
                            if content[0].isdigit():
                                # potential "1." or "1 "
                                ptr = 0
                                while ptr < len(content) and content[ptr].isdigit():
                                    ptr += 1
                                if ptr < len(content) and content[ptr] in '. ':
                                    content = content[ptr+1:].lstrip()
                                else:
                                    break
                            else:
                                content = content[1:].lstrip()
                        
                        if content:
                            yield content + "\n"
                            time.sleep(0.1)

            except json.JSONDecodeError:
                continue
            except Exception as e:
                print(f"Error processing token: {e}")
                continue
        
        # Yield any remaining content if it looks like a sentence
        if buffer.strip():
            content = buffer.strip()
            # Same cleanup
            content = content.lstrip()
            while content and (content[0] in '•-*· ◦ ▪●' or (content[0].isdigit() and len(content) > 1 and content[1] in '. ')):
                 if content[0].isdigit():
                    ptr = 0
                    while ptr < len(content) and content[ptr].isdigit():
                        ptr += 1
                    if ptr < len(content) and content[ptr] in '. ':
                        content = content[ptr+1:].lstrip()
                    else:
                        break
                 else:
                    content = content[1:].lstrip()
            
            if content:
                yield content + "\n"
    
    except requests.exceptions.RequestException as e:
        yield f"Error: Unable to connect to Ollama. {str(e)}"
    except Exception as e:
        yield f"Error: {str(e)}"
