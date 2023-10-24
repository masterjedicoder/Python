code = 'print("Hello, World!")'
exec(code)  # Output: Hello, World!
################################################
running = True
while running:
    code = []
    print("Enter your code. Type 'Run' when you want to run your code")
    while True:
        program = input(">>>: ")
        if program.lower == 'RUN'.lower():
            break
        elif program.lower() == 'QUIT'.lower():
            running = False
            break
        code.append(program)
    try:
        exec('\n'.join(code))
    except Exception as e:
        print(f"An error occurred: {e}")
    