import json
import difflib
def load_qa_pairs(jsonl_path):
    qa_pairs = []
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                item = json.loads(line)
                if 'prompt' in item and 'response' in item:
                    qa_pairs.append((item['prompt'].lower(), item['response']))
            except Exception:
                continue
    return qa_pairs
def get_best_response(user_input, qa_pairs):
    prompts = [q for q, _ in qa_pairs]
    matches = difflib.get_close_matches(user_input.lower(), prompts, n=1, cutoff=0.6)
    if matches:
        for q, a in qa_pairs:
            if q == matches[0]:
                return a
    return "I'm here to help with customer support only. Please ask about your order or account."

def main():
    qa_pairs = load_qa_pairs('merged_modelfile.jsonl')
    print("Customer Support Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            break
        response = get_best_response(user_input, qa_pairs)
        print("Bot:", response)
if __name__=="__main__":
    main()