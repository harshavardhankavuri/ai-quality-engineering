"""Week 33 assignment: measure how much responses vary.

Run it from the llm-foundations folder:
    python week33_sampling/sampling_experiment.py

Check your work:
    python -m pytest checks/test_week33.py
"""

import random


def make_simulated_model(temperature, seed):
    """Return a fake model: a function that takes a prompt and returns text.

    A higher temperature makes the less likely answers more common. The seed makes
    this fake repeatable. Real providers may not offer that.
    """
    generator = random.Random(seed)
    answers = ["Paris", "Paris.", "The capital is Paris.", "Lyon"]
    weights = [1, 0.3 * temperature, 0.3 * temperature, 0.1 * temperature]
    return lambda prompt: generator.choices(answers, weights)[0]


def run_repeatedly(model, prompt, runs, is_success):
    """Call the model `runs` times and return a summary dictionary.

    Keys: "runs", "distinct" (number of different outputs), "top_share" (share of
    the most common output), "success_rate" (share where is_success(text) is true)
    and "errors" (number of calls that raised). An error counts as a failed run
    and must not stop the experiment. It is not an output.
    """
    raise NotImplementedError


def compare_settings(make_model, settings, prompt, runs, is_success):
    """Run the experiment once per setting and return {setting: summary}.

    make_model(setting) returns a model function.
    """
    raise NotImplementedError


def main():
    results = compare_settings(
        lambda temperature: make_simulated_model(temperature, seed=1),
        [0, 0.5, 1.5], "What is the capital of France?", 50, lambda text: "Paris" in text)
    for temperature, summary in results.items():
        print(temperature, summary)


if __name__ == "__main__":
    main()
