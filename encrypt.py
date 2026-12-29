"""Зашифровать сайт новым паролем:  python encrypt.py путь/к/kvartira-3d.html
Нужно: pip install cryptography. Исходный файл НЕ кладите в репозиторий."""
import base64, getpass, os, re, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.hashes import SHA256
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def build(source, password):
    here = os.path.dirname(os.path.abspath(__file__))
    html = open(source, encoding="utf-8").read()
    html = re.sub(r'<script src="https://cdnjs[^"]*three[^"]*"></script>', "", html)
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(SHA256(), 32, salt, 600000).derive(password.strip().encode())
    data = base64.b64encode(salt + iv + AESGCM(key).encrypt(iv, html.encode(), None)).decode()
    page = open(os.path.join(here, "lock.html"), encoding="utf-8").read().replace("__DATA__", data)
    open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(page)

if __name__ == "__main__":
    pw = getpass.getpass("Новый пароль (от 12 символов): ")
    if len(pw.strip()) < 12 or pw != getpass.getpass("Ещё раз: "):
        sys.exit("Пароль слишком короткий или не совпал")
    build(sys.argv[1], pw)
    print("Готово: index.html")
