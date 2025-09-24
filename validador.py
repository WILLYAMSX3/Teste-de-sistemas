def validar_senha(senha : str) -> bool:
    """
    Regras:
    -Minimo 8 caracteres
    -Deve ter pelo menos 1 número
    -Deve ter pelo menos 1 letra
    Maiúscula
    """
    if len(senha) <8:
        return False
    
    tem_numero = any(ch.isdigit() for ch in senha)
    tem_minusculo = any(ch.isupper() for ch in senha)
    return tem_numero and tem_minusculo