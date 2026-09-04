

class PasswordStrengthService:
    """
    Responsible for evaluating password strength.
    """

    @staticmethod
    def evaluate(password: str) -> tuple[str, int]:
        """
        Evaluate password strength.

        Returns:
            tuple[str, int]:
                Strength label and score from 0 to 5.
        """

        if not password:
            return "Empty", 0

        score = 0

        length = len(password)

        if length >= 8:
            score += 1

        if length >= 12:
            score += 1

        if length >= 16:
            score += 1

        if any(char.isupper() for char in password):
            score += 1

        if any(char.islower() for char in password):
            score += 1

        if any(char.isdigit() for char in password):
            score += 1

        if any(not char.isalnum() for char in password):
            score += 1

        score = min(score, 5)

        if score <= 1:
            strength = "Very Weak"
        elif score == 2:
            strength = "Weak"
        elif score == 3:
            strength = "Fair"
        elif score == 4:
            strength = "Strong"
        else:
            strength = "Very Strong"

        return strength, score