# loop: Process of repeating a set of instructions until a specific condition is met.
# while loop: A control flow statement that allows code to be executed repeatedly based on a given condition.
# continue: A statement that skips the current iteration of a loop and proceeds to the next iteration.
# break: A statement that terminates the loop and transfers control to the statement following the loop.

# Basic while loop
# count = 0
# while count < 5:
#     print(count)
#     count += 1

# Using break to exit a loop
# i = 1
# while True:
#     print(i)
#     i += 1
#     if i > 4:
#         break

# Using continue to skip current iteration
j = 0
while j < 10:
    j += 1
    if j % 2 == 0:  # Skip even numbers
        continue
    print(j)  # Prints only odd numbers