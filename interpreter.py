import sys
import parser as p

def evaluate_condition(left, operator, right):
    match operator:
        case "==":
            return left == right
        case "!=":
            return left != right
        case ">=":
            return left >= right
        case "<=":
            return left <= right
        case ">":
            return left > right
        case "<":
            return left < right

    raise ValueError(f"Unknown operator: {operator}")

def read(file):
    with open(file, "r", encoding="utf-8") as f:
        return f.read()

def interpret_and_execute(parsed_code):
    variables = {}  # name: value
    else_on = False # if "IF" is False it will skip until it will not be "ENDIF" or "ELSE"
    for parsed_line in parsed_code:
        instruction = parsed_line["instr"]

        if instruction == "ENDIF":
            else_on = False

        if instruction == "ELSE":
            if else_on:
                else_on = False
            else:
                else_on = True

        if else_on:
            continue

        if instruction == "SET":
            variables[parsed_line["arg1"]] = parsed_line["arg2"]

        elif instruction == "ADD":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] += variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] += parsed_line["arg2"]

        elif instruction == "SUB":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] -= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] -= parsed_line["arg2"]

        elif instruction == "MUL":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] *= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] *= parsed_line["arg2"]

        elif instruction == "DIV":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] /= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] /= parsed_line["arg2"]

        elif instruction == "OUT":
            value = parsed_line["arg1"]

            if parsed_line.get("is_string", False):
                value = value.replace("\\n", "\n")
            elif value in variables:
                value = variables[value]

            print(value, end="")

        elif instruction == "IF":
            operator = parsed_line["operator"]
            if parsed_line["left"] in variables:
                left = variables[parsed_line["left"]]
            else:
                left = float(parsed_line["left"])

            if parsed_line["right"] in variables:
                right = variables[parsed_line["right"]]
            else:
                right = float(parsed_line["right"])

            result = evaluate_condition(left, operator, right)
            if not result:
                else_on = True
            else:
                else_on = False

        elif instruction == "IN":
            type_ = parsed_line["type"]
            if type_ == "INT":
                user = input()
                variables[parsed_line["name"]] = int(user)
            elif type_ == "STR":
                user = input()
                variables[parsed_line["name"]] = str(user)
            elif type_ == "FLOAT":
                user = input()
                variables[parsed_line["name"]] = float(user)

if __name__ == "__main__":
    if sys.argv[1]:
        if sys.argv[1].endswith(".kbs"):
            file = sys.argv[1]
            code = read(file)
            parsed_code = p.parser_code(code)
            interpret_and_execute(parsed_code)
        else:
            print("error:   file must be .kbs")
    else:
        print("error:   must set arg")