"""Functions you use in more than one cell. In the notebook:

    from src.helpers import share
"""


def share(flags):
    """The share of True values in a column."""
    return flags.mean()
