from pygame import*
from tkinter import*


size = (700, 775)
window = display.set_mode(size)


#back = image.load('back.png')
#back = transform.scale(back, (size))



class GameSprite(sprite.Sprite):
    def __init__(self, weight, height, x, y, pic):
        sprite.Sprite.__init__(self)
        self.weight = weight
        self.height = height
        self.image = image.load(pic) 
        self.image = transform.scale(self.image, (self.weight, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
        
    
#facke = GameSprite(50, 50, 0, 0, '12.jpg')

first = GameSprite(700, 775, 0, 0, 'first.png')
back2 = GameSprite(1120, 1240, 0, 0, 'back.png')

in1 = GameSprite(50, 50, 250, 310, 'intwo.png')
in2 = GameSprite(50, 50, 790, 590, 'intwo.png')
in3 = GameSprite(50, 50, 135, 440, 'intwo.png')
in4 = GameSprite(50, 50, 510, 985, 'intwo.png')
in5 = GameSprite(50, 50, 200, 155, 'intwo.png')
in6 = GameSprite(50, 50, 865, 200, 'intwo.png')
in7 = GameSprite(50, 50, 170, 465, 'intwo.png')
in8 = GameSprite(50, 50, 625, 267, 'intwo.png')

ins = []
ins.append(in1)
ins.append(in2)
ins.append(in3)
ins.append(in4)
ins.append(in5)
ins.append(in6)
ins.append(in7)
ins.append(in8)


ph1 = GameSprite(700, 775, 0, 0, 'stupak.png')
ph2 = GameSprite(700, 775, 0, 0, 'danilov.png')
ph3 = GameSprite(700, 775, 0, 0, 'shish.png')
ph4 = GameSprite(700, 775, 0, 0, 'kikirev.png')
ph5 = GameSprite(700, 775, 0, 0, 'dynez.png')
ph6 = GameSprite(700, 1625, 0, 0, 'yrashevich.png')
ph7 = GameSprite(700, 1625, 0, 0, 'kozak.png')
ph8 = GameSprite(700, 1625, 0, 0, 'klimchuk.png')
    

ph = []
ph.append(ph1)
ph.append(ph2)
ph.append(ph3)
ph.append(ph4)
ph.append(ph5)
ph.append(ph6)
ph.append(ph7)
ph.append(ph8)


t = True
run = True
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        '''if e.type == KEYDOWN:
            if e.key == K_w and back2.rect.y != 0:
                back2.rect.y += 10
            if e.key == K_s and back2.rect.y != 700:
                back2.rect.y -= 10'''
        if e.type == MOUSEBUTTONDOWN:
            x, y = mouse.get_pos()
            for i in range(len(ins)):
                if ins[i].rect.collidepoint(x, y):
                    run2 = True
                    window2 = display.set_mode(size)
                    while run2:
                        for ev in event.get():
                            if ev.type == QUIT:
                                run2 = False
                            if ev.type == KEYDOWN:
                                if ev.key == K_s and (i == 5 or i == 6 or i == 7) and ph[i].rect.y > -850:
                                    ph[i].rect.y -= 50
                                if ev.key == K_w and (i == 5 or i == 6 or i == 7) and ph[i].rect.y < 0:
                                    ph[i].rect.y += 50

                        if i == 0:
                            display.set_caption('Ступак Фёдор Клементьевич')
                        if i == 1:
                            display.set_caption('Данилов Иван Петрович')
                        if i == 2:
                            display.set_caption('Шиш Николай Тимофеевич')
                        if i == 3:
                            display.set_caption('Кикирев Михаил Павлович')
                        if i == 4:
                            display.set_caption('Дунец Василий')
                        if i == 5:
                            display.set_caption('Юрашевич Яков Григорьевич')
                        if i == 6:
                            display.set_caption('Василий Иосифович Козак')
                        if i == 7:
                            display.set_caption('Климчук Федор Данилович')



                            '''if eve.type ==  MOUSEBUTTONDOWN and eve.button == 4:
                                    ph[i].rect.y +=10
                                if eve.type == MOUSEBUTTONDOWN and eve.button == 5:
                                    ph[i].rect.y -=10'''
                        

                        ph[i].draw()
                        
                        display.update()
                        time.delay(50)
                        
        if e.type == MOUSEBUTTONUP:
            x1, y1 = mouse.get_pos()
            x2 = x1 - x
            y2 = y1 - y
            if back2.rect.x + x2 < 1 and back2.rect.x + x2 > -420:
                back2.rect.x += x2
                for i in range(len(ins)):
                    ins[i].rect.x += x2
            if back2.rect.y + y2 < 1 and back2.rect.y + y2 > -460:
                back2.rect.y += y2
                for i in range(len(ins)):
                    ins[i].rect.y += y2

        #if e.type == KEYDOWN:
            #if e.key == K_SPACE:
    display.set_caption('Map')

    back2.draw()
    for i in range(len(ins)):
        ins[i].draw()

    #first.draw()



    display.update()
    time.delay(50) 
    '''facke.draw()
                pos = mouse.get_pos()
                facke.rect.x = pos[0]
                facke.rect.y = pos[1]
                
                if in1.rect.colliderect(facke.rect):
                    for i in range(15):
                        in1.image = transform.scale(in1.image, (in1.weight + i, in1.height + i))'''

                

    '''elif t == True:
            display.set_caption('Menu')

            #first.draw()
            display.update()
            time.delay(50)'''
