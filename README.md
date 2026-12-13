# 🏁 Pit Wall: Formula 1 Graph-RAG assistant

Ask questions about Formula 1 World Championship results from 1950 to 2024 and predict podium finishes. Every answer is retrieved from a **Neo4j knowledge graph** and then worded by **two language models side by side**. A tuned **Random Forest** predicts whether a driver finishes on the podium, with **SHAP / LIME** explanations.

![Start lights and car intro](docs/intro.png)

| Chat | Prediction |
|---|---|
| ![chat](docs/answers.png) | ![prediction](docs/prediction.png) |

## What it does

- **💬 Chat:** you can ask questions like *Who won the 2019 German Grand Prix?*, *How many wins did Hamilton have at Silverstone before 2020?* or *Compare Hamilton and Bottas as team-mates*.
  - **Follow-ups** such as *What about Verstappen?* reuse the conversation memory.
  - If a name is ambiguous, the app asks which driver you mean.
  - **Out-of-scope** questions get a polite refusal. These include weather, tyres, lap times, budgets and the future.
- **🤖 Two models side by side:** pick any two of eight models: Gemini 3 Flash, Gemini 3.1 / 3.5 Flash-Lite and Gemma 4 (two sizes) on Google AI Studio, plus GPT-OSS 120B / 20B and Qwen 3.8 on Groq. Few-shot prompting on/off and prompt v1/v2 are also selectable.
- **🔍 How I answered:** shows the intent, the extracted entities, the Cypher query and its parameters, the retrieved rows and a drawing of the subgraph behind the answer.
- **🏆 Podium prediction:** fill in 12 pre-race inputs yourself, or type *Predict Norris at the 2024 Miami Grand Prix starting 3rd* in the chat. You get:
  - the podium probability
  - SHAP waterfall and LIME charts
  - an explanation written by a language model
  - the real result, when the race is in the data
- **🎨 Look and feel:** a dark F1 theme with a start-lights intro, a car that races across the screen, an animated circuit background, an animated probability gauge and a podium graphic. Animations turn off if your system asks for reduced motion.

## Run it locally (Windows, one click)

1. Install **Python 3.10** from <https://www.python.org/downloads/> and tick "Add python.exe to PATH". The saved model needs 3.10 and these exact package versions.
2. Download this repo: **Code → Download ZIP** (then unzip it), or `git clone` it.
3. Double-click **`run.bat`**.
   - The first run creates `.venv` and installs the packages, which takes a few minutes.
   - It also opens **`config.txt`** in Notepad. Fill it in (see below), save and close Notepad.
4. Your browser opens <http://localhost:8501>. Next time, double-clicking `run.bat` starts the app straight away.

**macOS / Linux:** run `./run.sh`. The first run creates `config.txt`. Fill it in, then run `./run.sh` again.

<details><summary>Manual steps (any OS)</summary>

```bash
python3.10 -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp config.example.txt config.txt        # then fill it in
streamlit run app.py
```
</details>

## Filling in `config.txt`

`config.txt` is **git-ignored**. Never commit it, because it holds your keys.

| Setting | What to put there |
|---|---|
| `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`, `NEO4J_DATABASE` | The Neo4j database that holds the F1 graph (see the next section). |
| `GEMINI_API_KEY` | Free key from <https://aistudio.google.com/apikey>. Used for the Gemini and Gemma models. |
| `GROQ_API_KEY` | Free key from <https://console.groq.com/keys>. Used for GPT-OSS and Qwen. |

**Without keys**, the app still runs. Each model column then shows "API connection error" and a direct reading of the rows retrieved from the graph.

## The F1 knowledge graph (Neo4j)

The app only **reads** the graph. Pick one option:

- **Option A: your own free Neo4j Aura instance** (<https://console.neo4j.io>) or **Neo4j Desktop**.
  1. Copy `kg/config.example.txt` to `kg/config.txt` and fill in the same connection.
  2. Load the graph once: `cd kg` then `..\.venv\Scripts\python Create_kg.py` (macOS/Linux: `../.venv/bin/python Create_kg.py`). It takes about 20 seconds and loads 51,113 nodes and 163,510 relationships.
  3. On Aura, the username and the database are both the **instance id**, not `neo4j`.
- **Option B: a shared database.** If a teammate already has the graph loaded, ask them **privately** for its connection and put it in `config.txt`.

Free Aura instances pause after a few days without use. Resume yours from the ⋯ menu in the Aura console.

## Troubleshooting

- **"Could not connect to the Neo4j knowledge graph":** check the URI and password in `config.txt`, and that the Aura instance is running (not paused).
- **"The database is empty":** load it with `kg/Create_kg.py` (option A above).
- **`py -3.10` not found:** install Python 3.10. Newer versions cannot load the saved model.
- **Port 8501 busy:** run `.venv\Scripts\streamlit run app.py --server.port 8502`.
- **A model is slow or answers "API connection error":** free tiers have daily limits. Pick another model in the sidebar.

## Project layout

```
app.py              Streamlit app (chat + podium prediction views)
f1rag/              intent classification, entities, Cypher templates, LLM layer, prediction, UI theme (ui.py)
kg/                 Milestone 2 graph loader (Create_kg.py) and its CSVs
model/              saved Milestone 1 Random Forest + global SHAP
models/             intent example embeddings
data/               Milestone 1 CSVs used for pre-race values
eval/               evaluation scripts, test sets and results
.streamlit/         theme
run.bat / run.sh    one-click start
```

## Team

Amr Abdelmoniem (58-3489) · Omar Ibrahim (58-4882) · Omar Issa (58-6296) · Nadiem Ahmed (58-1169)

Data: the Kaggle "Formula 1 World Championship (1950-2024)" dataset. This is a student project, not affiliated with Formula 1. The car and circuit drawings in the app are original.
