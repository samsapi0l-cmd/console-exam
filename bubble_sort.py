def out_of_order(a, b, descending):
    if descending:
        return a < b
    return a > b

def bubble(arr, descending=False):
    swaps = 0
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(arr[j], arr[j+1], descending):
                if(arr[j] == arr[j+1]):
                    continue
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swaps += 1
                swapped = True
        if not swapped: 
            break 
    return swaps