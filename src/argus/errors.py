"""Error classes for Argus."""


class ArgusError(Exception):
    """Base error for Argus."""

    pass


class GoalParsingError(ArgusError):
    """Error parsing goal input."""

    pass


class AmbiguousGoalError(ArgusError):
    """Goal is too ambiguous to process."""

    pass


class CollectionError(ArgusError):
    """Error collecting evidence."""

    pass


class SourceUnavailableError(CollectionError):
    """Source is unavailable."""

    pass


class EvaluationError(ArgusError):
    """Error evaluating evidence."""

    pass


class LowConfidenceError(ArgusError):
    """Confidence level too low to conclude."""

    pass
