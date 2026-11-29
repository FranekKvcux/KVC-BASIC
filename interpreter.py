import sys
import parser as p

def read(file):
    with open(file, "r", encoding="utf-8") as f:
        return f.read()

def interpret_and_execute(parsed_code):
    variables = {}
    for parsed_line in parsed_code:
        instruction = parsed_line["instr"]

        if instruction == "SET":
            variables[parsed_line["arg1"]] = parsed_line["arg2"]

        if instruction == "ADD":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] += variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] += parsed_line["arg2"]

        if instruction == "SUB":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] -= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] -= parsed_line["arg2"]

        if instruction == "MUL":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] *= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] *= parsed_line["arg2"]

        if instruction == "DIV":
            if parsed_line["arg2"] in variables:
                variables[parsed_line["arg1"]] /= variables[parsed_line["arg2"]]
            else:
                variables[parsed_line["arg1"]] /= parsed_line["arg2"]

        if instruction == "OUT":
            if instruction == "OUT":
                value = parsed_line["arg1"]

                if parsed_line.get("is_string", False):
                    print(value)
                elif value in variables:
                    print(variables[value])
                else:
                    print(value)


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