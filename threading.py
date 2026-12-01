import threading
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


# Record the start time before starting threads
t = time.time()


# Create the first thread for calculating squares
# target = function the thread will execute
# args = arguments passed to the function (must be a tuple)
t1 = threading.Thread(target=calc_square, args=(arr,))


# Create the second thread for calculating cubes
t2 = threading.Thread(target=calc_cube, args=(arr,))


# Start the first thread
t1.start()


# Start the second thread
t2.start()


# Wait for the first thread to finish
t1.join()


# Wait for the second thread to finish
t2.join()


# Calculate and print the total execution time
print("Done in:", time.time() - t)
