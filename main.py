import lexer

def main():
    text = """
        int num = 1 + 1
    """
    lexer_ = lexer.Lexer(text)
    print(lexer_.lex())


if __name__ == "__main__":
    main()
