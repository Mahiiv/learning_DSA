# Tracebook · learning_DSA

Visual DSA and AI lessons by Mohit Kumar Singh ([@Mahiiv](https://github.com/Mahiiv)). Inspired by the step-by-step presentation of [Algo Lab](https://byte-sized-algorithms.vercel.app/).

## Start here

Open public/index.html in a modern browser, or serve the files locally with `python -m http.server 8080 --directory public`. Vercel serves the public directory directly. No cloud API, package install or server process is required to study.

- **60 DSA topics** with complete Java and Python examples. Change the language, step with the arrow keys and use **Trace lines** to revisit a checkpoint. Cases are recorded examples. Copy the program to experiment with other inputs locally.
- **34 AI topics** with worked examples and short illustrative Python-style sketches. Some sketches use placeholder model functions.
- **95 glossary entries** and a searchable topic list. Press Ctrl/Cmd + K to jump to a lesson.
- **Recall** gives a quick check and a speaking prompt. Explain the topic without notes, then open the key points and identify what you missed. Quiz progress, language choice, theme and speaking notes stay in local browser storage.

### Suggested sequence

Start with Big O and array indexing. If code syntax is new, use the glossary to look up assignment, condition, loop iteration, index and method. Compare the two implementations and run one in your own editor. Predict an output before pressing play, try a second input, and return the next day to explain the invariant and cost from memory.

The AI track goes from features and labels through neural networks, transformers, adaptation and retrieval. Describe a worked example aloud, then explain one limitation and how you would verify an answer.

## Development

The website is static HTML, CSS and JavaScript. To regenerate public/dsa.js use Python 3.10+ with a JDK 21 installation and a `python` executable on PATH. Run `python build.py` from the repository root. Only build trusted templates because this executes example code.

- dsa.py contains Java programs and lesson text. The ~ annotations define checkpoints, array state and messages.
- examples.py contains equivalent Python programs. The @ suffix links corresponding lines.
- build.py compiles instrumented Java classes and runs both languages on 141 sample cases. It checks normalized outputs, selected expected answers and sorting results. The viewer replays Java snapshots and highlights the corresponding Python lines. These are teaching checkpoints, not every machine instruction.
- public/ai.js, public/words.js, public/visual.js and public/app.js provide AI lessons, definitions, diagrams and navigation.

## Reading

[Open Data Structures](https://opendatastructures.org/) · [CP-Algorithms](https://cp-algorithms.com/) · [ML Crash Course](https://developers.google.com/machine-learning/crash-course) · [Dive into Deep Learning](https://d2l.ai/) · [Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter1/1) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401).

MIT licensed. See LICENSE.
