# Week 59: Memory and context management

**Learn:** Session state, short-term memory, long-term memory concepts, retrieval from memory, stale facts and deletion requirements.

**Read:** [LangGraph: memory](https://docs.langchain.com/oss/python/concepts/memory), [ICO: right to erasure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week59.py
```

## 2. Assignment

File: [memory_store.py](memory_store.py)

Create synthetic conversations over several sessions. Test correct recall, conflicting updates, stale data and isolation between users. Then write data lifecycle notes in `notes.md`: what is stored, why, for how long and how it is deleted.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
memory = ["prefers mornings", "prefers evenings"]
print("prefers mornings" in memory, "prefers evenings" in memory)
```

<details><summary>Answer</summary>

```text
True True
```

An append-only memory holds both facts, so the model may use either. Store one current value per key, and keep the history separately.

</details>

**Question 2**

```python
cache = {}
def remember(user_name, fact):
    cache.setdefault(user_name, []).append(fact)
remember("Sam", "allergic to penicillin")
remember("Sam", "no allergies")
print(cache["Sam"])
```

<details><summary>Answer</summary>

```text
['allergic to penicillin', 'no allergies']
```

Two different people called Sam now share one memory. Use a unique user ID as the key.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between the context window, session state and long-term memory?
2. Which facts should an agent never store?
3. A user corrects a fact. What must happen to the old value?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Memory is scoped, can be updated and is tested
- [ ] No data crosses between users
- [ ] The data lifecycle notes are complete
