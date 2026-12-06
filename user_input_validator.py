class UserInputValidator:
    """Picks the positive integers out of a list of strings."""

    def validate_positive_integers(self, values):
        """Return the strings in values that are positive integers, as ints."""
        positive_integers = []
        for value in values:
            text = value.strip()
            # Only plain digits count, so "-3", "2.5" and "abc" are skipped.
            if text.isascii() and text.isdigit() and int(text) > 0:
                positive_integers.append(int(text))

        self.display_message(len(values), len(positive_integers))
        return positive_integers

    def display_message(self, total, valid):
        """Print a short summary once validation has finished."""
        print(f"Validation complete: {valid} of {total} values are positive integers.")
