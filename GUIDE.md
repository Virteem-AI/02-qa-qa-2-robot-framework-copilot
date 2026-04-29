# Exercise Guide - QA-2

## Goal

Create acceptance tests for TaskFlow using Robot Framework and Browser Library.

## Steps

1. Create `repo/tests/robot/taskflow.robot`.
2. Ask Copilot:

```text
Generate Robot Framework acceptance tests for this TaskFlow web app using Browser Library.
Cover: page load, add task, high priority badge, mark done, delete task and filter by status.
Use Settings, Variables, Test Cases and Keywords sections.
```

3. Review keyword readability.
4. Run:

```bash
robot --outputdir results tests/robot/taskflow.robot
```

5. Use Copilot to fix failures if needed.
6. Add at least one additional test manually.

## Expected Output

- At least five Robot Framework test cases.
- Reusable keywords.
- A Robot Framework HTML report.
