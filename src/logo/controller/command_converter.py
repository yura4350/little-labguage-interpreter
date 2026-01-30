from .logo_commands import *

class CommandConverter:
    """
    Responsibility: Map text strings to Executable Command Objects.
    Output: A list of Command objects.
    """
    def __init__(self):
        """Configuration of the language"""
        self.command_map = {
            "fd": (ForwardCommand, 1),
            "bk": (BackwardCommand, 1),
            "lt": (LeftTurnCommand, 1),
            "rt": (RightTurnCommand, 1),
            "pendown": (PenDownCommand, 0),
            "penup": (PenUpCommand, 0),
            "showt": (ShowTurtleCommand, 0),
            "hidet": (HideTurtleCommand, 0),
            "home": (HomeCommand, 0),
            "stamp": (StampCommand, 0)
            
        }
    
    def convert(self, tokens):
        """
        Takes a list of strings ['fd', '50'] and returns [ForwardCommand(50)]
        """
        commands = []
        
        # Turn list into an Iterator to consume args safely
        token_iter = iter(tokens)

        try: 
            while True:
                # Get the command keyword
                word = next(token_iter).lower()

                if word in self.command_map:
                    cmd_type, num_args = self.command_map[word]

                    # Get the required arguments
                    args = []
                    for _ in range(num_args):
                        arg_str = next(token_iter)
                        args.append(float(arg_str)) # convert to number
                
                    new_command = cmd_type(*args) # *args -> list is passed as values, not as a list of values
                    commands.append(new_command)
        
                else:
                    print(f"Warning: Unknown command '{word}'")
        
        except StopIteration:
            # This happens if a command is missing an argument (e.g., "FD" at end of file)
            # or simply when the loop finishes naturally.
            pass
    
        return commands