from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
import wikipedia

# Load DialoGPT model
tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium")
model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium")

# Store conversation history
chat_history_ids = None


# Function to search Wikipedia
def get_wikipedia_answer(query):

    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except:
        return None


# Main chatbot response function
def get_bot_response(user_input):

    global chat_history_ids

    # Handle very short inputs
    if len(user_input.strip()) < 2:
        return "Please ask a meaningful question."

    # Detect knowledge-based questions
    knowledge_words = ["what", "who", "when", "where", "explain", "define"]

    if any(word in user_input.lower() for word in knowledge_words):

        wiki_answer = get_wikipedia_answer(user_input)

        if wiki_answer:
            return wiki_answer

    # Convert text to tokens
    new_input_ids = tokenizer.encode(
        user_input + tokenizer.eos_token,
        return_tensors='pt'
    )

    # Combine with chat history
    bot_input_ids = torch.cat(
        [chat_history_ids, new_input_ids],
        dim=-1
    ) if chat_history_ids is not None else new_input_ids

    # Generate response
    chat_history_ids = model.generate(
        bot_input_ids,
        max_length=1000,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.95,
        no_repeat_ngram_size=3
    )

    # Decode response
    response = tokenizer.decode(
        chat_history_ids[:, bot_input_ids.shape[-1]:][0],
        skip_special_tokens=True
    )

    return response