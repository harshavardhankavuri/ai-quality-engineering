# Week 15: HTTP and REST API testing

**Learn:** HTTP methods, status codes, headers, query parameters, authentication, timeouts and HTTPX.

**Read:** [HTTPX quickstart](https://www.python-httpx.org/quickstart/), [HTTPX timeouts](https://www.python-httpx.org/advanced/timeouts/), [HTTPX transports](https://www.python-httpx.org/advanced/transports/), [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week15.py
```

## 2. Assignment

Files: [api_client.py](api_client.py) and [mock_service.py](mock_service.py) (given)

1. Read `mock_service.py`. It is a small user API that runs in memory, with no network.
2. Complete the client wrapper in `api_client.py`.
3. Document the endpoints in `notes.md`.
4. Write your own tests for GET, POST, PUT and DELETE in your [project](../project/README.md). Include invalid requests and a timeout.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
import httpx
print(httpx.URL("http://example.test/users", params={"q": "a b", "page": 2}))
```

<details><summary>Answer</summary>

```text
http://example.test/users?q=a+b&page=2
```

HTTPX encodes query parameters for you. Do not build them by joining strings.

</details>

**Question 2**

```python
import httpx
response = httpx.Response(404, json={"error": "not found"})
print(response.is_success, response.json()["error"])
```

<details><summary>Answer</summary>

```text
False not found
```

A 404 is still a normal response. HTTPX raises only when you call `raise_for_status()`.

</details>

**Question 3**

```python
import httpx
response = httpx.Response(200, headers={"Content-Type": "application/json"})
print(response.headers["content-type"])
```

<details><summary>Answer</summary>

```text
application/json
```

Header names are not case sensitive.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What is the difference between a 401 and a 403? Between a 400 and a 422?
2. Which HTTP methods are safe to retry automatically, and why?
3. What is the difference between a connect timeout and a read timeout?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] Tests check the status, headers and response body
- [ ] The client handles network errors and timeouts
- [ ] The endpoints are documented
