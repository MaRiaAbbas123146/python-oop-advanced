class RemoteControl:
    def __init__(self):
        self.channels = ["HBO", "CNN", "BBC", "ESPN", "Discovery"]
        self.index = 0

    def next_channel(self):
        if self.index == len(self.channels) - 1:
            self.index = 0
        else:
            self.index += 1

        return self.channels[self.index]


remote = RemoteControl()

print("Current channel:", remote.channels[remote.index])

print("Next channel:", remote.next_channel())
print("Next channel:", remote.next_channel())
print("Next channel:", remote.next_channel())
print("Next channel:", remote.next_channel())
print("Next channel:", remote.next_channel())
