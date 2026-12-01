"""Write a deterministic one-sentence Standup Alibi Sprint entry."""

import os


text = (
    "I missed morning standup because I held the window cleaner's ladder "
    "and he introduced me as his son who's finally showing some initiative."
)
assert 1 <= len(text) <= 180

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as entry:
    entry.write(text)
