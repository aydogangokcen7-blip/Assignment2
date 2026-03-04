
import random
import tracery
from tracery.modifiers import base_english

random.seed()


# 1. Define domains and items


domains = {
    "Neuroticism": [
        {"text": "I often feel anxious.", "reverse": False},
        {"text": "I worry about many things.", "reverse": False},
        {"text": "I stay calm under pressure.", "reverse": True},
        {"text": "I often feel sad.", "reverse": False},
        {"text": "I feel emotionally stable.", "reverse": True},
        {"text": "I get stressed easily.", "reverse": False},
        {"text": "I panic easily.", "reverse": False},
        {"text": "I rarely feel fearful.", "reverse": True},
        {"text": "I feel tense easily.", "reverse": False},
        {"text": "I remain relaxed.", "reverse": True},
        {"text": "I get upset easily.", "reverse": False},
        {"text": "I feel overwhelmed easily.", "reverse": False},
    ],
    "Extraversion": [
        {"text": "I enjoy being around people.", "reverse": False},
        {"text": "I am talkative.", "reverse": False},
        {"text": "I prefer to be alone.", "reverse": True},
        {"text": "I feel energized by social interaction.", "reverse": False},
        {"text": "I keep in the background.", "reverse": True},
        {"text": "I am outgoing.", "reverse": False},
        {"text": "I avoid social gatherings.", "reverse": True},
        {"text": "I make friends easily.", "reverse": False},
        {"text": "I am quiet around strangers.", "reverse": True},
        {"text": "I enjoy group activities.", "reverse": False},
        {"text": "I dislike large crowds.", "reverse": True},
        {"text": "I like being the center of attention.", "reverse": False},
    ],
    "Openness": [
        {"text": "I enjoy trying new things.", "reverse": False},
        {"text": "I like abstract ideas.", "reverse": False},
        {"text": "I prefer routine over change.", "reverse": True},
        {"text": "I am curious about many things.", "reverse": False},
        {"text": "I enjoy creative activities.", "reverse": False},
        {"text": "I dislike philosophical discussions.", "reverse": True},
        {"text": "I am open to different viewpoints.", "reverse": False},
        {"text": "I resist new experiences.", "reverse": True},
        {"text": "I have a vivid imagination.", "reverse": False},
        {"text": "I prefer familiar experiences.", "reverse": True},
        {"text": "I value art and beauty.", "reverse": False},
        {"text": "I enjoy intellectual challenges.", "reverse": False},
    ],
    "Agreeableness": [
        {"text": "I trust others.", "reverse": False},
        {"text": "I am considerate of others.", "reverse": False},
        {"text": "I am suspicious of others.", "reverse": True},
        {"text": "I sympathize with others’ feelings.", "reverse": False},
        {"text": "I forgive easily.", "reverse": False},
        {"text": "I tend to be cynical.", "reverse": True},
        {"text": "I try to be polite.", "reverse": False},
        {"text": "I can be rude to others.", "reverse": True},
        {"text": "I cooperate well with others.", "reverse": False},
        {"text": "I hold grudges.", "reverse": True},
        {"text": "I respect others.", "reverse": False},
        {"text": "I am helpful and unselfish.", "reverse": False},
    ],
    "Conscientiousness": [
        {"text": "I am always prepared.", "reverse": False},
        {"text": "I pay attention to details.", "reverse": False},
        {"text": "I leave tasks unfinished.", "reverse": True},
        {"text": "I follow a schedule.", "reverse": False},
        {"text": "I procrastinate.", "reverse": True},
        {"text": "I work hard to achieve goals.", "reverse": False},
        {"text": "I am reliable.", "reverse": False},
        {"text": "I am careless.", "reverse": True},
        {"text": "I plan ahead.", "reverse": False},
        {"text": "I waste my time.", "reverse": True},
        {"text": "I am disciplined.", "reverse": False},
        {"text": "I complete tasks efficiently.", "reverse": False},
    ]
}

likert = {
    0: "Strongly Disagree",
    1: "Disagree",
    2: "Slightly Disagree",
    3: "Slightly Agree",
    4: "Agree",
    5: "Strongly Agree"
}

NORM_MEAN = 30
NORM_SD = 8



# 2. Helper functions


def classify_trait(t_score):
    if t_score < 45:
        return "low"
    elif t_score > 55:
        return "high"
    else:
        return "moderate"


