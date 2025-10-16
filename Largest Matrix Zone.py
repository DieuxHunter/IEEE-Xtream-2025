#Largest Matrix Zone
"""Time limit: 1000 ms
Memory limit: 128 MB

You should implement a function that takes as argument a matrix with
N rows and M columns, where each cell is equal to either 0 or 1

We say that two cells equal to 1 are neighbours if they share one of the four sides.

A zone is a maximal subset of cells equal to 1 such that any cell is accessible from any other cell by moving only along neighbours.

You are asked to find and return the size of the largest zone that lies strictly inside the matrix (it doesn't contain any cells on the first/last row/column). If there isn't any such zone, return -1.

Desired solution
Your solution should work in O(N*M).

Standard input
The template code reads on the first line contains two integers N and M.

Each of the next N lines contains M integers representing the elements of the matrix.

Standard output
The template calls your function and prints the returned result.

Input	
3 3
0 0 0
0 1 0
0 0 0

Output
1

Input
5 4
0 1 0 0
1 1 0 0
0 0 1 0
0 1 1 0
1 0 0 1

Output
3

Input
3 4
0 1 1 0
1 1 1 1
0 0 0 0

Output
-1"""

#Restricciones:
# Parameter matrix is an array of arrays of integers
# Each element of matrix will have the same length
# The function should return an integer
def largest_matrix_zone(matrix):

    "Solo aquí puedo escribir"
    
n, m = map(int, input().split(' '))
matrix = [0] * n
for i in range(n):
    matrix[i] = list(map(int, input().split(' ')))
answer = largest_matrix_zone(matrix)
print(answer)

#SOLUCIÓN:

# Parameter matrix is an array of arrays of integers
# Each element of matrix will have the same length
# The function should return an integer
def largest_matrix_zone(matrix):
    if not matrix or not matrix[0]:
        return -1
    
    n, m = len(matrix), len(matrix[0])
    visited = [[False] * m for _ in range(n)]
    max_zone = -1

    def is_valid(i, j):
        return 0 < i < n-1 and 0 < j < m-1

    def dfs(i, j):
        if not is_valid(i, j) or matrix[i][j] == 0 or visited[i][j]:
            return 0
        visited[i][j] = True
        size = 1
        # Vecinos: arriba, abajo, izquierda, derecha
        for ni, nj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if is_valid(ni, nj) and matrix[ni][nj] == 1 and not visited[ni][nj]:
                size += dfs(ni, nj)
        return size

    # Explorar solo celdas internas
    for i in range(1, n-1):
        for j in range(1, m-1):
            if matrix[i][j] == 1 and not visited[i][j]:
                zone_size = dfs(i, j)
                # Verificar si la zona está completamente dentro
                if zone_size > 0:  # Si se encontró una zona, es válida por is_valid
                    max_zone = max(max_zone, zone_size)

    return max_zone

n, m = map(int, input().split(' '))
matrix = [0] * n
for i in range(n):
    matrix[i] = list(map(int, input().split(' ')))
answer = largest_matrix_zone(matrix)
print(answer)

"Este si estaba diff, pero de forma general saqué un 50%"