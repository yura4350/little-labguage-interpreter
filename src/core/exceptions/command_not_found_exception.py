
class CommandNotFoundError(Exception):
    def __init__(self, message):
        super().__init__("\n\n\t" + message + "\n")