import logging


class Parser:
    """
    Responsibility: Read files, strip comments, and handle text formatting.
    Output: A simple list of strings (e.g., ['fd', '50', 'rt', '90'])
    """

    def parse(self, filename):
        tokens = []
        try:
            with open(filename, "r") as f:
                for line in f:
                    code_only = line.split("#")[0]

                    # Strip by whitespaces and strip extra spaces
                    parts = code_only.strip().split()

                    tokens.extend(parts)
        except FileNotFoundError:
            logging.error(f"Could not find file {filename}")

        return tokens
