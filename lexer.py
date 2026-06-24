# Lexer.py
# This file contains the lexer that will tokenize the language

from enum import Enum
import re

# types of tokens available. will be expanded
class TokenTypes(Enum):
    # the right side of the equals is a list of characters that fit the token. The lexer class will specify how many fit the token
    # have to use regex syntax for some token types
    OPREG = "-=%*/" # regular mathematical operators like + and -
    OPBIN = "&|^~" # binary operators like or: |, and: &, xor: ^
    OPCOM = "<>=" # comparator operators
    LITER = "[A-Za-z0-9]" # literals like strings, ints, floats, etc
    LPARE = "(" # left parenthesis
    RPARE = ")" # right parenthesis. parenthesis are represented as different tokens as opposed to lexemes to make it easier to distinguish them in the AST
    IDENT = "[A-Za-z0-9]" # identifier like variable name
    ASSIG = "=+-*/" # assignment

class Token:
    def __init__(self, type_, lexeme):
        self.type = type_
        self.lexeme = lexeme

    def __repr__(self):
        return f"{self.type}:{self.lexeme}"


class Lexer:
    def __init__(self, text):
        self.text = text
        self.position = 0 # used along with the advance method to allow finer control than a basic for loop
        self.current_char = text[self.position] # gets the first character into the lexer
        self.finished = False # sets the lexer to finish when it reaches the end of the text

        self.current_token_types = []
        
    # works to allow us to advance by a single character at a time
    def advance(self):
        if self.position < len(self.text): # so the program will never try to advance past the end of the text 
            self.position += 1
            if self.position == len(self.text):
                self.finished = True
            else:
                self.current_char = self.text[self.position]
        else:
            self.finished = True


    # given a character it removes impossible types from the list of possible types
    def reduce_token_types(self):
        exists = False
        for i in TokenTypes:
            if self.current_char not in i.value:
                if i in self.current_token_types:
                    self.current_token_types.remove(i)
            else:
                exists = True
        return exists

    # the method that advances through the text and forms a token, returning when one is formed
    def form_token(self):

        token_type = None
        current_token = "" # the buffer where characters will be stored while token is being formed
        self.current_token_types = list(TokenTypes) # this list will contain all possible types of the current token and once it can no longer be that it will switch to the other token    

        while True: # loops until a token is formed
            ### print(self.current_token_types) ### test
            ### print(self.current_char) ### test
            ### print(current_token) ### test
            if len(self.current_token_types) == 1: # when there can only be one possible token type
                token_type = self.current_token_types[0] # stores this value for later
            char_in_set = self.reduce_token_types() # removing impossible token types
            if not char_in_set:
                print(f"char {self.current_char} not in set, returning token") # when we see an invalid character such as space it will break the tokens at that point. hacky solution
                self.advance() # exists so the space/invalid wont be counted twice
                return Token(token_type, current_token)
            if len(self.current_token_types) == 0 or self.finished: # when all token types are exhausted or we cannot check any further or we encounter a space we return our token
                ### print("FORMED") ### test
                return Token(token_type, current_token)
            
            current_token += self.current_char
            self.advance()
                    
            
    # method that actually lexes the text and generates the tokens
    def lex(self):
        tokens = []
        while self.position < len(self.text):
            print(self.position) ### test
            print(len(self.text)) ### test
            token = self.form_token()
            ### print(token) ### test
            tokens.append(token)
        return tokens
        
