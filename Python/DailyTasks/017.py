# Valid Parentheses
# Given a string containing only (, ), {, }, [ and ], determine whether the brackets are valid.

# A string is valid if:
# - Every opening bracket has a matching closing bracket.
# - Brackets are closed in the correct order.
brackets = input()
pairs = {
    ')': '(',
    '}': '{',
    ']': '['
}
try:
    stack  = []
    for b in brackets:
        if b in '({[':
            stack.append(b)
        else:
            if not stack:
                print(False)

            if stack[-1] != pairs[b]:
                    print(False)
            stack.pop()
    else:
        print(True)
except IndexError:
    print("Wrong input")