"""Provided local interfaces. Students edit lesson functions, not this file."""
import html
from .review_data import PRACTICE_CASES, FINAL_CASES


class ReviewSession:
    def __init__(self, examples, build_fn, predict_fn, improve_fn=None, evaluate_fn=None):
        self.examples = list(examples)
        self.build_fn = build_fn
        self.predict_fn = predict_fn
        self.improve_fn = improve_fn
        self.evaluate_fn = evaluate_fn
        self.model = None
        self.used_examples = list(examples)
        self.improved = False
        self.final_used = False
        self.final_rows = []
        self.final_summary = ''
        self.practice_ready = False
        self.retired = False

    def train(self, improved=False):
        if self.retired:
            return 'This interface was replaced. Use the newest controls.'
        if self.final_used:
            return 'Final check already opened. Training is locked for this experiment.'
        self.model = None
        self.improved = False
        self.practice_ready = False
        try:
            rows = self.improve_fn(list(self.examples)) if improved and self.improve_fn else list(self.examples)
            model = self.build_fn(rows)
            if model is None:
                return 'Not trained. Finish the train_classifier TODO, save and restart.'
            self.model = model
            self.used_examples = list(rows)
            self.improved = improved and rows != self.examples
            status = 'Trained on {} examples; {} learned words.'.format(model.example_count, model.vocabulary_size)
            if improved and not self.improved:
                status += ' No new examples added: finish improve_examples().'
            return status
        except (ValueError, TypeError) as exc:
            return 'Training not completed: ' + str(exc)

    def predict(self, text):
        if self.retired:
            return 'This interface was replaced. Use the newest controls.'
        if self.model is None:
            return 'Train the model first.'
        result = self.predict_fn(self.model, text)
        if result is None:
            return 'Finish classify_review(): call model.predict(review).'
        if result['label'] == 'unknown':
            return 'UNKNOWN: type some English words.' if result['reason'] == 'empty' else 'UNKNOWN: none of these words were in training. Add suitable examples, then retrain.'
        scores = result['scores']
        message = '{}\nModel scores: positive {:.1f}% | negative {:.1f}%\nThese are model preferences, not certainty or accuracy.'.format(result['label'].upper(), 100 * scores['positive'], 100 * scores['negative'])
        if result['unknown_tokens']:
            message += '\nUnseen words ignored: ' + ', '.join(result['unknown_tokens'])
        return message

    def check(self, final=False):
        if self.retired:
            return [], 'This interface was replaced. Use the newest controls.'
        if self.model is None:
            return [], 'Train the model first.'
        if final and not self.improved:
            return [], 'Add the new examples and train the improved model before opening the final check.'
        if final and self.final_used:
            return self.final_rows, self.final_summary
        if final and not self.practice_ready:
            return [], 'Finish the improved practice checks with a matching counter before opening the final check.'
        cases = FINAL_CASES if final else PRACTICE_CASES
        rows = []
        correct = 0
        for text, expected in cases:
            label = self.model.predict(text)['label']
            correct += int(label == expected)
            rows.append([text, expected, label, 'yes' if label == expected else 'no'])
        student_count = self.evaluate_fn(self.model, cases) if self.evaluate_fn else correct
        if not final:
            self.practice_ready = self.improved and student_count == correct
        summary = 'Table: {}/{} correct on this small {} set.'.format(correct, len(cases), 'final' if final else 'practice')
        if student_count != correct:
            summary += ' Your counter says {}. Finish the evaluate() TODOs.'.format(student_count)
        else:
            summary += ' Your counter agrees.'
        summary += ' This is not a real-world accuracy estimate.'
        if final:
            self.final_used = True
            self.final_rows, self.final_summary = rows, summary + ' Final labels are now revealed; do not tune on them.'
            summary = self.final_summary
        return rows, summary


def make_session(examples, build_fn, predict_fn, improve_fn=None, evaluate_fn=None):
    return ReviewSession(examples, build_fn, predict_fn, improve_fn, evaluate_fn)


