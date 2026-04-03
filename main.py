import random

# Word banks
subjects = ["I", "You", "We", "They", "My heart", "Your love", "This night"]
verbs = ["feel", "see", "hear", "chase", "hold", "lose", "find"]
emotions = ["love", "pain", "fire", "dreams", "hope", "fear", "desire"]
places = ["in the dark", "under the stars", "in my mind", "through the rain", "in the night"]

rhymes = [
    ("light", "night"),
    ("fire", "desire"),
    ("pain", "rain"),
    ("dream", "beam"),
    ("heart", "apart")
]

def generate_line():
    return f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(emotions)} {random.choice(places)}"

def generate_rhyming_lines():
    word1, word2 = random.choice(rhymes)
    line1 = f"{generate_line()} in the {word1}"
    line2 = f"{generate_line()} through the {word2}"
    return line1, line2

def generate_verse(lines=4):
    verse = []
    for _ in range(lines // 2):
        l1, l2 = generate_rhyming_lines()
        verse.append(l1)
        verse.append(l2)
    return "\n".join(verse)

def generate_chorus():
    return (
        "Oh baby, I feel the fire tonight\n"
        "Running through my veins, burning bright\n"
        "We rise, we fall, but still we fight\n"
        "Dancing in the shadows of the light"
    )

def create_song():
    print("🎵 Generating your song...\n")
    
    verse1 = generate_verse()
    chorus = generate_chorus()
    verse2 = generate_verse()

    song = f"""
--- Verse 1 ---
{verse1}

--- Chorus ---
{chorus}

--- Verse 2 ---
{verse2}

--- Chorus ---
{chorus}
"""
    print(song)

if __name__ == "__main__":
    create_song()
