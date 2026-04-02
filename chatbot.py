import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    # Load templates
    with open("prompts/zero_shot_template.txt", "r") as f:
        zero_shot_tpl = f.read()
    with open("prompts/one_shot_template.txt", "r") as f:
        one_shot_tpl = f.read()

    # Adapted queries (Placeholder for now, will be populated after data prep)
    queries = [
        "How do I track the shipping status of my recent order?",
        "My discount code is not working at checkout.",
        "How can I reset my account password?",
        "How do I create a new customer account on your website?",
        "The item I received is damaged; how do I report this?",
        "Do you offer international shipping to Europe?",
        "Where can I find the size guide for your clothing?",
        "How do I change my delivery address for an existing order?",
        "Why is the website not loading the checkout page?",
        "Can I return an item I bought during the summer sale?",
        "How do I resolve a 'payment failed' error at checkout?",
        "Do you have any physical store locations I can visit?",
        "Can I use multiple discount codes on a single order?",
        "My gift card balance is not updating after my last purchase.",
        "What is the difference between standard and express shipping?",
        "How can I unsubscribe from your marketing emails?",
        "The product color looks different from the website photos.",
        "How do I apply for a refund for a returned item?",
        "Is this specific dress available in size Large?",
        "How do I add a new credit card to my saved payment methods?"
    ]

    results_file = "eval/results.md"
    
    # Write Header
    with open(results_file, "w") as f:
        f.write("# Evaluation Results\n\n")
        f.write("## Scoring Rubric\n\n")
        f.write("- **Relevance (1-5)**: How well does the response address the customer's query?\n")
        f.write("- **Coherence (1-5)**: Is the response grammatically correct and easy to understand?\n")
        f.write("- **Helpfulness (1-5)**: Does the response provide a useful, actionable answer?\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---------|----------------|------------------|----------|-----------------|-----------------|-------------------|\n")

    for i, query in enumerate(queries, 1):
        print(f"Processing Query {i}/20: {query}")
        
        # Zero-Shot
        zero_shot_prompt = zero_shot_tpl.replace("{query}", query)
        zero_shot_res = query_ollama(zero_shot_prompt)
        
        # One-Shot
        one_shot_prompt = one_shot_tpl.replace("{query}", query)
        one_shot_res = query_ollama(one_shot_prompt)
        
        # Log to file
        with open(results_file, "a", encoding="utf-8") as f:
            # Clean response for markdown table (escape pipes and newlines)
            zs_clean = zero_shot_res.replace("|", "\\|").replace("\n", " ")
            os_clean = one_shot_res.replace("|", "\\|").replace("\n", " ")
            
            f.write(f"| {i} | {query} | Zero-Shot | {zs_clean} | | | |\n")
            f.write(f"| {i} | {query} | One-Shot | {os_clean} | | | |\n")

    print(f"Finished! Results saved to {results_file}")

if __name__ == "__main__":
    main()
