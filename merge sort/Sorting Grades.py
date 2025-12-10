
     #  Sorting Exam Grades with merge sort

def merge(a, p, q, r):
	
	n1 = q - p + 1
	n2 = r - q

	L = [0] * (n1)
	R = [0] * (n2)

	
	for i in range(0, n1):
		L[i] = a[p + i]

	for j in range(0, n2):
		R[j] = a[q + j+1]

	i = 0	 
	j = 0	 
	k = p	 
    
	while i < n1 and j < n2:
		if L[i] <= R[j]:
			a[k] = L[i]
			i += 1
		else:
			a[k] = R[j]
			j += 1
		k += 1

	
	while i < n1:
		a[k] = L[i]
		i += 1
		k += 1

	while j < n2:
		a[k] = R[j]
		j += 1
		k += 1


def mergeSort(a, p, r):
	if p < r:

		q = p + (r-p)//2

		mergeSort(a, p, q)
		mergeSort(a, q+1, r)
		merge(a, p, q, r)
  

grades =[ 77 , 90 , 50 , 65 , 88 , 90 , 84 , 91 , 74
		, 60 , 62 , 56 , 92 , 87 , 78 , 81 , 73 , 85 ]

print("The grades for exam is : ")
print(grades)

mergeSort(grades, 0 ,len(grades)-1)

print("\n")

print("The grades after sorting : ")
print(grades)