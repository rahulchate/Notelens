# NoteLens
A small offline search tool for revision. Built with Python 3 and HTML/CSS. No packages, accounts or API costs.

## Run on Windows
Extract the ZIP. Open the NoteLens folder, type cmd in the Explorer address bar and press Enter. Run `py app.py` (or `python app.py`). Visit http://127.0.0.1:8765 in your browser. Stop with Ctrl+C.

## Demo
Click Find passages. The FIFO question returns the queue definition on line 2. Try "What operations does a stack support?" and compare the two stack lines. Try "recursion" to see the no-match message. Replace the sample with your own notes. Keep a separate copy as the app does not save edits.

## Explain the code
1. The browser sends the notes and question to a local Python server.
2. tokens lowercases words and discards common filler words.
3. search treats each line as a document. Binary TF-IDF gives rare words more weight. Length normalization keeps long lines from winning just because they contain more words.
4. The top three matching lines appear with their original line numbers and shared words. The score omits the query normalization factor because it is the same for all lines.

This is keyword retrieval. It cannot generate answers or understand synonyms. A matching line may only be loosely related. Try adding a synonym for FIFO and a corresponding test yourself.

Run `py -m unittest -v` to check the six tests. The local server is intended for personal use only.
