from validador import validar_senha
# Caixa preta: não me importa com o código.
# Só as entradas e saída.
def teste_caixa_preta():
    print("Caixa preta:")
    print(validar_senha("abc") == False)
    print(validar_senha("abcdefghi") == False)
    print(validar_senha("abc12345") == False)
    print(validar_senha("Abc12345") == True)

# Caixa Branca: sei da lógica interna -> crio
# casos para cobrir todos os caminhos
def teste_caixa_branca():
    print("Caixa branca:")
    print(validar_senha("Short1"))
    print(validar_senha("Longeenough"))
    print(validar_senha("LONG12345"))

# Caixa cinza: sei que precisa de número e maisculo
# mas simulo o mundo real
def teste_caixa_cinza():
    print("Caixa cinza:")
    print(validar_senha("senha123"))
    print(validar_senha("Senha123"))
    print(validar_senha("Senha"))
