def counting_sort(A):
  if len(A) == 0:
    return []
  max_element = max(A)
  min_element = min(A)
  shift = -min_element # Shift all values so the minimum maps to index 0
  
  c = [0] * (max_element - min_element + 1)
  for val in A:
    c[val+shift] += 1
  print("c = ", c)
  for i in range(1, len(c)):
    c[i] += c[i - 1]
  print("s = ", c)  
  B = [0] * len(A)
  for i in range(len(A) - 1, -1, -1):
    idx = A[i] + shift
    B[c[idx] - 1] = A[i]
    c[idx] -= 1
  print("B = ", B)
  return B
