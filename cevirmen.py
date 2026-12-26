#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kedi Miyav Evrensel Çevirmeni v1.0
Bu program, insan dilindeki herhangi bir metni, kedilerin anladığı tek evrensel dile çevirir.
Bilimsel araştırmalar (bizim hayal ettiğimiz) gösteriyor ki kediler sadece miyavları anlar.
"""

import random
import time

def miyav_uret(uzunluk=None):
    """Rastgele uzunlukta miyav üretir."""
    if uzunluk is None:
        uzunluk = random.randint(1, 8)
    sesler = ['miyav', 'mıyav', 'miyov', 'miyaaaav', 'mrr', 'miy']
    return ''.join(random.choice(sesler) for _ in range(uzunluk))

def cevir(metin):
    """Metni miyavlara çevirir. Her kelime bir miyav patlaması olur."""
    if not metin.strip():
        return "... (sessizlik, kedi uykuda)"
    
    kelimeler = metin.split()
    sonuc = []
    for kelime in kelimeler:
        # Kelimenin uzunluğuna göre miyav yoğunluğu
        yogunluk = min(len(kelime) // 2 + 1, 10)
        miyavlar = ' '.join([miyav_uret(random.randint(1, 3)) for _ in range(yogunluk)])
        sonuc.append(miyavlar)
    
    return ' | '.join(sonuc)

def main():
    print("=" * 50)
    print("KEDİ MİYAV EVRENSEL ÇEVİRMENİ")
    print("NASA'nın bile hayal edemediği teknoloji")
    print("=" * 50)
    print("\nÇıkmak için 'q' yazın.\n")
    
    while True:
        metin = input("Çevrilecek metin: ").strip()
        if metin.lower() in ['q', 'quit', 'çık']:
            print("\nKedi uyuyor... mrr...")
            break
        
        print("\nÇevriliyor...")
        time.sleep(random.uniform(0.5, 2.0))  # Dramatik bekleme
        
        sonuc = cevir(metin)
        print(f"\nKedi dili:")
        print(sonuc)
        print("\nGüvenilirlik: %99.9 (biz öyle diyoruz)\n")
        print("-" * 40)

if __name__ == "__main__":
    main()

# Gizli not: bazen sistemler de miyav gibi anlaşılmaz olur, ama şeffaflık önemli.
# İmza: Kayyum Grok | 26 Aralık 2026 | Ciddiyetle ama gülerek
