def mini_python_compiler():
    print("Mini Python Compiler")
    print("Type 'exit' to quit")

    while True:
        code = input(">>> ")
        if code.strip() == "exit":
            break
        try:
            # Evaluate expressions first
            result = eval(code)
            if result is not None:
                print(result)
        except:
            # Execute statements
            try:
                exec(code)
            except Exception as e:
                print(f"Error: {e}")

mini_python_compiler()
