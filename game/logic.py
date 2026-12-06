
# game/logic.py

import random


DIFFICULTIES = {
    "Easy": 100,
    "Medium": 500,
    "Hard": 1000
}


class NumberDetective:

    def __init__(self, difficulty="Easy"):

        if difficulty not in DIFFICULTIES:
            raise ValueError("Invalid difficulty")

        self.difficulty = difficulty
        self.max_number = DIFFICULTIES[difficulty]

        self.reset(difficulty)

    def reset(self, difficulty=None):

        if difficulty is not None:

            if difficulty not in DIFFICULTIES:
                raise ValueError("Invalid difficulty")

            self.difficulty = difficulty
            self.max_number = DIFFICULTIES[difficulty]

        self.secret_number = random.randint(1, self.max_number)

        self.rounds = 0
        self.game_over = False
        self.history = []

    def validate_guesses(self, guesses):

        if len(guesses) != 3:
            raise ValueError("You must enter exactly 3 guesses")

        for guess in guesses:

            if type(guess) is not int:
                raise ValueError("Guesses must be integers")

            if not 1 <= guess <= self.max_number:
                raise ValueError(
                    f"Enter numbers between 1 and {self.max_number}"
                )

    def get_temperature(self, distance):

        if distance == 0:
            return {
                "label": "Correct!",
                "level": "correct",
                "icon": "🎯"
            }

        elif distance <= 5:
            return {
                "label": "Burning hot!",
                "level": "burning",
                "icon": "🔥"
            }

        elif distance <= 15:
            return {
                "label": "Hot!",
                "level": "hot",
                "icon": "🌡️"
            }

        elif distance <= 30:
            return {
                "label": "Warm!",
                "level": "warm",
                "icon": "☀️"
            }

        else:
            return {
                "label": "Cold!",
                "level": "cold",
                "icon": "❄️"
            }


    def submit_guesses(self, guesses):

        if self.game_over:
            raise RuntimeError("Game is already over")

        self.validate_guesses(guesses)

        self.rounds += 1

        # Calculate distance of each guess
        distances = [
            abs(guess - self.secret_number)
            for guess in guesses
        ]

        # Find the closest guess
        closest_index = distances.index(min(distances))

        closest_guess = guesses[closest_index]
        closest_distance = distances[closest_index]

        # Check winning condition
        won = self.secret_number in guesses

        if won:
            self.game_over = True

        # Determine whether the closest guess is high or low
        if won:
            direction = "correct"

        elif closest_guess < self.secret_number:
            direction = "too_low"

        else:
            direction = "too_high"

        temperature = self.get_temperature(
            closest_distance
        )

        result = {
            "round": self.rounds,
            "guesses": guesses.copy(),
            "closest_guess": closest_guess,
            "distance": closest_distance,
            "temperature": temperature,
            "direction": direction,
            "won": won
        }

        self.history.append(result)

        return result
