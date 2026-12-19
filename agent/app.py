import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_SALT_BYTES = 16
_DERIVED_KEY_BYTES = 64


def gerar_hash_senha(senha):
    """Gera o valor que deve ser armazenado na coluna usuarios.password."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")
    try:
        senha_bytes = senha.encode("utf-8")
    except UnicodeEncodeError as erro:
        raise ValueError("A senha deve conter texto UTF-8 válido.") from erro
    if len(senha_bytes) > 1024:
        raise ValueError("A senha excede o limite de 1024 bytes.")

    salt = secrets.token_bytes(_SALT_BYTES)
    derivada = hashlib.scrypt(
        senha_bytes,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_DERIVED_KEY_BYTES,
    )
    return f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${salt.hex()}${derivada.hex()}"


def verificar_senha(senha, valor_armazenado):
    """Verifica somente hashes scrypt no formato gerado acima."""
    if not isinstance(senha, str) or not isinstance(valor_armazenado, str):
        return False
    try:
        senha_bytes = senha.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if not senha_bytes or len(senha_bytes) > 1024:
        return False

    try:
        algoritmo, n, r, p, salt_hex, derivada_hex = valor_armazenado.split("$")
        if algoritmo != "scrypt" or (int(n), int(r), int(p)) != (
            _SCRYPT_N,
            _SCRYPT_R,
            _SCRYPT_P,
        ):
            return False

        salt = bytes.fromhex(salt_hex)
        derivada_esperada = bytes.fromhex(derivada_hex)
        if len(salt) != _SALT_BYTES or len(derivada_esperada) != _DERIVED_KEY_BYTES:
            return False

        derivada_recebida = hashlib.scrypt(
            senha_bytes,
            salt=salt,
            n=_SCRYPT_N,
            r=_SCRYPT_R,
            p=_SCRYPT_P,
            dklen=_DERIVED_KEY_BYTES,
        )
    except (ValueError, TypeError, OverflowError):
        return False

    return hmac.compare_digest(derivada_recebida, derivada_esperada)


def fazer_login(usuario, senha):
    """Autentica com consulta parametrizada e comparação de hash de senha."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    query = "SELECT password FROM usuarios WHERE username = ? LIMIT 1"
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(query, (usuario,)).fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."