# DrawPlot: Local AI‑Driven Table & Diagram Renderer

## Overview

DrawPlot is a local rendering engine designed to convert AI‑generated structured specifications (JSON) into high‑quality PNG tables. It integrates with Groq's LLM API to generate symbolic or numeric data representations such as trigonometric tables, statistical charts, or structured study diagrams.

This project is built to function like a lightweight local MCP (Model Context Protocol) agent: you write a natural‑language prompt, the model returns structured data, and DrawPlot renders it into a precise, clean graphical output.

The rendering engine is built using Python and Pillow, while model interaction is handled through Groq’s OpenAI‑compatible API.

---

## Core Goals

* Convert **AI‑generated JSON table specifications** into perfectly formatted PNG images.
* Support **symbolic mathematical expressions** (e.g., `/root 3 / 2`, `1 / /root 3`) without floating‑point approximations.
* Produce **high‑resolution**, visually polished tables for academic or study purposes.
* Allow **local, offline‑capable rendering** once the JSON spec is available.
* Provide a clean modular structure that supports future extensions (graphs, flowcharts, diagrams, etc.).

---

## Project Structure

```
drawPlot/
 ├── .venv/                     # Python virtual environment
 ├── src/
 │    ├── config.py             # Global settings (dimensions, fonts, API credentials)
 │    ├── groq_client.py        # Groq API client + JSON enforcement logic
 │    ├── table_renderer.py     # Core engine converting JSON → PNG table
 │    └── run_agent.py          # Entry point for generating a table image
 ├── data/
 │    └── fonts/                # Custom TrueType fonts for clean rendering
 │         ├── DejaVuSans.ttf
 │         └── DejaVuSans-Bold.ttf
 ├── output/
 │    └── trig_table.png        # Generated table images saved here
 ├── requirements.txt
 └── README.md (this document)
```

---

## Installation

### 1. Clone or create the project folder

```
mkdir drawPlot
cd drawPlot
```

### 2. Create and activate a virtual environment

```
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

Ensure your `requirements.txt` contains:

```
pillow
python-dotenv
openai
```

Then install:

```
pip install -r requirements.txt
```

### 4. Add your Groq API credentials

Create `.env` at the root:

```
GROQ_API_KEY=your_key_here
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL=openai/gpt-oss-20b
```

---

## How It Works

The pipeline is:

1. **You write a natural-language prompt** (e.g., “Generate a symbolic trigonometric table.”).
2. The prompt is passed to **Groq LLM**.
3. The system forces the model to output a **strictly valid JSON object** with:

   * `columns`
   * `rows`
   * Symbolic math values in `/root` format
4. The JSON is parsed locally.
5. `TableRenderer` draws a high-quality PNG using:

   * Adjustable fonts
   * Header styling
   * Thick bordered grid
   * Centered text
6. The final image is saved automatically in `/output/`.

---

## Rendering Features

### ✔ High resolution (2400×1400 default)

### ✔ Bold headers with adjustable font sizes

### ✔ `/root x` syntax for square roots

### ✔ `inf` for undefined values

### ✔ Uniform cell alignment and spacing

### ✔ Outer & inner borders with fixed line width

### ✔ Automatic layout calculation for rows and columns

---

## Example Prompt

Inside `run_agent.py`:

```python
prompt = "Generate a symbolic trigonometric table for angles 0, 30, 45, 60, 90. No decimals. Use /root format."
```

Running:

```
python -m src.run_agent
```

Produces:

```
output/trig_table.png
```

A clean, publication‑ready trig table rendered locally.

---

## Groq JSON Enforcement

Because Groq’s API version does not support `response_format`, the project enforces JSON format **using the system prompt itself**.

The system schema:

* Blocks decimals
* Requires symbolic expressions
* Demands pure JSON only
* Rejects √, ∞, superscripts
* Forces `/root` and `inf`
* Provides both allowed + forbidden examples

If model output has extra text, the auto‑parser extracts the JSON section safely.

---

## Extending the Project

### Planned capabilities:

* **Charts & graphs** (bar charts, line plots, etc.).
* **Flowcharts or block diagrams** rendered from JSON.
* **Index‑based table placement** (`r11`, `r21` mapping).
* **Dynamic column width computation** based on text size.
* **Support for LaTeX math → symbolic text conversion**.

### Long‑term direction:

Turn DrawPlot into a fully local "agent renderer" capable of:

* Taking instructions
* Receiving structured output from LLMs
* Drawing complex academic layouts
* Acting as a local UI/diagram generator

---

## Troubleshooting

### Text appears small

Adjust in `config.py`:

```
FONT_SIZE_HEADER = 56
FONT_SIZE_CELL = 48
```

### Model outputs decimals

Ensure the system schema section in `groq_client.py` is the strict symbolic version.

### Table is too small or too large

Modify:

```
IMAGE_WIDTH
IMAGE_HEIGHT
COLUMN_WIDTH
ROW_HEIGHT
```

### Fonts not loading

Ensure these files exist:

```
data/fonts/DejaVuSans.ttf
data/fonts/DejaVuSans-Bold.ttf
```

Otherwise Pillow uses fallback fonts.

---

## Final Notes

DrawPlot is intentionally modular:

* **Model‑agnostic** (can switch Groq → OpenAI → Local LLM)
* **Renderer‑agnostic** (tables now, charts later)
* **Stable JSON interface** between the LLM and renderer

This makes it an excellent foundation for personal study tools, teaching tools, and on‑device AI visualization systems.

If you extend the project, follow the same pattern:

* Define a JSON schema
* Ask the model to output ONLY that JSON
* Build a renderer for the new layout

This architecture scales infinitely with your creativity.

---

## License

This project is currently personal-use oriented. Add a license (MIT recommended) if you open-source it.
