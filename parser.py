def parser_code(code):
    parsed_code = []
    lines = code.split("\n")
    for line in lines:
        words = line.split()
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
            if words[i] == "ADD":
                parsed_code.append({
                    "instr": "ADD",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

            # sub
            if words[i] == "SUB":
                parsed_code.append({
                    "instr": "SUB",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

            # mul
            if words[i] == "MUL":
                parsed_code.append({
                    "instr": "MUL",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

            # sub
            if words[i] == "DIV":
                parsed_code.append({
                    "instr": "DIV",
                    "arg1": words[i+1],
                    "arg2": words[i+2] if words[i+2].isalpha() else float(words[i+2])
                    })

            # out
            if words[i] == "OUT":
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

    # DEBUG
    #for x in parsed_code:
        #print(x)
    return parsed_code