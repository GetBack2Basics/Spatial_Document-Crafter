import requests 

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def ask_llm(prompt) :
    """"Send a prompt to the local Ollama model and retrun the generated text.
    
    Returns the model's text response on success, or a clear error message string if Ollama isn't running or returns something unexpected.
    """
    try: 
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL, 
                "prompt": prompt, 
                "stream": False,
            },
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        return data["response"]
    
    except requests.exceptions.ConnectionError:
        return "ERROR: Could not connect to Ollama. Is it running? (try: ollama serve)"
    except requests.exceptions.Timeout:
        return "ERROR: Ollama took too long to respond (over 120 seconds)"
    except KeyError:
        return "ERROR: Ollama responded, but the reply had no 'response' field."
    
if __name__ == "__main__":
    print(ask_llm("Say hello in one sentence."))
    