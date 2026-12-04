# My Review AI — two connected lessons

## Choose your route
- Windows / Mac: open this **Student** folder in VS Code. Use the Python environment that already runs your Gradio lessons.
- If Gradio is missing, ask an adult to run `python -m pip install -r requirements.txt` in that environment (on Mac the command may be `python3`). Installation needs internet; this is not an offline installer bundle. Do not replace a working environment just to install a newer version.
- Windows: run `python lesson8_starter.py` (or your existing `py` command).
- Mac: run `python3 lesson8_starter.py`.
- Open the local address printed in the terminal. No teacher server, paid API or public share link is used.
- iPad / Carnets: keep this whole folder, including **shared**, together. Open `lesson8_starter.ipynb`; run the full code cell. This route uses ipywidgets, not a Gradio server, because Carnets is a different runtime. The student-written Python functions are identical.

## Lesson 8 — train, then predict
Edit only TODO 1A, 1B, 2 and 3. Start the interface, finish the two labels, train the model, and predict new combinations of words. The starting file intentionally has unfinished labels and functions; the interface can open but it cannot make a real prediction yet.

After a desktop code edit: save, stop the old server with Ctrl+C, run again, refresh the browser, and click **Train baseline** again. If the port is busy, stop your previous lesson app instead of opening many copies.

After a notebook edit: run the entire code cell again and use the newest controls. The old model is not kept. Click **Train baseline** again. Assigning the returned controls prevents a large dictionary dump.

## Lesson 9 — continue the same project
Open `lesson9_starter.py` or `.ipynb`. It is the completed Lesson 8 checkpoint with two new tasks, not a different project. The earlier code is provided so everyone can continue even if they missed a step.

1. Train baseline.
2. Finish the prediction/label comparison in `evaluate()`; run practice checks.
3. Finish `improve_examples()`; click **Train improved**. Merely editing a list does not retrain the old model.
4. Run the same practice checks and compare.
5. Open the separate final check only after improved practice checks run and your counter agrees with the table. Do not change training based on the final labels. The interface locks training for that experiment after final reveal.

## What is provided?
Path setup; the tokenizer and real Naive Bayes calculations; all interface events; word counts and class-score formatting; the score loop and increment; practice/final datasets. Your job is the labeled data, training/prediction calls, example-list extension and label comparison.

## Important limits
This is a small word-based teaching classifier, **not a chatbot**. Reviews are invented classroom examples, not customer research. Scores are model preferences, not certainty or a real-world accuracy estimate. Empty input or entirely unseen words return UNKNOWN. Negation such as `not good` may be wrong. Never enter private messages or personal information.

The core model uses only the Python standard library. Desktop Gradio has its own dependencies; Carnets must provide ipywidgets. A real-kernel notebook test is not a physical iPad test.
