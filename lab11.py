# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):  # Restated: Take in a list of numbers and return a list with them doubled async'ly
    # Outline (write your plan here first):
    #   Create a new async function that takes in an index and multiplies it by 2 in the list
    #   Run it for all the numbers with asyncio.gather() 
    
    # Function that doubles the element at an index
    async def double(index):
        numbers[index] *= 2

    # Put all the tasks in a list
    tasks = []
    for i in range(len(numbers)):
        tasks.append(double(i))

    # Run them all
    await asyncio.gather(*tasks) # The asterisk unpacks the list (turns it into its separate elements)

    return numbers


async def fastest(jobs): # Restated: Run all the jobs and return the one that finishes first
    # Outline:
    # Create a list of tasks
    # Run them with asyncio.as_completed() and return the letter label of the first one to finish
    async def run(jobLetter, seconds):
        await asyncio.sleep(seconds)
        return jobLetter

    tasks = []
    for job in jobs:
        tasks.append(run(*job)) # Unpack the tuple (char, num), give it to the run() func. & add it to the task list

    # Start the loop for the tasks
    
    for result in asyncio.as_completed(tasks):
        # First result is the fastest to complete
        return await result


def echo_once(host, port, message): # Restated: Send the server a message, get it back and return it
    # Outline:
    # Connect to the server
    # Send the message
    # Get the data and return it

    with socket.socket() as client:
        client.connect((host, port)) # connect
        client.sendall(message.encode()) # Send
        data = client.recv(1024)
        return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    pass


if __name__ == "__main__":
    main()
