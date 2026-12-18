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
    if count == m and one_miss:
        series = []
        for i in range(len(values)):
            count_2 = 0
            miss = 0
            if i + m < len(values):
                for j in range(m):
                    cur_val = values[i+j]
                    if check_in_range(cur_val, left, right):
                        count_2 += 1
                        series.append(cur_val)
                    else: 
                        miss += 1
                        if(miss != 2):
                            count_2 += 1
                            series.append(cur_val)
                        else: count_2 = 0; series = []; break
            else: pass
            if count_2 == m:
                index = values.index(series[0])
                values = values[i:i+m]
                break
    if len(series) != m or len(series) == 0: index = -1
    swaps = bubble_sort.bubble(values.copy())
    return [values,index,swaps]
