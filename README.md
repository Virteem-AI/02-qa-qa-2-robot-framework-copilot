# Starter repo - QA-2

TaskFlow mini-application to test with Robot Framework Browser Library.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
rfbrowser init
python app.py
```

In a second terminal:

```bash
robot --outputdir results tests/robot/taskflow.robot
```

## To Create During the Exercise

- `tests/robot/taskflow.robot`
