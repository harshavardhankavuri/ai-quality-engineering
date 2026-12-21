# Week 26: NLP foundations

**Learn:** Text cleaning, vocabulary, bag-of-words, TF-IDF, tokenisation and text classification.

**Read:** [scikit-learn: text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction), [Working with text data](https://scikit-learn.org/1.4/tutorial/text_analytics/working_with_text_data.html)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week26.py
```

## 2. Assignment

Files: [text_classifier.py](text_classifier.py) and [data/tickets.json](data/tickets.json) (given)

Classify synthetic support tickets with TF-IDF. Then test spelling variations, empty text, very long text and unseen words. Record what the model does, including where it is wrong.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
from sklearn.feature_extraction.text import CountVectorizer
vectoriser = CountVectorizer().fit(["login failed", "login ok"])
print(vectoriser.transform(["login login error"]).toarray())
```

<details><summary>Answer</summary>

```text
[[0 2 0]]
```

The vocabulary is failed, login, ok. "error" was never seen, so it disappears without warning.

</details>

**Question 2**

```python
from sklearn.feature_extraction.text import CountVectorizer
v = CountVectorizer()
rows = v.fit_transform(["the test did fail not pass", "the test did pass not fail"]).toarray()
print((rows[0] == rows[1]).all())
```

<details><summary>Answer</summary>

```text
True
```

Bag-of-words ignores word order, so two opposite sentences look identical.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What does TF-IDF reward? Why does "the" get a low weight?
2. What happens to a word that was not in the training data?
3. Name two things an LLM can do here that TF-IDF cannot, and one advantage TF-IDF still has.

## Definition of done

- [ ] All automated checks for this week pass
- [ ] The test cases cover spelling, empty, long and unseen text
- [ ] I can explain the limits of classical NLP baselines compared with LLMs
