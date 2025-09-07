import ollama

# This is the main function to run the chat interaction.
def run_ollama_chat():
    """
    Connects to the local Ollama server and performs a chat interaction
    with the 'llama3' model.
    """
    try:
        # Check if the Ollama server is reachable.
        print("Connecting to Ollama server...")
        client = ollama.Client(host='http://127.0.0.1:11434')
        
        # Define the model to use. 'llama3' was downloaded in a previous step.
        model_name = 'llama3'
        
        # Define the prompt for the LLM.
        prompt = "What is Maer Summit Konstrukt?"
        
        print(f"Sending prompt to the {model_name} model...")
        
        # Use the 'chat' function to send the prompt and stream the response.
        # The 'stream=True' argument is what makes the model respond token by token.
        stream = client.chat(
            model=model_name,
            messages=[{'role': 'user', 'content': prompt}],
            stream=True
        )
        
        print("\n--- Model's Response (Streaming) ---\n")
        
        # Loop through the streamed response and print each part.
        for chunk in stream:
            # Check if there is content to display.
            if chunk['message']['content']:
                print(chunk['message']['content'], end='', flush=True)
                
        print("\n\n--- End of Response ---")
        
    except ollama.OllamaError as e:
        # Handle cases where the server is not running or other errors occur.
        print(f"Error connecting to Ollama: {e}")
        print("Please ensure the Ollama application is running and the model is downloaded.")


def run_ollama_chat_simple():
    # Define the model to use. 'llama3' was downloaded in a previous step.
    model_name = 'llama3'
    
    # Define the prompt for the LLM.
    prompt = "What is Maer Summit Konstrukt?"

    stream = ollama.chat(
        model=model_name,
        messages=[{'role': 'user', 'content': prompt}],
        stream=True
    )

    for chunk in stream:
        if chunk['message']['content']:
            print(chunk['message']['content'], end='', flush=True)  
# This ensures the function is called when the script is executed.
if __name__ == "__main__":
    run_ollama_chat()