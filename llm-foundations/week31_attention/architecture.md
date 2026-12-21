# Simplified transformer

## Data flow

```mermaid
flowchart TD
    A[Text] --> B[Tokens]
    B --> C[TODO: embeddings and position]
    C --> D[TODO: attention]
    D --> E[TODO]
    E --> F[Next-token probabilities]
```

Label each arrow with what flows along it. Show which part repeats.

## Attention with a small example

Sentence: "The test failed because **it** timed out."

Which words should "it" attend to, and why? Show your numbers.

## What attention does not guarantee

1.
2.
3.

## Glossary

| Term | Definition | Why a tester should care |
|---|---|---|
| Token | | |
| Embedding | | |
| Self-attention | | |
| Query, key, value | | |
| Positional information | | |
| Transformer block | | |
| Context window | | |
| Logits | | |
