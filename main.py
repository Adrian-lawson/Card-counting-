import pygame
from extra import Button, SCREEN_WIDTH, SCREEN_HEIGHT
from strategy import play_suggestion

SUITS = ["Spades", "Hearts", "Diamonds", "Clubs"]
NUMBERS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
WHO = ["Player", "Dealer", "Other"]

NUM_DECKS = 6


def hi_lo_value(number):
    if number in ["2", "3", "4", "5", "6"]:
        return 1
    elif number in ["7", "8", "9"]:
        return 0
    else:
        return -1

def bet_suggestion(true_count, cards_seen):
    if cards_seen < 10:
        return "Not enough cards"
    if true_count < 0:
        return "Bet minimum"
    elif true_count <= 1:
        return "Bet 1 unit"
    elif true_count <= 2:
        return "Bet 2 units"
    elif true_count <= 3:
        return "Bet 4 units"
    elif true_count <= 4:
        return "Bet 6 units"
    else:
        return "Bet maximum"
    
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Card Counting")

        self.font_color = (0, 0, 0)
        self.title_font = pygame.font.Font(None, 45)
        self.label_font = pygame.font.Font(None, 30)
        self.title = self.title_font.render("Card Counting", True, self.font_color)
        self.suit_text = self.label_font.render("Suit:", True, self.font_color)
        self.number_text = self.label_font.render("Number:", True, self.font_color)
        self.entered_text = self.label_font.render("Entered:", True, self.font_color)
        self.past_hands_text = self.label_font.render("Past Hands:", True, self.font_color)
        self.who_text = self.label_font.render("Who:", True, self.font_color)
        self.Hilo_text = self.label_font.render("Hi-Lo Count:", True, self.font_color)
        self.play_text = self.label_font.render("Play:", True, self.font_color)
        self.Bet_text = self.label_font.render("Bet suggestion", True, self.font_color)

        self.card = pygame.image.load("card.jpg").convert_alpha()
        self.card = pygame.transform.scale(self.card, (50, 50))

        self.selected_suit = None
        self.selected_number = None
        self.selected_who = None
        self.entered = []
        self.round_cards = []   

        self.running_count = 0
        self.cards_seen = 0

        self.suit_buttons = self.make_suit_buttons()
        self.number_buttons = self.make_number_buttons()
        self.who_buttons = self.make_who_buttons()
        self.button_enter = Button((63, 550), "Enter", callback=self.enter_choice)
        self.button_new_round = Button((170, 550), "New Round", callback=self.new_round)
        self.button_restart = Button((285, 550), "Restart", callback=self.restart_game)
        self.buttons = (self.suit_buttons + self.number_buttons + self.who_buttons
                        + [self.button_enter, self.button_new_round, self.button_restart])

        self.clock = pygame.time.Clock()
        self.running = True

        self.panel = pygame.Surface((270, 290), pygame.SRCALPHA)
        pygame.draw.rect(self.panel, (255, 255, 255, 0), self.panel.get_rect(), border_radius=15)
        pygame.draw.rect(self.panel, (0, 0, 0, 200), self.panel.get_rect(), width=3, border_radius=15)

        self.Hilo_panel = pygame.Surface((210, 290), pygame.SRCALPHA)
        pygame.draw.rect(self.Hilo_panel, (255, 255, 255, 0), self.Hilo_panel.get_rect(), border_radius=15)
        pygame.draw.rect(self.Hilo_panel, (0, 0, 0, 200), self.Hilo_panel.get_rect(), width=3, border_radius=15)

        self.Bet_panel = pygame.Surface((210, 150), pygame.SRCALPHA)
        pygame.draw.rect(self.Bet_panel, (255, 255, 255, 0), self.Bet_panel.get_rect(), border_radius=15)
        pygame.draw.rect(self.Bet_panel, (0, 0, 0, 200), self.Bet_panel.get_rect(), width=3, border_radius=15)

        self.play_panel = pygame.Surface((210, 150), pygame.SRCALPHA)
        pygame.draw.rect(self.play_panel, (255, 255, 255, 0), self.play_panel.get_rect(), border_radius=15)
        pygame.draw.rect(self.play_panel, (0, 0, 0, 200), self.play_panel.get_rect(), width=3, border_radius=15)

    def make_suit_buttons(self):
        buttons = []
        for i, suit in enumerate(SUITS):
            pos = (200, 140 + i * 40)
            buttons.append(Button(pos, suit, callback=lambda s=suit: self.pick_suit(s)))
        return buttons

    def make_number_buttons(self):
        buttons = []
        for i, number in enumerate(NUMBERS):
            col, row = divmod(i, 7)           
            pos = (45 + col * 55, 140 + row * 40)
            buttons.append(Button(pos, number, callback=lambda n=number: self.pick_number(n)))
        return buttons

    def make_who_buttons(self):
        buttons = []
        for i, who in enumerate(WHO):
            pos = (70 + i * 90, 460)
            buttons.append(Button(pos, who, callback=lambda w=who: self.pick_who(w)))
        return buttons

    def pick_suit(self, suit):
        self.selected_suit = suit

    def pick_number(self, number):
        self.selected_number = number

    def pick_who(self, who):
        self.selected_who = who

    def get_decks_remaining(self):
        remaining = NUM_DECKS - (self.cards_seen / 52)
        return max(remaining, 0)

    def get_true_count(self):
        decks = self.get_decks_remaining()
        if decks > 0:
            return self.running_count / decks
        return 0

    def enter_choice(self):
        if self.selected_suit and self.selected_number and self.selected_who:
            self.entered.append((self.selected_number, self.selected_suit, self.selected_who))
            self.round_cards.append((self.selected_number, self.selected_suit, self.selected_who))
            self.running_count += hi_lo_value(self.selected_number)
            self.cards_seen += 1
            self.selected_suit = None
            self.selected_number = None
            self.selected_who = None

    def new_round(self):
        self.round_cards.clear()
        self.selected_suit = None
        self.selected_number = None
        self.selected_who = None

    def restart_game(self):
        self.entered.clear()
        self.new_round()
        self.running_count = 0
        self.cards_seen = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            for button in self.buttons:
                button.handle_event(event)

    def update(self):
        for button in self.buttons:
            button.update()

    def draw(self):
        self.screen.fill((144, 238, 144))

        self.screen.blit(self.title, (SCREEN_WIDTH // 2 - self.title.get_width() // 2, 30))
        self.screen.blit(self.number_text, (33, 100))
        self.screen.blit(self.suit_text, (170, 100))
        self.screen.blit(self.past_hands_text, (360, 100))
        self.screen.blit(self.who_text, (133, 415))
        self.screen.blit(self.Hilo_text, (615, 100))
        self.screen.blit(self.play_text, (365, 415))
        self.screen.blit(self.Bet_text, (605, 415))

        self.screen.blit(self.card, (((SCREEN_WIDTH // 2 - self.title.get_width()) // 2) + 140, 20))
        self.screen.blit(self.card, (((SCREEN_WIDTH // 2 - self.title.get_width()) // 2) + 430, 20))

        for button in self.buttons:
            button.render(self.screen)

        chosen = f"Selected: {self.selected_number or '?'} of {self.selected_suit or '?'} ({self.selected_who or '?'})"
        self.screen.blit(self.label_font.render(chosen, True, self.font_color), (30, 500))

        self.screen.blit(self.panel, (280, 90))
        self.screen.blit(self.Hilo_panel, (570, 90))
        self.screen.blit(self.Bet_panel, (570, 400))
        self.screen.blit(self.play_panel, (340, 400))

        for i, (number, suit, who) in enumerate(self.entered[-7:]):
            line = self.label_font.render(f"{number} of {suit} ({who})", True, self.font_color)
            self.screen.blit(line, (300, 150 + i * 30))

        stats = [
            f"Running Count: {self.running_count}",
            f"True count: {self.get_true_count():.2f}",
            f"Cards seen: {self.cards_seen}",
            f"Decks left: {self.get_decks_remaining():.2f}"
        ]

        for i, text in enumerate(stats):
            line = self.label_font.render(text, True, self.font_color)
            self.screen.blit(line, (580, 150 + i * 60))

        bet_suggestion_text = bet_suggestion(self.get_true_count(), self.cards_seen)
        self.screen.blit(self.label_font.render(bet_suggestion_text, True, self.font_color,), (580, 460))

        player_cards = [n for n, s, w in self.round_cards if w == "Player"]
        dealer_cards = [n for n, s, w in self.round_cards if w == "Dealer"]
        play = play_suggestion(player_cards, dealer_cards[0] if dealer_cards else None, NUM_DECKS)
        self.screen.blit(self.label_font.render(play, True, self.font_color), (355, 460))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()