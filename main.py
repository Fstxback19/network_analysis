#!/usr/bin/env python3
from scapy.all import sniff
from scapy.layers.inet import IP
from scapy.layers.l2 import Ether
import hashlib
import sys


def analyze_network_traffic():
    def packet_callback(packet):

        if IP in packet:
            source_ip = packet[IP].src
            destination_ip = packet[IP].dst
            protocol = packet[IP].proto
            print(f"Джерело: {source_ip} -> Призначення: {destination_ip} | Протокол: {protocol}")

            if Ether in packet:
                source_mac = packet[Ether].src
                destination_mac = packet[Ether].dst
                print(f"MAC джерела: {source_mac} -> MAC призначення: {destination_mac}")
            print("-" * 50)

    try:
        print("Починаємо сканування мережевого трафіку...")
        sniff(iface="lo", prn=packet_callback, count=10)
        print("Аналіз трафіку завершено.")
    except KeyboardInterrupt:
        print("\nСканування зупинено користувачем.")
        sys.exit(0)
    except PermissionError:
        print("❌ Помилка: Потрібні права адміністратора для захоплення пакетів!")
        print("Запустіть скрипт з sudo: sudo python3 script.py")
        sys.exit(1)


def process_password_hash():
    password = input("Введіть пароль для хешування: ")
                                                    #MD5 is old and unsafe! Vikorist SHA - 256
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    print(f"SHA-256 хеш пароля: {sha256_hash}")

    check_password = input("Введіть пароль для перевірки: ")
    check_hash = hashlib.sha256(check_password.encode()).hexdigest()

    if check_hash == sha256_hash:
        print("✅ Хеші співпадають! Пароль правильний.")
    else:
        print("❌ Хеші не співпадають! Пароль неправильний.")


def main():
    analyze_network_traffic()

    choice = input("\nБажаєте продовжити з створенням та перевіркою хешів паролів? (так/ні): ").strip().lower()
    if choice == "так":
        process_password_hash()
    else:
        print("Програма завершена.")


if __name__ == "__main__":
    main()