class TennisGame:
    SCORE_NAMES = {
        0: "Love",
        1: "Fifteen",
        2: "Thirty",
        3: "Forty",
    }
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        score = ""
        current_score = 0

        if self.player1_score == self.player2_score:
            if self.player1_score == 0:
                score = "Love-All"
            elif self.player1_score == 1:
                score = "Fifteen-All"
            elif self.player1_score == 2:
                score = "Thirty-All"
            else:
                score = "Deuce"
        elif self.player1_score >= 4 or self.player2_score >= 4:
            point_differenceus_result = self.player1_score - self. player2_score

            if point_differenceus_result == 1:
                score = "Advantage player1"
            elif point_differenceus_result == -1:
                score = "Advantage player2"
            elif point_differenceus_result >= 2:
                score = "Win for player1"
            else:
                score = "Win for player2"
        else:
            for i in range(1, 3):
                if i == 1:
                    current_score = self.player1_score
                else:
                    score = score + "-"
                    current_score = self.player2_score

                if current_score == 0:
                    score = score + "Love"
                elif current_score == 1:
                    score = score + "Fifteen"
                elif current_score == 2:
                    score = score + "Thirty"
                elif current_score == 3:
                    score = score + "Forty"

        return score
