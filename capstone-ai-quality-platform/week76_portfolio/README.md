# Week 76: Portfolio documentation and demonstration

**Learn:** Technical storytelling, explaining architecture, README quality, reproducible demos and responsible disclosure.

**Read:** [GitHub: about READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [Diátaxis](https://diataxis.fr/)

## 1. Assignment

Files: [capstone/README.md](../capstone/README.md) and [demo_script.md](demo_script.md)

Polish the repository for someone who has never met you. Write the README and a demo script of 5 to 8 minutes. Show one failure that your tests caught: it is more convincing than a perfect demo.

Before you publish, search the whole Git history for secrets, employer information and personal data. Deleting a file in a new commit does not remove it from the history.

```powershell
python -m pytest checks/test_week76.py
```

## 2. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. What will a reviewer understand in the first 30 seconds?
2. Which claim in your README has the weakest evidence?
3. What should you not publish, even though it would impress people?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] A reviewer can clone or inspect the project and understand the problem and the evidence
- [ ] The demo takes 5 to 8 minutes
- [ ] Nothing private is in the repository or its history
