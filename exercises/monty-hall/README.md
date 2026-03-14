# Monty Hall Problem

Simulates the Monty Hall problem to demonstrate a counterintuitive result in probability. See [Monty Hall problem — Wikipedia](https://en.wikipedia.org/wiki/Monty_Hall_problem).

## The problem

- A car is hidden behind one of 3 doors.
- The contestant picks a door.
- The host opens a different door that does not have the car.
- The contestant can stick with their choice or switch to the remaining door.

## The result

Switching wins **2/3** of the time. Staying wins only **1/3** of the time. The simulation confirms this empirically over many games.

## Run

```bash
python monty_hall.py
```

Prompts for the number of games and whether the contestant switches. Displays the first few games in detail, then prints the win percentage.
