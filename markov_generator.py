import random

def build_markov_chain(text):
    """
    Builds a first-order Markov Chain from the given text.
    """
    words = text.split()
    markov_chain = {}
    
    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        
        if current_word not in markov_chain:
            markov_chain[current_word] = []
            
        markov_chain[current_word].append(next_word)
        
    return markov_chain

def generate_text(chain, num_words=100):
    """
    Generates text using the provided Markov Chain dictionary.
    """
    current_word = random.choice(list(chain.keys()))
    generated_words = [current_word]
    
    for _ in range(num_words - 1):
        if current_word in chain:
            next_word = random.choice(chain[current_word])
            generated_words.append(next_word)
            current_word = next_word
        else:
            current_word = random.choice(list(chain.keys()))
            generated_words.append(current_word)
            
    return ' '.join(generated_words)

if __name__ == "__main__":
    print("Starting Markov Chain Text Generator...\n")
    
    try:
        print("Reading text from sample.txt...")
        with open('sample.txt', 'r', encoding='utf-8') as file:
            text = file.read()
            
        if not text.strip():
            print("Error: sample.txt is empty. Please add some text to it.")
        else:
            print("Building first-order Markov Chain...")
            chain = build_markov_chain(text)
            
            print("Generating 100 words...\n")
            generated_text = generate_text(chain, num_words=100)
            
            print("--- Generated Text ---")
            print(generated_text)
            print("----------------------")
            
    except FileNotFoundError:
        print("Error: sample.txt not found. Please ensure the file exists in the same directory.")
