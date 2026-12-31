# The dice example

## What it does
The dice example randomizes a hand(5 dice) and shows its sum to the user.

### main.py

[`01 __main__.py`](../exercise/src/dice/__main__.py)

The main function creates a Hand and calls `hand.roll()` generating numbers for the Die objects. It then prints all of the values and `hand.total()`

### dice.py
[`02 dice.py`](../exercise/src/dice/dice.py)

`class Die`
- The die class keeps variables of its sides, the imported rng method and its last rolled value. It has the `.roll()` method which calls the supplied rng method and sets the dices.value to the retrieved value.

`class Hand`
- The hand class creates an array of die using the specified count as the amount. It has two methods `roll()` and `total()`. Roll generates values in the die objects and total fetches them.

## The code

The die code uses dependency injection to control its randomness. 

```python 
...
    def __init__(self, sides: int = 6, rng: random.Random | None = None) 
        ...
        self._rng = rng or random.Random()
        ...
    def roll(self) -> int:
        ...
        self.value = self._rng.randint(1, self.sides)
        return self.value
```
What I found interesting about this implementation is that the default value for the sides are set in the inits values while the rngs default is set while assigning the classes variables.

Back on topic,
this way of implementing the randomness makes testing much easier since you can create a faked version of the randomness and use that to test for specific values. Just like its done in the test code.

```python
class FixedRandom(random.Random):
    """A stand-in for random.Random that returns given values, in order."""

    def __init__(self, *values: int) -> None:
        super().__init__()
        self._values = list(values)

    def randint(self, a: int, b: int) -> int:
        return self._values.pop(0)
```

## Measurements
The measurements all showed up as A rank, with only Hand ranking a 4(which isn't bad at all).

| Function             | Cyclomatic compexity | Cognitive complexity |
|----------------------|---------------------:|---------------------:|
| `Die.__init__`       |                    3 |                    2 |
| `Die.roll`           |                    1 |                    0 |
| `Hand.__init__`      |                    3 |                    1 |
| `Hand.total`         |                    3 |                    1 |
| `Hand.roll`          |                    2 |                    0 |

scores from running 
```bash
uv run poe metrics
```

## Test coverage
The coverage tested the entire dice repo except the `__main__.py`. Actually testing that file isn't really needed because it just works as a bootloader telling the interpreter what function to begin with and initializing the usage.

![Coverage report for the dice package: every line is run by a test](img/coverage.png)
*Figure 1. Coverage report for dice package. Notice how `__main__.py` has no tests.

## Diagrams
```mermaid
classDiagram
  Hand *-- Die
  class Die {
    +int sides
    +int value
    +roll() int
  }
  class Hand {
    +list dice
    +roll() list
    +total() int
  }
```
```mermaid
flowchart TD
    Main[Main] -->|initialize hand| Hand
    Main--> print(print dice values and total)

    Hand --> |initialize dice| dice
    dice --> die.roll(die.roll)
    die.roll --> |generates value| dice
    dice --> |calculates sum| Hand 
    Hand --> |fetches| Main

    print --> END
```