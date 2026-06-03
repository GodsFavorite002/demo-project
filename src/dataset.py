import pandas as pd


data = {
    "Name": [
        "Alice Carter",
        "Ben Hughes",
        "Carla Mendes",
        "David Kim",
        "Eva López",
        "Frank O'Neal",
        "Grace Park",
        "Hiro Tanaka",
        "Ivy Nguyen",
        "Jack Wilson",
    ],
    "Instrument": [
        "Violin",
        "Piano",
        "Saxophone",
        "Cello",
        "Flute",
        "Trumpet",
        "Guitar",
        "Drums",
        "Clarinet",
        "Bass",
    ],
    "Skill": [
        "Expert",
        "Advanced",
        "Intermediate",
        "Advanced",
        "Beginner",
        "Intermediate",
        "Expert",
        "Advanced",
        "Intermediate",
        "Beginner",
    ],
}

df = pd.DataFrame(data)

df.head(5)

df.replace("Advanced", "Proficient")
df.replace("Carla Mendes", "Wright Favour")
