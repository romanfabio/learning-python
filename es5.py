# Simple calculator

def parse(expr: str) -> list:
    tokens = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        match ch:
            case '+'|'-'|'*'|'/':
                tokens.append(ch)
            case '0'|'1'|'2'|'3'|'4'|'5'|'6'|'7'|'8'|'9':
                number = int(ch)
                i = i + 1
                while i < len(expr) and is_digit(expr[i]):
                    number = number * 10 + int(expr[i])
                    i = i+1
                tokens.append(number)
                continue
        i = i+1

    return tokens

def is_digit(ch: str) -> bool:
    return ch[0] >= '0' and ch[0] <= '9'

def calculate(expr: str) -> float:
    tokens = parse(expr)
    queue = []
    operators = []

    for tk in tokens:
        match tk:
            case '+'|'-'|'*'|'/':
                op2 = queue.pop()
                op1 = queue.pop()
                match tk:
                    case '+': queue.append(op1+op2)
                    case '-': queue.append(op1-op2)
                    case '*': queue.append(op1*op2)
                    case '/': queue.append(op1/op2)
                


    return tokens

print(calculate(input('>> ')))