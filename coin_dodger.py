import pygame
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Dodger")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

def reset_game():     
    player = pygame.Rect(375, 520, 50, 50)
    return player, [], [], 0, 3

player, enemies, coins, score, lives = reset_game()
speed = 7
spawn_timer = 0
game_over = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            player, enemies, coins, score, lives = reset_game()
            game_over = False
            
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= speed
        if keys[pygame.K_RIGHT]:
            player.x += speed
        if keys[pygame.K_UP]:
            player.y -= speed
        if keys[pygame.K_DOWN]:
            player.y += speed
        player.clamp_ip(screen.get_rect())
        
        spawn_timer += 1
        if spawn_timer >= 30:
            spawn_timer = 0
            x = random.randint(0, WIDTH - 40)
            if random.random() < 0.7:
                enemies.append(pygame.Rect(x, -40, 40, 40))
            else:
                coins.append(pygame.Rect(x, -30, 30, 30))
                
        fall_speed = 4 + score // 50
        
        for enemy in enemies[:]:
            enemy.y += fall_speed
            if enemy.colliderect(player):
                enemies.remove(enemy)
                lives -= 1
                if lives <= 0:
                    game_over = True
            elif enemy.y > HEIGHT:
                enemies.remove(enemy)
                
        for coin in coins[:]:
            coin.y += 4
            if coin.colliderect(player):
                coins.remove(coin)
                score += 10
            elif coin.y > HEIGHT:
                coins.remove(coin)
                
    screen.fill((20, 20, 30))
    pygame.draw.rect(screen, (0, 200, 100), player)
    for enemy in enemies:
        pygame.draw.rect(screen, (220, 50, 50), enemy)
    for coin in coins:
        pygame.draw.rect(screen, (255, 215, 0), coin)
        
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    screen.blit(font.render(f"Lives: {lives}", True, (255, 255, 255)), (10, 45))
    
    if game_over:
        screen.blit(big_font.render("GAME OVER", True, (255, 255, 255)), (260, 240))
        screen.blit(font.render("Press R to restart", True, (200, 200, 200)), (300, 329))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
