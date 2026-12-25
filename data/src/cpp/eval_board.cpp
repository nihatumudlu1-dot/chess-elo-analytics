#include <iostream>
#include <string>
#include <unordered_map>

int evaluateBoard(const std::string& fenBoard) {
    std::unordered_map<char, int> values = {
        {'P', 1}, {'N', 3}, {'B', 3}, {'R', 5}, {'Q', 9}, {'K', 0},
        {'p', -1}, {'n', -3}, {'b', -3}, {'r', -5}, {'q', -9}, {'k', 0}
    };

    int score = 0;
    for (char c : fenBoard) {
        if (values.count(c)) {
            score += values[c];
        }
    }
    return score;
}

int main() {
    std::string fen = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR";
    int balance = evaluateBoard(fen);
    std::cout << "Material balance (White - Black): " << balance << std::endl;
    return 0;
}
