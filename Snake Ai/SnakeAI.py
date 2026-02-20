import pygame
import sys
from population import Population, evolution
from EvolutionGraph import EvolutionGraph
import population

# -----------------------
# CONSTANTS
# -----------------------

WIDTH = 1200
HEIGHT = 700
SIZE = 20
FPS = 25

POPULATION_SIZE = 500

# -----------------------
# MAIN GAME
# -----------------------

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake AI - Genetic Algorithm")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("agencyfb", 28)
    small_font = pygame.font.SysFont("agencyfb", 20)

    pop = Population(POPULATION_SIZE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Press 'G' to show evolution graph
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g and len(evolution) > 0:
                    EvolutionGraph(evolution)
                # Press 'R' to toggle replay mode
                elif event.key == pygame.K_r:
                    population.replay_best = not population.replay_best

        # Fill background
        screen.fill((0, 0, 0))

        # Draw divider and play area
        pygame.draw.line(screen, (255, 255, 255), (400, 0), (400, HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255),
                         (400 + SIZE, SIZE, WIDTH - 400 - 40, 600), 1)

        # Check if generation is done
        if pop.done():
            pop.calculate_fitness()
            pop.natural_selection()

        # Update population
        pop.update()
        pop.show(screen)

        # Display stats
        gen_text = font.render(f"GEN : {pop.gen}", True, (150, 150, 150))
        screen.blit(gen_text, (420, 50))

        high_text = font.render(f"HIGH SCORE : {pop.best_snake_score}", True, (150, 150, 150))
        screen.blit(high_text, (420, 90))

        fit_text = font.render(f"BEST FITNESS : {int(pop.best_fitness)}", True, (150, 150, 150))
        screen.blit(fit_text, (420, 130))

        score_text = font.render(f"CURRENT SCORE : {pop.best_snake.score}", True, (150, 150, 150))
        screen.blit(score_text, (420, 170))

        alive_text = font.render(f"ALIVE : {sum(1 for s in pop.snakes if not s.dead)}", True, (150, 150, 150))
        screen.blit(alive_text, (420, 210))

        # Mode indicator
        mode = "REPLAY BEST" if population.replay_best else "ALL SNAKES"
        mode_text = font.render(f"MODE : {mode}", True, (150, 150, 150))
        screen.blit(mode_text, (420, 250))

        # Controls
        info_text = small_font.render("Press 'G' to show graph", True, (100, 100, 100))
        screen.blit(info_text, (420, 300))
        
        toggle_text = small_font.render("Press 'R' to toggle view mode", True, (100, 100, 100))
        screen.blit(toggle_text, (420, 325))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()

