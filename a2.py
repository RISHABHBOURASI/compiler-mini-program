import subprocess
import os

def compile_c_code():
    filename = "program.c"
    with open(filename, "w") as f:
        code = input("Enter your C code (end with 'END'): \n")
        lines = []
        while code.strip() != "END":
            lines.append(code)
            code = input()
        f.write("\n".join(lines))

    # Compile using gcc
    compile_cmd = f"gcc {filename} -o program"
    compile_process = subprocess.run(compile_cmd.split(), capture_output=True, text=True)
    
    if compile_process.returncode != 0:
        print("Compilation Error:")
        print(compile_process.stderr)
        return

    # Run the compiled program
    run_process = subprocess.run("./program", capture_output=True, text=True)
    print("Output:")
    print(run_process.stdout)

    # Clean up
    os.remove(filename)
    os.remove("program")

compile_c_code()
