# Installation - QA-2

## Prerequisites

- Python 3.11+.
- `pip`.
- GitHub Copilot Chat or Agent Mode.
- Robot Framework Browser Library.

## Setup

From the `repo/` folder:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
rfbrowser init
```

Start the application:

```bash
python app.py
```

In a second terminal, run the Robot Framework tests after creating them:

```bash
robot --outputdir results tests/robot/taskflow.robot
```
