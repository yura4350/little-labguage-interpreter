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
            "stamp": (StampCommand, 0),

            "tell": (TellCommand, "GREEDY")
            
        }
    
    def convert(self, tokens):
        """
        Takes a list of strings ['fd', '50'] and returns [ForwardCommand(50)]
        """
        commands = []
        i = 0
        n = len(tokens)
        
        # Turn list into an Iterator to consume args safely
        while i < n:
            word = tokens[i].lower()
            i += 1

            if word in self.command_map:
                cmd_type, num_args = self.command_map[word]

                if num_args == "GREEDY":
                    turtle_ids = []

                    # Keep looking ahead as long as we see numbers
                    while i < n:
                        next_token = tokens[i]
                        
                        # Check if it looks like an integer
                        if next_token.isdigit(): 
                            turtle_ids.append(int(next_token))
                            i += 1  # Consume this argument
                        else:
                            # We hit a non-number (like "fd"), stop collecting!
                            break
                    
                    commands.append(cmd_type(turtle_ids))
                
                else:
                    args = []
                    try:
                        for _ in range(num_args):
                            if i < n:
                                arg_str = tokens[i]
                                args.append(float(arg_str))
                                i += 1
                            else:
                                print(f"Error: '{word}' is missing arguments.")
                                break
                        
                        # Create command only if we got enough args
                        if len(args) == num_args:
                            commands.append(cmd_type(*args))
                            
                    except ValueError:
                        print(f"Error: Invalid argument for '{word}'. Expected number.")

            else:
                print(f"Warning: Unknown command '{word}'")

        return commands
