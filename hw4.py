class Media:
    def __init__(self, name):
        self.name = name

    def play(self):
        print("Ijro etilmoqa...")

class Audio(Media):
    def __init__(self, name, size):
        self.size = size
        super().__init__(name)

class Video(Media):
    def __init__(self, name, dur):
        self.dur = dur
        super().__init__(name)


a1 = Audio("ali", 400)
v1 = Video("vali", 20)

a1.play()
v1.play()