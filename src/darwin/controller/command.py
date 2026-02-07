class Command:
    def __init__(self):
        self.requires_world = False

    def execute(self, creature, world=None) -> bool:
        """
        Returns True if the command changed the cursor (jump),
        False if normal increment should occur.
        """
        raise NotImplementedError()