def build_poem_grammar(traits):

    rules = {

        "origin": "#title#\n\n#stanza#\n\n#stanza#\n\n#closing#",

        "title": [
            "Portrait of a #identity.capitalize#",
            "The Architecture of a #identity.capitalize#",
            "Between #contrast_a.capitalize# and #contrast_b.capitalize#",
            "The Quiet Geometry of Self"
        ],

        "stanza": "#line#\n#line#\n#line#",

        "line": [
            "#emotion_line#",
            "#social_line#",
            "#curiosity_line#",
            "#discipline_line#",
            "#metaphor_line#"
        ],

        "closing": [
            "You are becoming.",
            "You are unfinished, and alive.",
            "This is the architecture of your becoming.",
            "And the world bends softly around your shape."
        ],

        "metaphor_line": [
            "like a #natural_image# in transition",
            "between #contrast_a# and #contrast_b#",
            "where #abstract_noun# meets #abstract_noun#",
            "under a sky made of #abstract_noun#"
        ],

        "natural_image": [
            "silent forest",
            "rising tide",
            "midnight star",
            "wandering wind",
            "frozen river"
        ],

        "abstract_noun": [
            "silence", "order", "chaos", "memory",
            "fire", "discipline", "longing",
            "clarity", "shadow"
        ],

        "contrast_a": ["light", "discipline", "solitude", "structure"],
        "contrast_b": ["shadow", "freedom", "connection", "impulse"]
    }

    # Trait-based variation

    if traits["Neuroticism"] == "high":
        rules["emotion_line"] = [
            "storm-wrapped thoughts gather",
            "emotions flicker like lightning",
            "a restless ocean speaks inside you",
            "intensity hums beneath your skin"
        ]
    else:
        rules["emotion_line"] = [
            "calm waters stretch endlessly",
            "your breath steadies the moment",
            "a quiet horizon lives within you",
            "stillness answers the noise"
        ]

    if traits["Extraversion"] == "high":
        rules["social_line"] = [
            "drawn to the warmth of crowds",
            "glowing in shared laughter",
            "voices rise where you stand",
            "energy gathers around you"
        ]
    else:
        rules["social_line"] = [
            "finding strength in solitude",
            "quiet in hidden corners",
            "comfort lives in silence",
            "you bloom away from noise"
        ]

    if traits["Openness"] == "high":
        rules["curiosity_line"] = [
            "uncharted dreams unfold",
            "questions shimmer in your mind",
            "imagination spills beyond edges",
            "new worlds whisper your name"
        ]
    else:
        rules["curiosity_line"] = [
            "familiar paths feel sacred",
            "certainty anchors your steps",
            "tradition steadies your hands",
            "clarity matters more than wonder"
        ]

    if traits["Conscientiousness"] == "high":
        rules["discipline_line"] = [
            "walking with deliberate steps",
            "carefully building tomorrow",
            "structure shapes your path",
            "focus sharpens your direction"
        ]
    else:
        rules["discipline_line"] = [
            "drifting with the moment",
            "learning through detours",
            "time bends around your rhythm",
            "structure loosens in your hands"
        ]

    if traits["Agreeableness"] == "high":
        rules["identity"] = [
            "gentle architect of harmony",
            "keeper of human warmth",
            "bridge between hearts",
            "quiet guardian of connection"
        ]
    else:
        rules["identity"] = [
            "independent thinker",
            "watchful strategist",
            "solitary architect",
            "mind forged in autonomy"
        ]

    grammar = tracery.Grammar(rules)
    grammar.add_modifiers(base_english)

    return grammar



# 3. Collect responses


domain_raw_scores = {}

for domain, items in domains.items():
    print(f"\n=== {domain.upper()} ===")
    total = 0

    for i, item in enumerate(items, start=1):
        print(f"\n{i}. {item['text']}")
        for k, v in likert.items():
            print(f"[{k}] {v}")

        while True:
            try:
                response = int(input("Your answer (0–5): "))
                if 0 <= response <= 5:
                    break
            except ValueError:
                pass
            print("Please enter a number between 0 and 5.")

        score = 5 - response if item["reverse"] else response
        total += score

    domain_raw_scores[domain] = total



# 4. Calculate T-scores


trait_levels = {}

print("\n===== PERSONALITY RESULTS =====\n")

for domain, raw in domain_raw_scores.items():
    t_score = 50 + 10 * ((raw - NORM_MEAN) / NORM_SD)
    t_score = round(t_score, 2)

    trait_levels[domain] = classify_trait(t_score)

    print(f"{domain}")
    print(f"Raw Score: {raw}")
    print(f"T-score: {t_score}")
    print(f"Level: {trait_levels[domain]}\n")



# 5. Generate Poem


grammar = build_poem_grammar(trait_levels)
poem = grammar.flatten("#origin#")

print("===== YOUR PERSONALITY POEM =====\n")
print(poem)