from collections.abc import Callable

type PercentChangeHandler = Callable[[float], None]


class Percent:
    def __init__(self, steps: int = 100, on_change: PercentChangeHandler | None = None):
        self._f_value = 0.0
        self._steps = steps
        self._increment = 100 / steps
        self._on_change = on_change
        if on_change:
            on_change(self._f_value)

    def increment(self):
        """Advance one step, capped at 100%."""
        self._f_value = min(100.0, self._f_value + self._increment)
        if self._on_change:
            self._on_change(self._f_value)

    def set_steps(self, remaining_steps: int):
        """Set the remaining steps and recalculate the increment."""
        if remaining_steps > 0:
            self._steps = remaining_steps
            remaining_percentage = 100.0 - self._f_value
            self._increment = remaining_percentage / remaining_steps
        else:
            raise ValueError("Remaining steps must be greater than zero.")

    def reset(self, value: float = 0.0, steps: int = 100):
        """Reset the value and the step count, and recalculate the increment."""
        self._f_value = value
        self.set_steps(steps)
        if self._on_change:
            self._on_change(self._f_value)

    @property
    def value(self) -> float:
        return self._f_value

    @value.setter
    def value(self, value: float):
        """Set the value and recalculate the increment.

        Raise ValueError outside 0–100.
        """
        if 0.0 <= value <= 100.0:
            self._f_value = value
            if self._on_change:
                self._on_change(self._f_value)
            self.set_steps(self._steps)
        else:
            raise ValueError("Value must be between 0 and 100 for a percentage.")
