# import sys

# # Retrieve the name from command-line arguments
# if len(sys.argv) > 1:
#     print(f"Hello, {sys.argv[1]}!")

# else:
#     print("No name provided.")




import sys

# Read data from stdin
name = sys.stdin.read().strip()
print(f"Hello, {name}!")