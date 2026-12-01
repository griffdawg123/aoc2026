from collections import Counter
from math import prod


def count_occurrences(items):
    return dict(Counter(items))


def multiply(items):
    return prod(items)


class FilterModule(object):
    def filters(self):
        return {
            "count_occurrences": count_occurrences,
            "multiply": multiply,
        }
