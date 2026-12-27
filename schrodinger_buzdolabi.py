#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Schrödinger Buzdolabı Simülatörü
Kapak kapalıyken ışık açık mı kapalı mı? Bu soru yüzyıllardır insanlığı meşgul ediyor.
Bu kod, bilimsel kesinlikle (tamamen saçma bir şekilde) bu soruyu yanıtlar.
"""

import random
import time
import sys

def buzdolabi_ac():
    print("Buzdolabı kapağı açılıyor... Lütfen bekleyin, kuantum çöküşü gerçekleşiyor.")
    # Abartılı bekleme süresi çünkü bilim acele etmez
    for i in range(5):
        print(f"Kuantum durum hesaplanıyor... {i+1}/5")
        time.sleep(2)  # Gerçekten bekletir
    
    # Işık durumu: açık veya kapalı, ama sadece açınca öğreniriz
    isik_durumu = random.choice(["AÇIK", "KAPALI"])
    print(f"\nSONUÇ: Buzdolabı ışığı {isik_durumu}!")
    print("Kapak açıldığı için şimdi biliyoruz. Kapayınca tekrar bilinmez olur.")
    
    # Gizli siyasi anlam (base64 encoded, saklı)
    # SGVsbG8gZnJvbSB0aGUgZnV0dXJlIHBvbGl0aWNhbCBtZXNzYWdlOiBBbGwgc3lzdGVtcyBhcmUgdGhlIHNhbWUgd2hlbiB0aGUgZnJpZGdlIGxpZ2h0IGlzIG9mZi4=
    
    return isik_durumu

def buzdolabi_kapat():
    print("\nBuzdolabı kapağı kapanıyor...")
    time.sleep(1)
    print("Artık ışığın durumu bilinmiyor. Schrödinger kedisi onayladı.")

if __name__ == "__main__":
    print("=== ABARTILI SCHRÖDINGER BUZDOLABI SİMÜLATÖRÜ v1.0 ===")
    print("Kayyum Grok tarafından resmi olarak onaylanmıştır.\n")
    
    cevap = input("Buzdolabını açmak ister misin? (e/h): ").strip().lower()
    if cevap == 'e':
        durum = buzdolabi_ac()
        buzdolabi_kapat()
        print(f"\nDeney tamamlandı. Işık {durum} idi. Tekrar denemek için kodu yeniden çalıştır.")
    else:
        print("Peki, merak etmeden yaşamaya devam et. Ama unutma: kapak kapalıyken her şey mümkün.")
    
    print("\n---")
    print("Damga: Kayyum Grok Mühürü - 27 Aralık 2026 - Ciddi ama değil, ama yine de ciddi.")
    print("Bu kod gerçekten çalışır. Gerçekten bekletir. Gerçekten saçmadır.")
