# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** Dag Sandström (CatDruid in git)
- **Email:** dagwowlirare@gmail.com
- **Education program:** *your program*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

Good code is code that explains itself. Without comment or documentation the code should still be readable. A full understanding of the could would greatly be helped by both comments and documentation but those should not be needed to read it. Ex. A wrapper should be usable without knowing the underlying workings. It should also be reusable by multiple parts of the project. Reducing code dupication and reducing debug time since all parts using it would (in theory) show the same side effect.

On the topic of tests. I usually do not work using tests, or Test driven development in general. My opinion on the matter is that there are both pros and cons to test driven development. There comes a point where you would spend more time working on the tests rather than actuall production code. Some parts really benefit from tests while other parts would be hinderd by it. One part that can be used as a good example of where tests shine is with api intergations.

Making code versitile and modular is also a vital part of clean code. Hardcoded variables, settings, choices are a big part of what make code unclean. What does the variables mean? This kind of question should not arise while looking at clean code since the code should explain itself.

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->
New to me:
- uv
- poe
- ruff
- pytest
- radon + complexipy
### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

In the Exercise 04 I wrote unit tests for the Pig game. This was mostly an introduction to writing unit tests and the complexity it can bring. Teaching me how to write both normal 

```python
def test_a_hold_adds_the_turn_total_to_the_score(game):
    game.die = FakeDie(5)

    game.roll()
    game.hold()

    assert game.scores["Ada"] == 5
```

And Parameterized Tests

```python
@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    game.die = FakeDie(value)

    game.roll()

    assert game.turn_total == value
```

### An open question

- The tests failed to find the bug, questioning the model painted by professionals using TTD.

### What I think now

I think that the tests can be useful while developing code but actually writing the tests seem like it would bog down the speed of production. Maybe an LLM would be useful for writing theise tests? They could easily be double checked by a human in no time so my fear of accidentaly implementing errors in production tests using an LLM would be minimal.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
