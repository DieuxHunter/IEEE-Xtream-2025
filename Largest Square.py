#Largest Square
"""Time limit: 1000 ms
Memory limit: 128 MB

Template
You should implement a function that takes as argument a square matrix with 
N rows and N columns. The elements of the matrix are digits from 
0 to9. You need to find the largest square that lies within the bounds of the matrix and contains a single distinct digit. Return the size of the square.

Desired solution Your solution should run in 

O(N)^2 and use O(N) auxiliary memory.

Standard input
The template code reads on the first line a single integer N.

Each of the next N lines contains N digits representing the elements of the matrix.

Standard output
The template calls your function and prints the result."""

#Solution
def largest_square(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    n = len(matrix)
    # Usamos una fila DP para mantener memoria O(N)
    dp = [0] * n
    max_side = 1  # Mínimo lado posible es 1 si hay un dígito
    
    for i in range(n):
        prev_dp = 0  # Valor anterior de dp[j-1]
        for j in range(n):
            if i == 0 or j == 0:
                # Primera fila o columna, el lado es 1 si el dígito es único
                if j > 0 and matrix[i][j] == matrix[i][j-1]:
                    dp[j] = dp[j-1] + 1
                else:
                    dp[j] = 1
            else:
                # Caso general
                if matrix[i][j] == matrix[i-1][j-1] and matrix[i][j] == matrix[i-1][j] and matrix[i][j] == matrix[i][j-1]:
                    temp = min(dp[j], dp[j-1], prev_dp) + 1
                    dp[j] = temp
                else:
                    dp[j] = 1
            prev_dp = dp[j]  # Guardamos el valor anterior
            max_side = max(max_side, dp[j])
    
    return max_side

# Leer entrada
n = int(input())
matrix = []
for _ in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Calcular y imprimir resultado
result = largest_square(matrix)
print(result)

"""Nota: La plataforma pone unas restricciones de código como tal, pero si fuera así podríamos hacerlo de la siguiente forma:

Analizando la matriz que dejan puesto en el CS acad, entonces capás me fuera por:"""

# Parameter matrix is an array of arrays of integers
# Each array has the same length, and the number of arrays
# is equal to len(matrix) (aka the matrix is square)


n = int(input())
matrix = []
for i in range(n):
    matrix.append(list(map(int, input().split(' '))))
answer = largest_square(matrix)
print(answer)


"Esas son las restricciones como tal que pone, por lo tanto arreglando o adaptandonos a eso:"
def largest_square(matrix):
    if not matrix or not matrix[0]:
        return 0
    n = len(matrix)
    dp = [0] * n
    max_side = 0
    for i in range(n):
        temp = [0] * n
        for j in range(n):
            temp[j] = 1
            if i > 0 and j > 0 and matrix[i][j] == matrix[i-1][j] == matrix[i][j-1] == matrix[i-1][j-1]:
                temp[j] = min(temp[j-1], dp[j], dp[j-1]) + 1
            max_side = max(max_side, temp[j])
        dp = temp
    return max_side


"quedando completo como:"
# Parameter matrix is an array of arrays of integers
# Each array has the same length, and the number of arrays
# is equal to len(matrix) (aka the matrix is square)

def largest_square(matrix):
    if not matrix or not matrix[0]:
        return 0
    n = len(matrix)
    dp = [0] * n
    max_side = 0
    for i in range(n):
        temp = [0] * n
        for j in range(n):
            temp[j] = 1
            if i > 0 and j > 0 and matrix[i][j] == matrix[i-1][j] == matrix[i][j-1] == matrix[i-1][j-1]:
                temp[j] = min(temp[j-1], dp[j], dp[j-1]) + 1
            max_side = max(max_side, temp[j])
        dp = temp
    return max_side

n = int(input())
matrix = []
for i in range(n):
    matrix.append(list(map(int, input().split(' '))))
answer = largest_square(matrix)
print(answer)

"Metiendo en la plataforma me dio todo bien :3"