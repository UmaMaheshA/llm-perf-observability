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

Generate 3–4 short bullet insights using only measurable facts.

Columns: {columns}
Rows: {rows[:15]}
Question: {question}

Return plain sentences only. Each sentence should end with a period.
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

                # Yield complete sentences (ending with . ! ?)
                while True:
                    # Find the next sentence ending
                    dot_idx = buffer.find(".")
                    exclaim_idx = buffer.find("!")
                    question_idx = buffer.find("?")
                    
                    # Get the earliest sentence ending
                    indices = [i for i in [dot_idx, exclaim_idx, question_idx] if i != -1]
                    if not indices:
                        break
                    
                    end_idx = min(indices)
                    sentence = buffer[:end_idx + 1].strip()
                    buffer = buffer[end_idx + 1:].strip()
                    
                    if sentence:
                        # Remove bullet points and extra formatting - more aggressive
                        sentence = sentence.lstrip()
                        # Remove various bullet characters including •
                        while sentence and sentence[0] in '•-*· ◦ ▪●':
                            sentence = sentence[1:].lstrip()
                        sentence = sentence.strip()
                        if sentence:
                            yield sentence + "\n"
                            time.sleep(0.1)

            except json.JSONDecodeError:
                continue
            except Exception as e:
                print(f"Error processing token: {e}")
                continue
        
        # Yield any remaining content
        if buffer.strip():
            sentence = buffer.strip().lstrip()
            # Remove various bullet characters including •
            while sentence and sentence[0] in '•-*· ◦ ▪●':
                sentence = sentence[1:].lstrip()
            sentence = sentence.strip()
            if sentence:
                yield sentence + "\n"
    
    except requests.exceptions.RequestException as e:
        yield f"Error: Unable to connect to Ollama. {str(e)}"
    except Exception as e:
        yield f"Error: {str(e)}"
