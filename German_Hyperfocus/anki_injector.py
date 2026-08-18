import genanki
import random
from bionic_converter import bionic_read

# A fixed template model for our Bionic German flashcards
BIONIC_MODEL = genanki.Model(
  1607392319, # Random unique ID for the model
  'Bionic German Model',
  fields=[
    {'name': 'German'},
    {'name': 'English'},
  ],
  templates=[
    {
      'name': 'Card 1',
      # Front of card: The Bionic German word centered and large
      'qfmt': '<div style="font-family: Arial; font-size: 40px; text-align: center;">{{German}}</div>',
      # Back of card: The English translation below it
      'afmt': '{{FrontSide}}<hr id="answer"><div style="font-family: Arial; font-size: 28px; text-align: center; color: #555;">{{English}}</div>',
    },
  ])

def create_deck(words_dict, deck_name="FC Bayern Daily Vocabulary"):
    # Generate a random ID for the deck so Anki knows it's unique
    deck_id = random.randrange(1 << 30, 1 << 31)
    my_deck = genanki.Deck(deck_id, deck_name)
    
    for german_word, english_trans in words_dict.items():
        # Apply your custom Bionic Reading algorithm to the German word!
        bionic_german = bionic_read(german_word)
        
        # Create the flashcard (Note)
        my_note = genanki.Note(
            model=BIONIC_MODEL,
            fields=[bionic_german, english_trans]
        )
        my_deck.add_note(my_note)
        
    # Package the deck into an .apkg file
    output_file = f"{deck_name.replace(' ', '_')}.apkg"
    genanki.Package(my_deck).write_to_file(output_file)
    print(f"Success! 🚀 Anki deck generated: {output_file}")
    print("Double-click the .apkg file to import it directly into your Anki app!")

if __name__ == "__main__":
    # A small sample dictionary of Bayern/Football vocabulary to test the engine
    sample_vocab = {
        "Fußballclub": "Football club",
        "Meisterschaft": "Championship",
        "Torwart": "Goalkeeper",
        "Verteidiger": "Defender",
        "Stürmer": "Striker",
        "Trainer": "Coach / Manager",
        "Schiedsrichter": "Referee",
        "Erfolgreichste": "Most successful"
    }
    
    print("Generating Bionic Anki Deck...")
    create_deck(sample_vocab, deck_name="Bayern Hyperfocus Deck 01")
