"""Local, stdlib-only multinomial Naive Bayes for teaching examples.

Scores are normalized relative class scores, NOT calibrated certainty.
Word order and negation are not understood. No network or pretrained weights.
"""
from collections import Counter
import math
import re

_LABELS = ('positive', 'negative')


def _tokens(text):
    if not isinstance(text, str):
        raise ValueError('Prediction text must be a string.')
    return re.findall(r'[a-z]+', text.lower())


class ReviewClassifier:
    """A model learned from labeled text, with Laplace smoothing (alpha=1)."""

    def __init__(self, examples):
        try:
            examples = list(examples)
        except TypeError as error:
            raise ValueError('Training examples must be an iterable of text/label pairs.') from error
        for index, example in enumerate(examples, 1):
            if not isinstance(example, (tuple, list)) or len(example) != 2:
                raise ValueError('Example {} must be a (text, label) pair.'.format(index))
            text, label = example
            if label not in _LABELS:
                raise ValueError('Example {} label must be positive or negative.'.format(index))
            if not isinstance(text, str):
                raise ValueError('Example {} text must be a string.'.format(index))
            if re.search(r'\btodo\b', text, re.IGNORECASE):
                raise ValueError('Example {} contains a TODO placeholder; finish it first.'.format(index))
            if not _tokens(text):
                raise ValueError('Example {} needs at least one English word.'.format(index))
        if {label for text, label in examples} != set(_LABELS):
            raise ValueError('Training requires both positive and negative examples.')
        self.example_count = len(examples)
        class_counts = Counter(label for text, label in examples)
        word_counts = {label: Counter() for label in _LABELS}
        for text, label in examples:
            word_counts[label].update(_tokens(text))
        self._vocabulary = frozenset(
            word for counts in word_counts.values() for word in counts
        )
        self.vocabulary_size = len(self._vocabulary)
        self._log_priors = {
            label: math.log(class_counts[label] / self.example_count)
            for label in _LABELS
        }
        self._log_likelihoods = {}
        for label in _LABELS:
            denominator = sum(word_counts[label].values()) + self.vocabulary_size
            self._log_likelihoods[label] = {
                word: math.log((word_counts[label][word] + 1) / denominator)
                for word in self._vocabulary
            }

    def predict(self, text):
        """Return a fresh result; token lists preserve order and repetitions."""
        tokens = _tokens(text)
        known = [word for word in tokens if word in self._vocabulary]
        unknown = [word for word in tokens if word not in self._vocabulary]
        logs = {
            label: self._log_priors[label] + sum(
                self._log_likelihoods[label][word] for word in known
            )
            for label in _LABELS
        }
        maximum = max(logs.values())
        weights = {label: math.exp(logs[label] - maximum) for label in _LABELS}
        total = sum(weights.values())
        scores = {label: weights[label] / total for label in _LABELS}
        return {
            'label': max(_LABELS, key=scores.get) if known else 'unknown',
            'scores': scores,
            'known_tokens': known,
            'unknown_tokens': unknown,
            'reason': ('classified' if known else
                       ('no_known_words' if tokens else 'empty')),
        }


def train_classifier(examples):
    """Learn a fresh model from an iterable of (text, label) pairs."""
    return ReviewClassifier(examples)
