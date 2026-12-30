# Chapter 13.9 - a custom exception class that stores the bad radius
class InvalidRadiusException(RuntimeError):
    def __init__(self, radius):
        super().__init__()
        self.radius = radius
