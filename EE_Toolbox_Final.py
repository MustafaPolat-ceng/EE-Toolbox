import math

# --- YARDIMCI FONKSİYON: GÜVENLİ GİRDİ ALMA ---
# (Artık boş Enter basıldığında None dönüyor, 'q' izni verilirse onu da anlıyor)
def guvenli_sayi_al(mesaj, q_izni=False):
    while True:
        veri = input(mesaj).strip()
        
        # Kullanıcı boş bırakıp Enter'a basarsa (Üst menüye dönme sinyali)
        if veri == "":
            return None 
            
        # Eğer 'q' harfine izin verdiysek ve kullanıcı q yazdıysa
        if q_izni and veri.lower() == 'q':
            return 'q'
            
        try:
            sayi = float(veri)
            return sayi 
        except ValueError:
            print("❌ HATA: Lütfen geçerli bir sayı girin! (Üst menü için boş Enter'a basın)")
# ---------------------------------------------

while True:
    print("\n" + "="*45)
    print("        ⚡ EE-TOOLBOX ANA MENÜ ⚡        ")
    print("="*45)
    print("1 - Ohm Kanunu Hesaplayıcı (V/I/R)")
    print("2 - Eşdeğer Direnç Çözücü (Seri/Paralel)")
    print("3 - Thevenin Teoremi Çözücü")
    print("4 - Norton Teoremi Çözücü")
    print("5 - Wheatstone Köprüsü Denge Kontrolü")
    print("6 - Süperpozisyon (Toplamsallık) Hesaplayıcı")
    print("7 - Yıldız-Üçgen (Y-Δ) Dönüşümü")
    print("q - Programdan Çıkış")
    print("="*45)
    
    ana_secim = input("Lütfen kullanmak istediğiniz aracı seçin: ").lower()
    
    if ana_secim == 'q':
        print("EE-Toolbox kapatılıyor. İyi çalışmalar!")
        break
        
    elif ana_secim == '1':
        print("\n>>> MODÜL 1: OHM KANUNU BAŞLATILIYOR <<<")
        print("(Ana menüye dönmek için boş Enter'a basın)")
        while True:
            secim = input("\nHangi değeri hesaplamak istiyorsunuz? (V/I/R): ").lower()
            if secim == "": 
                break # Döngüyü kır, ana menüye dön

            if secim == 'v':
                akim = guvenli_sayi_al("I değerini giriniz (Amper): ")
                if akim is None: continue
                direnc = guvenli_sayi_al("R değerini giriniz (Ohm): ")
                if direnc is None: continue
                if direnc == 0:
                    print("❌ HATA: Direnç 0 olamaz!")
                    continue
                
                gerilim = akim * direnc
                print(f"\n>> V = {gerilim:.2f} Volt")

            elif secim == 'i':
                gerilim = guvenli_sayi_al("V değerini giriniz (Volt): ")
                if gerilim is None: continue
                direnc = guvenli_sayi_al("R değerini giriniz (Ohm): ")
                if direnc is None: continue
                
                if direnc == 0:
                    print("❌ HATA: Direnç 0 olamaz!")
                    continue
                akim = gerilim / direnc
                print(f"\n>> I = {akim:.2f} Amper")

            elif secim == 'r':
                gerilim = guvenli_sayi_al("V değerini giriniz (Volt): ")
                if gerilim is None: continue
                akim = guvenli_sayi_al("I değerini giriniz (Amper): ")
                if akim is None: continue
                
                if akim == 0:
                    print("❌ HATA: Akım 0 olamaz!")
                    continue
                direnc = gerilim / akim
                print(f"\n>> R = {direnc:.2f} Ohm")
            else:
                print("Lütfen geçerli bir seçim yapınız (V/I/R).")
        
    elif ana_secim == '2':
        print("\n>>> MODÜL 2: EŞDEĞER DİRENÇ BAŞLATILIYOR <<<")
        print("--- Direnç Hesaplayıcıları ---")
        print("(Direnç girişini bitirmek için 'q', Ana menüye dönmek için boş Enter'a basın)")

        direnc_kutusu = {}
        sayac = 1
        
        # Dirençleri Alma Döngüsü
        while True:
            # Artık manuel try-except yok, fonksiyonumuz q'yu da anlıyor!
            deger = guvenli_sayi_al(f"R{sayac} değerini giriniz ('q' ile sonlandırınız): ", q_izni=True)
            
            if deger is None: # Boş Enter basıldı
                break
            if deger == 'q':  # Giriş bitirildi
                break

            isim = f"R{sayac}"
            direnc_kutusu[isim] = deger
            sayac += 1
            
        # Kullanıcı boş basıp çıktıysa tablo göstermeden ana menüye dön
        if deger is None and len(direnc_kutusu) == 0:
            continue
            
        print("\n--- GİRİLEN DİRENÇLER TABLOSU ---")
        for direnc_ismi, degeri in direnc_kutusu.items():
            print(f"{direnc_ismi} : {degeri} Ohm")
        print(f"Toplam {len(direnc_kutusu)} adet direnç girdiniz.")

        if len(direnc_kutusu) > 0:
            print("\n--- Eşdeğer Direnç Çözücü ---")
            seri_grup = input("Seri bağlı dirençleri araya virgül koyarak yazın (Yoksa Enter'a basın): ")

            toplam_seri = 0
            if seri_grup.strip() != "":
                secilen_isimler = seri_grup.split(",") 
                for isim in secilen_isimler:
                    temiz_isim = isim.strip().upper() 
                    if temiz_isim in direnc_kutusu:
                        toplam_seri += direnc_kutusu[temiz_isim]

            print(f"\n>> Seçtiğiniz dirençlerin seri toplamı: {toplam_seri} Ohm")

            print("\n--- PARALEL BAĞLANTI HESAPLAMA ---")
            paralel_grup = input("Paralel bağlı dirençleri araya virgül koyarak yazın (Yoksa Enter'a basıp geçin): ")

            esdeger_paralel = 0
            if paralel_grup.strip() != "":
                paralel_isimler = paralel_grup.split(",")
                toplam_ters = 0
                
                for isim in paralel_isimler:
                    temiz_isim = isim.strip().upper()
                    if temiz_isim in direnc_kutusu:
                        r_deger = direnc_kutusu[temiz_isim]
                        if r_deger != 0:
                            toplam_ters += (1 / r_deger) 
                        
                if toplam_ters > 0:
                    esdeger_paralel = 1 / toplam_ters
                    print(f">> Seçtiğiniz dirençlerin paralel eşdeğeri: {esdeger_paralel:.2f} Ohm")

            genel_toplam = toplam_seri + esdeger_paralel
            print(f"\n=========================================")
            print(f"  DEVRENİN TOPLAM EŞDEĞER DİRENCİ: {genel_toplam:.2f} Ohm")
            print(f"=========================================\n")
        
    elif ana_secim == '3':
        print("\n>>> MODÜL 3: THEVENIN TEOREMİ ÇÖZÜCÜ <<<")
        print("Lütfen değerleri girin (Ana menüye dönmek için boş Enter'a basın):")
        
        v_th = guvenli_sayi_al("Thevenin Gerilimi (Vth - Volt): ")
        if v_th is None: continue
        r_th = guvenli_sayi_al("Thevenin Direnci (Rth - Ohm): ")
        if r_th is None: continue
        r_l = guvenli_sayi_al("İncelenecek Yük Direnci (RL - Ohm): ")
        if r_l is None: continue
        
        i_l = v_th / (r_th + r_l)
        v_l = i_l * r_l 
        
        print("\n" + "-"*30)
        print(f" Yük Akımı (IL)    : {i_l:.4f} Amper")
        print(f" Yük Gerilimi (VL) : {v_l:.4f} Volt")
        print("-"*30)
        
    elif ana_secim == '4':
        print("\n>>> MODÜL 4: NORTON TEOREMİ ÇÖZÜCÜ <<<")
        print("Lütfen değerleri girin (Ana menüye dönmek için boş Enter'a basın):")
        
        i_n = guvenli_sayi_al("Norton Akımı (In - Amper): ")
        if i_n is None: continue
        r_n = guvenli_sayi_al("Norton Direnci (Rn - Ohm): ")
        if r_n is None: continue
        r_l = guvenli_sayi_al("İncelenecek Yük Direnci (RL - Ohm): ")
        if r_l is None: continue
        
        i_l = i_n * (r_n / (r_n + r_l))
        v_l = i_l * r_l
        
        print("\n" + "-"*30)
        print(f" Yük Akımı (IL)    : {i_l:.4f} Amper")
        print(f" Yük Gerilimi (VL) : {v_l:.4f} Volt")
        print("-"*30)

    elif ana_secim == '5':
        print("\n>>> MODÜL 5: WHEATSTONE KÖPRÜSÜ KONTROLÜ <<<")
        print("(Ana menüye dönmek için boş Enter'a basın)")
        r1 = guvenli_sayi_al("Sol Üst Direnç (R1): ")
        if r1 is None: continue
        r3 = guvenli_sayi_al("Sol Alt Direnç (R3): ")
        if r3 is None: continue
        r2 = guvenli_sayi_al("Sağ Üst Direnç (R2): ")
        if r2 is None: continue
        r4 = guvenli_sayi_al("Sağ Alt Direnç (R4): ")
        if r4 is None: continue
        r5 = guvenli_sayi_al("Ortadaki Direnç (R5 - Galvanometre kolu): ")
        if r5 is None: continue
        
        if (r1 * r4) == (r2 * r3):
            print("\n✅ TEBRİKLER! Bu bir Dengede Wheatstone Köprüsü.")
            print(f"-> {r5} Ohm'luk orta dirençten akım GEÇMEZ. Onu devreden silebilirsiniz!")
            ust_kol = r1 + r2
            alt_kol = r3 + r4
            esdeger = 1 / ((1/ust_kol) + (1/alt_kol))
            print(f"-> Geriye kalan devrenin eşdeğer direnci: {esdeger:.2f} Ohm")
        else:
            print("\n❌ Bu köprü DENGEDE DEĞİL. Ortadaki dirençten akım geçiyor.")
            r4_ideal = (r2 * r3) / r1
            print(f"\n💡 MÜHENDİS TAVSİYESİ: Köprüyü dengeye getirmek için Sağ Alt Direnç (R4) {r4_ideal:.2f} Ohm olmalıdır.")
            if r4 < r4_ideal:
                fark = r4_ideal - r4
                print(f"-> Mevcut R4 direncinize {fark:.2f} Ohm'luk bir direnci SERİ bağlarsanız köprü dengeye gelir!")
            elif r4 > r4_ideal:
                r_ek = (r4 * r4_ideal) / (r4 - r4_ideal)
                print(f"-> Mevcut R4 direncinize {r_ek:.2f} Ohm'luk bir direnci PARALEL bağlarsanız köprü dengeye gelir!")

    elif ana_secim == '6':
        print("\n>>> MODÜL 6: SÜPERPOZİSYON HESAPLAYICI <<<")
        kaynak_sayisi_str = input("Devrede kaç adet bağımsız kaynak var? (Örn: 2) [Çıkmak için Enter]: ")
        if kaynak_sayisi_str == "": continue
        
        try:
            kaynak_sayisi = int(kaynak_sayisi_str)
            if kaynak_sayisi <= 0:
                print("Lütfen 0'dan büyük bir tam sayı girin.")
                continue
        except ValueError:
            print("❌ HATA: Lütfen tam sayı giriniz!")
            continue
        
        toplam_akim = 0
        toplam_gerilim = 0
        
        print("\nLütfen her bir kaynağın incelenen eleman üzerindeki etkisini girin.")
        for i in range(1, kaynak_sayisi + 1):
            akim = guvenli_sayi_al(f"Kaynak {i} Akımı (Ters yönlüyse eksi '-' girin): ")
            if akim is None: break
            gerilim = guvenli_sayi_al(f"Kaynak {i} Gerilimi (Ters kutupsa eksi '-' girin): ")
            if gerilim is None: break
            toplam_akim += akim
            toplam_gerilim += gerilim
            
        if akim is not None and gerilim is not None:
            print("\n" + "="*30)
            print(f"SÜPERPOZİSYON SONUCU (NET ETKİ):")
            print(f"Net Akım    : {toplam_akim:.3f} Amper")
            print(f"Net Gerilim : {toplam_gerilim:.3f} Volt")
            print("="*30)

    elif ana_secim == '7':
        print("\n>>> MODÜL 7: YILDIZ-ÜÇGEN (Y-Δ) DÖNÜŞÜMÜ <<<")
        print("1 - Üçgenden Yıldıza (Δ -> Y)")
        print("2 - Yıldızdan Üçgene (Y -> Δ)")
        secim_yd = input("Hangi dönüşümü yapmak istersiniz? (1/2) [Çıkmak için Enter]: ")
        if secim_yd == "": continue
        
        if secim_yd == '1':
            print("\nÜçgen (Delta) direnç değerlerini giriniz:")
            ra = guvenli_sayi_al("Ra (Ohm): ")
            if ra is None: continue
            rb = guvenli_sayi_al("Rb (Ohm): ")
            if rb is None: continue
            rc = guvenli_sayi_al("Rc (Ohm): ")
            if rc is None: continue
            
            toplam = ra + rb + rc
            if toplam == 0:
                print("Hata: Dirençlerin toplamı 0 olamaz.")
                continue
            r1 = (rb * rc) / toplam
            r2 = (ra * rc) / toplam
            r3 = (ra * rb) / toplam
            
            print("\n--- Yıldız (Y) Eşdeğerleri ---")
            print(f"R1 = {r1:.2f} Ohm\nR2 = {r2:.2f} Ohm\nR3 = {r3:.2f} Ohm")
            
        elif secim_yd == '2':
            print("\nYıldız (Y) direnç değerlerini giriniz:")
            r1 = guvenli_sayi_al("R1 (Ohm): ")
            if r1 is None: continue
            r2 = guvenli_sayi_al("R2 (Ohm): ")
            if r2 is None: continue
            r3 = guvenli_sayi_al("R3 (Ohm): ")
            if r3 is None: continue
            
            if r1 == 0 or r2 == 0 or r3 == 0:
                print("Hata: Dirençler 0 olamaz.")
                continue
            carpim_toplam = (r1*r2) + (r2*r3) + (r3*r1)
            ra = carpim_toplam / r1
            rb = carpim_toplam / r2
            rc = carpim_toplam / r3
            
            print("\n--- Üçgen (Δ) Eşdeğerleri ---")
            print(f"Ra = {ra:.2f} Ohm\nRb = {rb:.2f} Ohm\nRc = {rc:.2f} Ohm")
        else:
            print("Geçersiz seçim.")
            
    else:
        print("Hatalı giriş yaptınız. Lütfen 1'den 7'ye kadar bir sayı veya 'q' giriniz.")


        