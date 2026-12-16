from pathlib import Path


class GameStats:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.score_file = Path(__file__).parent / "high_score.txt"
        self.reset_stats()
        self.game_active = False
        self.high_score = self._load_high_score()

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def _load_high_score(self):
        if self.score_file.exists():
            try:
                return int(self.score_file.read_text(encoding="utf-8").strip())
            except ValueError:
                return 0
        return 0

    def save_high_score(self):
        self.score_file.write_text(str(self.high_score), encoding="utf-8")
