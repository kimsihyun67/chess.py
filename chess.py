import pygame
pygame.font.init()
screen = pygame.display.set_mode([640, 640])
boardcolor = [(210, 174, 121), (112, 72, 37)]
piececolor = [(255, 255,255), (0, 0, 0)]
selectedpiececolor = [(120, 120, 120), (60, 60, 60)]
def checkpos(x, y):
    return (x // 80, y // 80)

board = []

board.append([('rook', 1), ('knight', 1), ('bishop', 1), ('king', 1), ('queen', 1), ('bishop', 1), ('knight', 1), ('rook', 1)]) #흑
board.append([('pawn', 1) for i in range(8)])
for i in range(4):
    board.append([False for i in range(8)])
board.append([('pawn', 0) for i in range(8)])
board.append([('rook', 0), ('knight', 0), ('bishop', 0), ('king', 0), ('queen', 0), ('bishop', 0), ('knight', 0), ('rook', 0)]) #백

pieces = {
    "king": "♚",
    "queen": "♛",
    "rook": "♜",
    "bishop": "♝",
    "knight": "♞",
    "pawn": "♟"
}

font_piece = pygame.font.SysFont("Segoe UI Symbol, malgungothic, applegothic, nanumgothic", 60)
font_piece_big = pygame.font.SysFont("Segoe UI Symbol, malgungothic, applegothic, nanumgothic", 80)
font_text = pygame.font.SysFont("malgungothic, applegothic, nanumgothic", 60)

a_mouseover, b_mouseover = None, None
running = True
first = True
focus = (-10, -10)
gamestate = False

while running:
    # event
    for event in pygame.event.get():
        # print(event)
        if event.type == 256:
            break
        elif event.type == 1026:
            # print(event.pos)
            pos = checkpos(event.pos[0], event.pos[1])
            
            print(pos)
            if board[pos[1]][pos[0]]:
                focus = (pos[0], pos[1])

            # if board[focus[1]][focus[0]][0] == 'pawn':
            #     if board[focus[1]][focus[0]][1] == 0: #백
            #         if focus[1] == 6: #처음
                        
            #     else:

                
            break
        elif event.type == 1024:
            a, b = checkpos(event.pos[0], event.pos[1])
            if board[b][a] != False:
                a_mouseover, b_mouseover = a, b
            else:
                a_mouseover, b_mouseover = None, None


            
        
    # render
    screen.fill((0, 0, 0))


    for i in range(8):
        for j in range(8):
             pygame.draw.rect(screen, boardcolor[(i+j)%2], (80*i, 80*j, 80, 80))
    # print(focus)
    for i in range(8):
        for j in range(8):
            if board[i][j]:
                if (i == focus[1] and j == focus[0]):
                    text_surface = font_piece_big.render(pieces[board[i][j][0]], True, selectedpiececolor[board[i][j][1]])
                    screen.blit(text_surface, (80*j+0, 80*i-15))
                    gamestate = 'seleted'
                elif (i == b_mouseover and j == a_mouseover) :
                    text_surface = font_piece_big.render(pieces[board[i][j][0]], True, piececolor[board[i][j][1]])
                    screen.blit(text_surface, (80*j+0, 80*i-15))
                else:
                    text_surface = font_piece.render(pieces[board[i][j][0]], True, piececolor[board[i][j][1]])
                    screen.blit(text_surface, (80*j+10, 80*i))


    if focus != (-10, -10):
        if board[focus[1]][focus[0]][0] == 'pawn':
            if board[focus[1]][focus[0]][1] == 0:
                if focus[1] == 6:
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]-40), 12)
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]-120), 12)
                else:
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]-40), 12)
            else:
                if focus[1] == 1:
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]+120), 12)
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]+200), 12)
                else:
                    pygame.draw.circle(screen, (40, 40, 40), (80*focus[0]+40, 80*focus[1]+120), 12)


    if event.type == 256:
            break


    
    pygame.display.flip()