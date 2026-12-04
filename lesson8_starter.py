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
    ("good easy controls", "TODO"),  # TODO 1A: replace TODO with a label
    ("wonderful exciting levels", "positive"),
    ("boring slow game", "negative"),
    ("terrible frustrating game", "negative"),
    ("hate playing this game", "negative"),
    ("awful boring adventure", "negative"),
    ("bad broken controls", "TODO"),  # TODO 1B: replace TODO with a label
    ("horrible frustrating levels", "negative"),
]

# STEP 2: Fit a new model from the labeled examples.
def build_model(examples):
    model = None  # TODO 2: call train_classifier(examples)
    return model


# STEP 3: Ask the trained model to classify a new review.
def classify_review(model, review):
    result = None  # TODO 3: call model.predict(review)
    return result

# PROVIDED: local desktop interface. No shared/public server is created.
if __name__ == "__main__":
    app = create_desktop(TRAINING_EXAMPLES, build_model, classify_review)
    launch_desktop(app)
