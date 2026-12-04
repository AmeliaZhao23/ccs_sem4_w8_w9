"""Hand-authored teaching examples, not real surveys or collected reviews.

Practice cases guide the upgrade. Final cases are separate classroom checks,
not evidence of broad real-world accuracy. Keep their strings out of training.
"""

BASE_EXAMPLES = [
    ('fun exciting game', 'positive'),
    ('great enjoyable game', 'positive'),
    ('love playing this game', 'positive'),
    ('excellent fun adventure', 'positive'),
    ('good easy controls', 'positive'),
    ('wonderful exciting levels', 'positive'),
    ('boring slow game', 'negative'),
    ('terrible frustrating game', 'negative'),
    ('hate playing this game', 'negative'),
    ('awful boring adventure', 'negative'),
    ('bad broken controls', 'negative'),
    ('horrible frustrating levels', 'negative'),
]

UPGRADE_EXAMPLES = [
    ('clunky controls are frustrating', 'negative'),
    ('delightful levels are fun', 'positive'),
]

PRACTICE_CASES = [
    ('exciting adventure', 'positive'),
    ('broken game', 'negative'),
    ('wonderful controls', 'positive'),
    ('terrible levels', 'negative'),
    ('clunky', 'negative'),
    ('delightful', 'positive'),
]

FINAL_CASES = [
    ('great controls', 'positive'),
    ('awful levels', 'negative'),
    ('delightful game', 'positive'),
    ('clunky adventure', 'negative'),
    ('I do not love this game', 'negative'),
    ('terrible controls', 'negative'),
]
