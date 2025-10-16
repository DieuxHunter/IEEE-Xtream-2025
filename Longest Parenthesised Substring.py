#Longest Parenthesised Substring
"""Time limit: 3750 ms
Memory limit: 128 MB

You should implement a function that takes as argument a string 
S consisting only of parentheses. Return the size of the longest substring which is correctly parenthesised. If there is no solution return -1.

Desired solution
Solve the problem in O(len(S)).

Standard input
The template code reads on the first line the string S.

Standard output
The template calls your function and prints the result."""


"""Input		
))(

Output
-1

Explanation
There is no correctly parenthesised substring.

Input
())(()()

Output
4

Explanation
The suffix of length 4 is correctly parenthesised: ())(()()
 
Input
)(()())(

Output
6

Explanation
The solution starts at index 2 and ends at index 7: 
)(()())(

Input
(()())()

Output
8

Explanation
The entire string is correctly parenthesised."""


#Restricciones:
# Parameter paranthesis is a string consisting of characters '(' and ')'
# The function should return an integer
def longest_paranthesised_substring(paranthesis):
    "aqí puedo escribir"
###
paranthesis = input()
answer = longest_paranthesised_substring(paranthesis)
print(answer)

#SOLUCIÓN

# Parameter paranthesis is a string consisting of characters '(' and ')'
# The function should return an integer
def longest_paranthesised_substring(paranthesis):
    stack = []
    max_len = 0
    last_invalid = -1  # Índice antes del inicio de la cadena

    for i, ch in enumerate(paranthesis):
        if ch == '(':
            stack.append(i)
        else:  # ch == ')'
            if stack:
                stack.pop()
                if stack:
                    max_len = max(max_len, i - stack[-1])
                else:
                    max_len = max(max_len, i - last_invalid)
            else:
                last_invalid = i

    return max_len if max_len > 0 else -1

    
###
paranthesis = input()
answer = longest_paranthesised_substring(paranthesis)
print(answer)

"sI SALIÓ"