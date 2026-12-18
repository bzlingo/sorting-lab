import numpy as np


def counting_sort_digits(arr, exp):
    arr_size = arr.size
    pos_counters = np.array([0] * 10)
    neg_counters = np.array([0] * 10)
    pos_arr=[]
    neg_arr=[]
    for i in arr:
        if i >=0 :
            pos_arr.append(i)
        else:
            neg_arr.append(-i)

    # Turn lists to numpy arrays for faster calculations
    pos_arr=np.asarray(pos_arr)
    neg_arr=np.asarray(neg_arr)

    pos_size=pos_arr.size
    neg_size=neg_arr.size

    pos_op=np.array([0]*pos_size)
    neg_op=np.array([0]*neg_size)

    for i in range(pos_size): # count posive
        digit = (pos_arr[i] // exp) % 10
        pos_counters[digit] += 1

    for i in range (neg_size):  # count negative
        digit=(neg_arr[i]//exp)%10
        neg_counters[digit]+=1

    for i in range(1, 10):  # Cumulative summision
        pos_counters[i] += pos_counters[i - 1]
        neg_counters[i]+=neg_counters[i-1]

    for i in range(pos_size-1,-1,-1):
        digit=(pos_arr[i]//exp)%10
        pos_op[pos_counters[digit]-1] =pos_arr[i]
        pos_counters[digit]-=1

    for i in range(neg_size-1,-1,-1):
        digit=(neg_arr[i]//exp)%10
        neg_op[neg_counters[digit]-1] =neg_arr[i]*-1
        neg_counters[digit]-=1

    # print(pos_op)
    # print(neg_op)
    for i in range(neg_size) :
        arr[i]=neg_op[neg_size-1-i]

    for i in range (pos_size):
        arr[i+neg_size]=pos_op[i]
    print(arr)

def radix_sort(arr):
    """#---------------=[Radix Sort]=---------------#"""
    arr=np.asarray(arr)
    max = np.max(arr)
    min = np.min(arr)
    maxDigits = np.maximum(max, (min * -1))
    exp = 1
    phase = 0
    while (maxDigits // exp) != 0:
        phase += 1
        print("---" * 5 + f"=[Phase : {phase}]=" + "---" * 5)
        counting_sort_digits(arr, exp)
        exp *= 10

    return arr
