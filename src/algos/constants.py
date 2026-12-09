from algos.generation import (
    almost_sort_list,
    dub_list,
    random_list,
    sort_list,
    sorted_flip_list,
)
from algos.sort import quick_sort, selection_sort

SIZES = (100, 1000, 10000)
REPEATS = 6
SEED = 52
SORTS = (
    selection_sort,
    quick_sort,
)

GENERATORS = (
    random_list,
    dub_list,
    sort_list,
    sorted_flip_list,
    almost_sort_list,
)
