import pygame

pygame.init()

genislik_yukseklik = (700,500)
pencere = pygame.display.set_mode(genislik_yukseklik)

kutu_x = 325
kutu_y = 225
kutu_koordinat = pygame.Rect(kutu_x, kutu_y, 50, 50)

font_listesi = pygame.font.get_fonts()
for font in font_listesi:
    print(font)
font_ismi = pygame.font.SysFont('arial', 32)
font_buyuk = pygame.font.SysFont('arial', 64)

can = 100
can_artisi = 15
kose_sayaci = 0
HIZ = 5
FPS = 60
saat = pygame.time.Clock()

son_kose = ""

oyun_bitti = False
bitti_ekrani_zamani = 0

durum = True
while durum:
    su_an = pygame.time.get_ticks()

    for olay in pygame.event.get():
        if olay.type == pygame.QUIT:
            durum = False

        if oyun_bitti and olay.type == pygame.KEYDOWN:
            if olay.key == pygame.K_r and (su_an - bitti_ekrani_zamani > 2000):
                can = 100
                kose_sayaci = 0
                kutu_koordinat.x, kutu_koordinat.y = 325, 225
                oyun_bitti = False

        if olay.type==pygame.KEYDOWN:
            if olay.key==pygame.K_LEFT:
                kutu_koordinat.x -= HIZ
            elif olay.key==pygame.K_UP:
                kutu_koordinat.y -= HIZ
            elif olay.key==pygame.K_RIGHT:
                kutu_koordinat.x += HIZ
            elif olay.key==pygame.K_DOWN:
                kutu_koordinat.y += HIZ
    tuslar = pygame.key.get_pressed()
    if tuslar[pygame.K_LEFT]: kutu_koordinat.x -= HIZ
    if tuslar[pygame.K_RIGHT]: kutu_koordinat.x += HIZ
    if tuslar[pygame.K_UP]: kutu_koordinat.y -= HIZ
    if tuslar[pygame.K_DOWN]: kutu_koordinat.y += HIZ

    if kutu_koordinat.left < 0: kutu_koordinat.left = 0
    if kutu_koordinat.right > 700: kutu_koordinat.right = 700
    if kutu_koordinat.top < 0: kutu_koordinat.top = 0
    if kutu_koordinat.bottom > 500: kutu_koordinat.bottom = 500

    sol = (kutu_koordinat.left <= 0)
    sag = (kutu_koordinat.right >= 700)
    ust = (kutu_koordinat.top <= 0)
    alt = (kutu_koordinat.bottom >= 500)

    kosede_mi = (sol and ust) or (sag and ust) or (sol and alt) or (sag and alt)

    if (sol or sag or ust or alt):
        if kosede_mi:
            can = min(100, can + 15)
            kose_sayaci += 1
            kutu_koordinat.x, kutu_koordinat.y = 325, 225
        else:
            can -= 2
            if can <= 0:
                oyun_bitti = True
                bitti_ekrani_zamani = su_an
    su_anki_kose = ""
    if sol and ust: su_anki_kose = "sol_ust"
    elif sag and ust: su_anki_kose = "sag_ust"
    elif sol and alt: su_anki_kose = "sol_alt"
    elif sag and alt: su_anki_kose = "sag_alt"

    if su_anki_kose != "": 
        if su_anki_kose != son_kose:
            can = min(100, can + 15) 
            kose_sayaci += 1
            son_kose = su_anki_kose 
            kutu_koordinat.x, kutu_koordinat.y = 325, 225 
        else:
            can -= 30
            kutu_koordinat.x, kutu_koordinat.y = 325, 225 

    pencere.fill((0,0,0))

    if not oyun_bitti:
        pygame.draw.rect(pencere, (255,0,0), kutu_koordinat)
        pygame.draw.rect(pencere, (100, 0, 0), (250, 460, 200, 20))
        pygame.draw.rect(pencere, (0, 255, 0), (250, 460, int(can * 2), 20))
        if can < 30:
            pygame.draw.rect(pencere, (0, 0, 255), (250, 460, int(can * 2), 20))
        
        
        skor_yazisi = font_ismi.render(f"Score: {kose_sayaci}", True, (255, 255, 255))
        pencere.blit(skor_yazisi, (10, 10))

    else:
        over_metni = font_buyuk.render("GAME OVER", True, (255, 0, 0))
        skor_metni = font_ismi.render(f"Total Score: {kose_sayaci}", True, (255, 255, 255))
        pencere.blit(over_metni, (200, 180))
        pencere.blit(skor_metni, (260, 260))

        if su_an - bitti_ekrani_zamani > 2000:
            devam_metni = font_ismi.render("Press 'R' to Restart", True, (0, 255, 0))
            pencere.blit(devam_metni, (180, 320))
    if son_kose == "sol_ust":
        pygame.draw.circle(pencere, (0, 0, 255), (20, 20), 10) 
    elif son_kose == "sag_ust":
        pygame.draw.circle(pencere, (0, 0, 255), (680, 20), 10)
    elif son_kose == "sol_alt":
        pygame.draw.circle(pencere, (0, 0, 255), (20, 480), 10)
    elif son_kose == "sag_alt":
        pygame.draw.circle(pencere, (0, 0, 255), (680, 480), 10 ) 

    saat.tick(FPS)

    pygame.display.flip() 

    

pygame.quit()



        

