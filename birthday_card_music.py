import pygame, time
pygame.init()
pygame.mixer.init()
WIDTH = 500
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
birthday_song = pygame.mixer.Sound("Pro_Game_Dev/birthday_card_animation/birthdaymusic.mp3")

# Cake
pygame.display.set_caption("Birthday Card") 
image = pygame.image.load("Pro_Game_Dev/birthday_card_animation/cake.jpg")
image = pygame.transform.scale(image,(WIDTH,HEIGHT))

run = True

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
    font = pygame.font.SysFont("sans serif", 40,)
    text = font.render("Happy Birthday!!", True, "red")
    screen.blit(image,(0,0))
    screen.blit(text,(150,50))
    birthday_song.play()
    pygame.display.update()
    time.sleep(3)

    # Balloons
    image1 = pygame.image.load("Pro_Game_Dev/birthday_card_animation/balloons.jpg")
    image1 = pygame.transform.scale(image1,(WIDTH,HEIGHT))
    text = font.render("Hope you have", True, "green")
    text1 = font.render(" a great day!", True, "green")
    screen.blit(image1,(0,0))
    screen.blit(text,(150,200))
    screen.blit(text1,(150,240))
    
    pygame.display.update()
    time.sleep(3)

    # Gift Box
    image2 = pygame.image.load("Pro_Game_Dev/birthday_card_animation/gift_box.jpg")
    image2 = pygame.transform.scale(image2,(WIDTH,HEIGHT))
    text = font.render("Full of joy!!", True, "blue")
    screen.blit(image2,(0,0))
    screen.blit(text,(150,200))

    pygame.display.update()
    time.sleep(3)

