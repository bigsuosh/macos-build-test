import os
from cryptography.fernet import Fernet
from getpass import getpass
import tkinter as tk
from tkinter import filedialog

def main():
    print("🔐 ENV Encryptor - Manual Input Version with File Dialog\n")

    # گرفتن ورودی‌ها
    api_key = input("API_KEY: ")
    secret_key = input("SECRET_KEY: ")
    telegram_bot_token = input("TELEGRAM_BOT_TOKEN: ")
    telegram_chat_id = input("TELEGRAM_CHAT_ID: ")
    email_address = input("EMAIL_ADDRESS: ")
    email_password = input("EMAIL_PASSWORD: ")  
    
    # استفاده از tkinter برای انتخاب فایل
    print("📁 Please select the Secret.key file...")

    root = tk.Tk()
    root.withdraw()  # پنجره اصلی را پنهان می‌کنیم
    file_path = filedialog.askopenfilename(
        title="Select your secret.key file",
        filetypes=[("Key Files", "*.key"), ("All Files", "*.*")]
    )

    if not file_path or not os.path.exists(file_path):
        print("❌ The file is not selected or does not exist.")
        return

    # خواندن کلید
    with open(file_path, 'rb') as key_file:
        key = key_file.read()

    # ساختن محتویات env
    env_content = f"""API_KEY={api_key}
SECRET_KEY={secret_key}
TELEGRAM_BOT_TOKEN={telegram_bot_token}
TELEGRAM_CHAT_ID={telegram_chat_id}
EMAIL_ADDRESS={email_address}
EMAIL_PASSWORD={email_password}
"""

    # رمزنگاری
    fernet = Fernet(key)
    encrypted = fernet.encrypt(env_content.encode())

    # ذخیره فایل رمزنگاری شده
    with open(".env.enc", "wb") as enc_file:
        enc_file.write(encrypted)

    print("\n✅ The .env.enc file was created successfully.")

if __name__ == "__main__":
    main()