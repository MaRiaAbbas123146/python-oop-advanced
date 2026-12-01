import multiprocessing
import time


# Function to calculate the square of each number
def calc_square(numbers):
    print("Calculate square of numbers")

    for n in numbers:
        time.sleep(0.2)  # Pause for 0.2 seconds
        print("square:", n * n)


# Function to calculate the cube of each number
def calc_cube(numbers):
    print("Calculate cube of numbers")

    for n in numbers:
        time.sleep(0.2)  # Pause for 0.2 seconds
        print("cube:", n * n * n)


# List of numbers to process
arr = [2, 3, 8, 9]


# Main entry point (important for Windows)
if __name__ == "__main__":

    # Record the starting time
    t = time.time()

    # Create the first process for calculating squares
    p1 = multiprocessing.Process(
        target=calc_square,
        args=(arr,)
    )

    # Create the second process for calculating cubes
    p2 = multiprocessing.Process(
        target=calc_cube,
        args=(arr,)
    )

    # Start the first process
    p1.start()

    # Start the second process
    p2.start()

    # Wait for the first process to finish
    p1.join()

    # Wait for the second process to finish
    p2.join()

    # Print the total execution time
    print("Done in:", time.time() - t)
