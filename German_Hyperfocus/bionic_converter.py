import math

def bionic_read(text):
    words = text.split()
    bionic_words = []
    
    for word in words:
        if len(word) == 0:
            continue
        if len(word) == 1:
            bionic_words.append(f"**{word}**")
            continue
            
        mid = math.ceil(len(word) / 2)
        first_half = word[:mid]
        second_half = word[mid:]
        
        bionic_words.append(f"**{first_half}**{second_half}")
        
    return " ".join(bionic_words)

if __name__ == "__main__":
    # Test it on a German sentence (Bayern Munich news!)
    test_text = "Der FC Bayern München ist der erfolgreichste Fußballclub in Deutschland."
    print("Original:", test_text)
    print("Bionic:  ", bionic_read(test_text))
