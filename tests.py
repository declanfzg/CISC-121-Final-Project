import sorting

black = (0, 0, 0)
grey = (100, 100, 100)
white = (255, 255, 255)

# Each sort should put the pixels from dark to bright
assert sorting.insertion_sort([white, black, grey]) == [black, grey, white]
assert sorting.merge_sort([white, black, grey]) == [black, grey, white]
assert sorting.quick_sort([white, black, grey], 0, 2) == [black, grey, white]

# edge cases = empty list, 1 pixel
assert sorting.merge_sort([]) == []
assert sorting.insertion_sort([grey]) == [grey]

# pixels outside low & high shouldn't move
assert sorting.sort_row([white, grey, black, grey], 50, 200, "merge sort") == [white, grey, black, grey]
assert sorting.sort_row([grey, (60, 60, 60), white], 50, 200, "merge sort") == [(60, 60, 60), grey, white]

# insertion sort on list that's already sorted -> n - 1 comparisons
sorting.count = 0
sorting.insertion_sort([black, grey, white])
assert sorting.count == 2

print("Tests passed")
