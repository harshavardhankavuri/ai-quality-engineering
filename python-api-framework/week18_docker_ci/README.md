# Week 18: Docker and CI pipeline

**Learn:** Dockerfiles, images, containers, volumes, Compose and GitHub Actions workflow basics.

**Read:** [Docker: get started](https://docs.docker.com/get-started/), [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), [GitHub Actions: Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python), [Workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week18.py
```

## 2. Assignment

Files: [Dockerfile](Dockerfile), [compose.yaml](compose.yaml), [ci.yml](ci.yml)

Follow the TODOs to containerise your project and run it in CI. The checks read the files but do not run Docker, so also prove that they work:

1. Copy the files into your [project](../project/README.md) and run `docker compose run --rm tests`.
2. Copy `ci.yml` to `.github/workflows/` at the **root of the repository**. GitHub ignores workflows anywhere else. Set `working-directory` to your project folder.
3. Break a test on a branch, push it and confirm that the workflow fails but still uploads the report.

This completes Project 1.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import yaml
print(yaml.safe_load("version: 3.10"))
```

<details><summary>Answer</summary>

```text
{'version': 3.1}
```

YAML reads `3.10` as a number and drops the zero. Quote Python versions in workflow files: `"3.10"`.

</details>

**Question 2**

```python
import yaml
print(yaml.safe_load("on: push"))
```

<details><summary>Answer</summary>

```text
{True: 'push'}
```

PyYAML reads an unquoted `on` as the boolean `True`. GitHub reads it as text, so this only matters when your own scripts parse a workflow.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between an image and a container? Between a volume and a bind mount?
2. Why copy the requirements file before the rest of the code in a Dockerfile?
3. Why must the report upload step run even when tests fail?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] A fresh clone runs locally and in CI
- [ ] A failing test makes the workflow fail
- [ ] Reports are retained as artifacts
- [ ] The project README has a workflow badge
