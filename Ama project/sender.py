# import subprocess

# # Get user input
# name = input("Enter your name: ")

# # Execute the second script and pass the name as an argument
# subprocess.run(["python", "receiver.py", name])


import subprocess

# Get user input
name = input("Enter your name: ")

# Start the second script and pipe data to it
with subprocess.Popen(
    ["python", "receiver.py"],
    stdin=subprocess.PIPE,
    text=True
) as proc:
    proc.communicate(input=name)