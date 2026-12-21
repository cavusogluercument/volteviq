# Contributing
Use Python 3.12 and install requirements.txt. Run python -m compileall -q . and python -m unittest discover -s tests -v.
Keep domain calculations separate from UI, document units and assumptions, reject invalid inputs, and add positive and negative tests.
Use synthetic examples without private data or official-price claims. Document limitations. Do not label an unverified feature as certified or production ready.
For CAD changes test import/export, undo/redo, dragging and dimensions in a real browser. For UI changes run AppTest and the screenshot workflow. Submit changes with reproducible evidence.