def create_desktop(examples, build_fn, predict_fn, improve_fn=None, evaluate_fn=None):
    import os
    os.environ.setdefault('GRADIO_ANALYTICS_ENABLED', 'False')
    import gradio as gr
    import inspect
    theme = gr.themes.Default(font=['Arial', 'sans-serif'], font_mono=['Consolas', 'monospace'])
    block_options = {} if 'theme' in inspect.signature(gr.Blocks.launch).parameters else {'theme': theme}
    initial = make_session(examples, build_fn, predict_fn, improve_fn, evaluate_fn)
    stage2 = improve_fn is not None
    with gr.Blocks(analytics_enabled=False, title='My Review AI', **block_options) as app:
        gr.Markdown('# My Review AI\nA small local text classifier, not a chatbot. Handwritten teaching examples only.')
        state = gr.State(initial)
        with gr.Accordion('Training examples (provided)', open=False):
            training = gr.Dataframe(value=[list(r) for r in examples], headers=['Training review', 'Label'], interactive=False)
        with gr.Row():
            baseline = gr.Button('Train baseline', variant='primary')
            improved = gr.Button('Train improved', visible=stage2)
        status = gr.Textbox(value='Not trained yet.', label='Training status', interactive=False)
        review = gr.Textbox(label='Type a short English game review', placeholder='Try a new combination of familiar words.')
        predict_button = gr.Button('Predict')
        prediction = gr.Textbox(label='Prediction', interactive=False, lines=5)
        with gr.Row():
            practice = gr.Button('Run practice checks', visible=stage2)
            final = gr.Button('Open final check ONCE', visible=stage2)
        checks = gr.Dataframe(headers=['Review', 'Expected', 'Predicted', 'Correct?'], interactive=False, visible=stage2)
        summary = gr.Textbox(label='Check results', interactive=False, visible=stage2)

        def do_train(session, improve=False):
            text = session.train(improve)
            if session.final_used:
                return session, text, [list(r) for r in session.used_examples], '', session.final_rows, session.final_summary
            return session, text, [list(r) for r in session.used_examples], '', [], ''
        baseline.click(lambda s: do_train(s, False), [state], [state, status, training, prediction, checks, summary], api_name='train_baseline')
        improved.click(lambda s: do_train(s, True), [state], [state, status, training, prediction, checks, summary], api_name='train_improved')
        predict_button.click(lambda s, t: s.predict(t), [state, review], prediction, api_name='predict_review')
        # Clear on user input in the browser, not through a delayed server event.
        # This prevents an old clear request from erasing a newer prediction.
        js_key = 'js' if 'js' in inspect.signature(review.input).parameters else '_js'
        review.input(fn=None, inputs=None, outputs=prediction, queue=False,
                     api_name=False, **{js_key: "() => ''"})
        def do_check(session, use_final=False):
            rows, text = session.check(use_final)
            return session, rows, text
        practice.click(lambda s: do_check(s, False), [state], [state, checks, summary], api_name='practice_checks')
        final.click(lambda s: do_check(s, True), [state], [state, checks, summary], api_name='final_checks')
    app._review_theme = theme
    return app


def launch_desktop(app, **overrides):
    """Provided compatibility adapter: Gradio6 moved themes to launch()."""
    import os
    import inspect
    options = {'server_name': '127.0.0.1', 'share': False, 'inbrowser': False,
               'server_port': int(os.environ.get('REVIEW_AI_PORT', '7860'))}
    if 'theme' in inspect.signature(app.launch).parameters:
        options['theme'] = app._review_theme
    options.update(overrides)
    return app.launch(**options)


_ACTIVE_NOTEBOOK_CONTROLS = None


def create_notebook(examples, build_fn, predict_fn, improve_fn=None, evaluate_fn=None):
    global _ACTIVE_NOTEBOOK_CONTROLS
    import ipywidgets as widgets
    from IPython.display import display
    if _ACTIVE_NOTEBOOK_CONTROLS is not None:
        old = _ACTIVE_NOTEBOOK_CONTROLS
        old['session'].retired = True
        old['session'].model = None
        for name in ['baseline', 'improved', 'predict', 'practice', 'final']:
            old[name].disabled = True
        old['root'].close()
    session = make_session(examples, build_fn, predict_fn, improve_fn, evaluate_fn)
    stage2 = improve_fn is not None
    baseline = widgets.Button(description='Train baseline', button_style='success')
    improved = widgets.Button(description='Train improved')
    review = widgets.Textarea(description='Review:', placeholder='Type a short English game review', layout=widgets.Layout(width='95%'))
    predict = widgets.Button(description='Predict')
    practice = widgets.Button(description='Practice checks')
    final = widgets.Button(description='Final check ONCE')
    status = widgets.HTML(value='Not trained yet.')
    prediction = widgets.HTML()
    checks = widgets.HTML()
    def train(_event=None, improve=False):
        status.value = '<pre>' + html.escape(session.train(improve)) + '</pre>'
        prediction.value = ''
        if not session.final_used:
            checks.value = ''
    def run_prediction(_event=None):
        prediction.value = '<pre>' + html.escape(session.predict(review.value)) + '</pre>'
    def run_check(_event=None, use_final=False):
        rows, summary = session.check(use_final)
        if session.final_used:
            baseline.disabled = True
            improved.disabled = True
        body = ''.join('<tr>' + ''.join('<td style="padding:6px">' + html.escape(v) + '</td>' for v in row) + '</tr>' for row in rows)
        checks.value = '<p>' + html.escape(summary) + '</p><table><tr><th>Review</th><th>Expected</th><th>Predicted</th><th>Correct?</th></tr>' + body + '</table>'
    baseline.on_click(train)
    improved.on_click(lambda e: train(e, True))
    predict.on_click(run_prediction)
    review.observe(lambda change: setattr(prediction, 'value', ''), names='value')
    practice.on_click(run_check)
    final.on_click(lambda e: run_check(e, True))
    children = [widgets.HTML('<h2>My Review AI</h2><p>Local teaching classifier, not a chatbot.</p>'), widgets.HBox([baseline, improved] if stage2 else [baseline]), status, review, predict, prediction]
    if stage2: children += [widgets.HBox([practice, final]), checks]
    root = widgets.VBox(children)
    display(root)
    controls = {'root': root, 'session': session, 'baseline': baseline, 'improved': improved, 'review': review, 'predict': predict, 'practice': practice, 'final': final, 'status': status, 'prediction': prediction, 'checks': checks}
    _ACTIVE_NOTEBOOK_CONTROLS = controls
    return controls
