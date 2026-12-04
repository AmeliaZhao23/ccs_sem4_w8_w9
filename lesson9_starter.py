"""My Review AI. Edit the numbered TODOs; keep the provided interface code."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
if not (ROOT / "shared").is_dir():
    ROOT = next((p / "Student" for p in [ROOT, ROOT.parent, ROOT.parent.parent]
                 if (p / "Student" / "shared").is_dir()), ROOT)
if not (ROOT / "shared").is_dir():
    raise RuntimeError("Open the Student folder before running this file.")
sys.path.insert(0, str(ROOT))
from shared.review_model import train_classifier
from shared.review_ui import create_desktop, launch_desktop

# STEP 1: Each example contains review text and the correct label.
# These are handwritten teaching examples, not collected customer data.
TRAINING_EXAMPLES = [
    ("fun exciting game", "positive"),
    ("great enjoyable game", "positive"),
    ("love playing this game", "positive"),
    ("excellent fun adventure", "positive"),
    ("good easy controls", "positive"),  # STEP 1A completed
    ("wonderful exciting levels", "positive"),
    ("boring slow game", "negative"),
    ("terrible frustrating game", "negative"),
    ("hate playing this game", "negative"),
    ("awful boring adventure", "negative"),
    ("bad broken controls", "negative"),  # STEP 1B completed
    ("horrible frustrating levels", "negative"),
]

# STEP 2: Fit a new model from the labeled examples.
def build_model(examples):
    model = train_classifier(examples)  # STEP 2 completed
    return model


# STEP 3: Ask the trained model to classify a new review.
def classify_review(model, review):
    result = model.predict(review)  # STEP 3 completed
    return result

# LESSON 9: Lesson 8 is already completed above. Continue this same project.
# STEP 4: Add these new, labeled training examples.
EXTRA_EXAMPLES = [
    ("clunky controls are frustrating", "negative"),
    ("delightful levels are fun", "positive"),
]


def improve_examples(examples):
    updated = examples  # TODO 4: combine examples + EXTRA_EXAMPLES
    return updated


# STEP 5: The loop visits each (review, expected label) pair.
def evaluate(model, cases):
    correct = 0
    for text, expected in cases:
        predicted = "TODO"  # TODO 5A: model.predict(text)["label"]
        if False:  # TODO 5B: compare predicted == expected
            correct = correct + 1
    return correct

# PROVIDED: local desktop interface. No shared/public server is created.
if __name__ == "__main__":
    app = create_desktop(TRAINING_EXAMPLES, build_model, classify_review, improve_examples, evaluate)
    launch_desktop(app)
