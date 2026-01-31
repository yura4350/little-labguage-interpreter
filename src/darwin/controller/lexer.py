from .darwin_tokens import Token

class Lexer():
	def __init__(self):
		pass

	@staticmethod
	def match(lexeme: str) -> Token:
		lexeme = lexeme.lower()
		if lexeme == "move":
			return Token.MOVE
		if lexeme == "left":
			return Token.LEFT
		if lexeme == "right":
			return Token.RIGHT
		if lexeme == "infect":
			return Token.INFECT
		if lexeme == "ifempty":
			return Token.IFEMPTY
		if lexeme == "ifwall":
			return Token.IFWALL
		if lexeme == "ifsame":
			return Token.IFSAME
		if lexeme == "ifenemy":
			return Token.IFENEMY
		if lexeme == "ifrandom":
			return Token.IFRANDOM
		if lexeme == "go":
			return Token.GO
		else:
			return Token.ERROR
		
	@staticmethod
	def string_to_num(string: str) -> int | float:
		if "." in string:
			return float(string)
		return int(string)
	
	@staticmethod
	def is_comment(line: str) -> bool:
		if line[0] == "#":
			return True
		return False


	@staticmethod
	def read_source(path: str) -> dict[int, tuple[Token, int | float]]:
		commands: dict[int, tuple[Token, int | float]] = {}
		inc: int = 1
		with open(path, "r") as infile:
			for line in infile:
				if Lexer.is_comment(line):
					continue
				lexemes = line.split()
				if len(lexemes) > 2:
					continue
				if len(lexemes) < 1:
					continue
				command = Lexer.match(lexemes[0])
				if command == Token.ERROR:
					continue
				if command == Token.INFECT:
					arg = 0
				else:
					arg = Lexer.string_to_num(lexemes[1])
				commands[inc] = (command, arg)
				inc += 1
		return commands
	
	@staticmethod
	def lex(species_names: list[str]) -> dict:
		out = {}
		folder = "../../../data/darwin_species/"
		folder = "data/darwin_species/"
		extension = ".darwin"
		for species in species_names:
			out[species] = Lexer.read_source(folder + species + extension)

		return out
