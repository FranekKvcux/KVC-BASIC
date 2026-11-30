import random as r

def parser_code(code):
    parsed_code = []
    lines = code.split("\n")
    for adrr_line in range(len(lines)):
        words = lines[adrr_line].split()
        wrds_len = len(words)
        for i in range(wrds_len):

        # comment
            if words[i].startswith(";") or words[i] == ";":
                continue

        # set
            if words[i] == "SET":
                parsed_code.append({
                    "instr": "SET",
                    "arg1": words[i+1],
                    "arg2": float(words[i+2])
                    })

        # add
            elif words[i] == "ADD":
                parsed_code.append({
                    "instr": "ADD",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

        # sub
            elif words[i] == "SUB":
                parsed_code.append({
                    "instr": "SUB",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

        # mul
            elif words[i] == "MUL":
                parsed_code.append({
                    "instr": "MUL",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

        # sub
            elif words[i] == "DIV":
                parsed_code.append({
                    "instr": "DIV",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

        # out
            elif words[i] == "OUT":
                output = " ".join(words[i + 1:])

                if output.startswith('"') and output.endswith('"'):
                    parsed_code.append({
                        "instr": "OUT",
                        "arg1": output[1:-1],
                        "is_string": True
                    })
                else:
                    parsed_code.append({
                        "instr": "OUT",
                        "arg1": words[i + 1],
                        "is_string": False
                    })

        # if
            elif words[i] == "IF":
                parsed_code.append({
                    "instr": "IF",
                    "left": words[i+1],
                    "operator": words[i+2],
                    "right": words[i+3]
                })

        # endif
            elif words[i] == "ENDIF":
                parsed_code.append({
                    "instr": "ENDIF"
                })

        # else
            elif words[i] == "ELSE":
                parsed_code.append({
                    "instr": "ELSE"
                })

        # in
            elif words[i] == "IN":
                parsed_code.append({
                    "instr": "IN",
                    "type": words[i+1],
                    "name": words[i+2]
                })

    # DEBUG
    #for x in parsed_code:
        #print(x)
    return parsed_code