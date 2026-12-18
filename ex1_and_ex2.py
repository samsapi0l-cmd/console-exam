import random
import bubble_sort

def check_in_range(value, left, right):
    return left <= value <= right

def random_series(seed, min, max, n, m, left, right, one_miss=False):
    rng = random.Random(seed)
    count = 0
    values = []
    series = []
    index = 0
    for i in range(n):
        if count == m: index = values.index(series[0]);break
        val = rng.randint(min,max)
        values.append(val)
        if check_in_range(val, left, right):
            count += 1
            series.append(val)
        else: 
            count = 0
            series = []
    if len(series) != m or len(series) == 0: index = -1
    swaps = bubble_sort.bubble(values.copy())
    return [values,index,swaps]
#a = random_series(4, 0, 4, 8, 3, 1, 3, 0)
#print(''.join(str(x) for x in a[0]) + ' ' + str(a[1]) + ' ' + str(a[2]))