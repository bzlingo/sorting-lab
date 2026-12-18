def counting_sort(A):
  if len(A) == 0:
    return []
  max_element = max(A)
  c = [0] * (max_element + 1)
  for i in range(len(A)):
    c[A[i]] += 1
  print("c = ", c)
  for i in range(1, len(c)):
    c[i] += c[i - 1]
  print("s = ", c)  
  B = [0] * len(A)
  for i in range(len(A) - 1, -1, -1):
    B[c[A[i]] - 1] = A[i]
    c[A[i]] -= 1
  print("B = ", B)
  return B
