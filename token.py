
text = "This is a int sum = 10; a + b = 20"

tokens = ["This","is","a","int","sum","=","10",";","a","+","b","=","20"]
keywords = ["int"]

def token_type(token):
    if token in keywords:
        return "Keyword"
    elif token.isidentifier():
        return "Identifier"
    elif token.isdigit():
        return "Constant (Integer)"
    elif token in ["+", "-", "*", "/", "="]:
        return "Operator"
    elif token in [";", ",", "(", ")"]:
        return "Separator"
    else:
        return "Unknown"

for t in tokens:
    print(f"{t} -> {token_type(t)}")