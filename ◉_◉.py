import pygame
pygame.init()
white = (255, 255, 255)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((1000, 900))
pygame.display.set_caption("◉_◉")
try:
    pygameimage = pygame.image.load("pingu.jpg")
except pygame.error:
    print("Error: 'pingu.jpg' not found.")
    pygameimage = pygame.Surface((50, 50))
    pygameimage.fill(white)

while True: 
	screen.fill(white)  
	screen.blit(pygameimage, (150, 100))  # Draw image at position (150, 100)

	for event in pygame.event.get():  
		if event.type == pygame.QUIT:  
			pygame.quit()   
			quit()  
	pygame.display.flip()
	clock.tick(30)
