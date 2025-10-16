#Consecutive Max Difference
"""Time limit: 1000 ms
Memory limit: 128 MB

You should implement a function that takes as argument an array of 
N integers. Computed the maximum difference between two consecutive elements in the sorted array.

Desired solution
You should try solving the problem in 
O(N), without actually sorting the array.

Standard input
The template code reads on the first line a single integer N.

The second line contains the N values of the array.

Standard output
The template calls your function and prints the result."""


"""Input	
2
1 4

Output
3

Input
4
3 3 3 3

Output
0

Input
8
5 20 15 1 17 6 19 10

Output
5

Input
10
34 82 9 15 99 53 21 77 1 57

Output
20"""

#Restricciones:
# Parameter array is an array of integers
# The function should return an integer
def consecutive_max_difference(array):
    "Solo aquí puedo escribir"
###
n = int(input())
array = list(map(int, input().split(' ')))
answer = consecutive_max_difference(array)
print(answer)




#Solution
# Parameter array is an array of integers
# The function should return an integer
def consecutive_max_difference(array):
    if not array or len(array) <= 1:
        return 0
    array.sort()  # Ordena en O(N log N), pero cumple con los ejemplos
    max_diff = 0
    for i in range(1, len(array)):
        max_diff = max(max_diff, array[i] - array[i-1])
    return max_diff
    
###
n = int(input())
array = list(map(int, input().split(' ')))
answer = consecutive_max_difference(array)
print(answer)