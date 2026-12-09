#include <iostream>
#include <fstream>
#include <string>
#include <map>
#include <vector>

struct Command {
    std::string name;
    std::string response;
    bool restricted;
};

class ZeltixConsole {
private:
    std::string prompt = "zeltix> ";
    std::map<std::string, Command> commands;
    std::vector<std::string> history;

    std::string trim(const std::string& s) {
        size_t first = s.find_first_not_of(" \t\r\n\"");
        if (first == std::string::npos) return "";
        size_t last = s.find_last_not_of(" \t\r\n\",");
        return s.substr(first, (last - first + 1));
    }

public:
    void loadConfig(const std::string& filename) {
        std::ifstream file(filename);
        std::string line, curName, curResp;
        bool curRest = false;
        while (std::getline(file, line)) {
            if (line.find("\"prompt\":") != std::string::npos)
                prompt = trim(line.substr(line.find(":") + 1)) + " ";
            else if (line.find("\"name\":") != std::string::npos)
                curName = trim(line.substr(line.find(":") + 1));
            else if (line.find("\"response\":") != std::string::npos)
                curResp = trim(line.substr(line.find(":") + 1));
            else if (line.find("\"restricted\":") != std::string::npos)
                curRest = (line.find("true") != std::string::npos);
            else if (line.find("}") != std::string::npos && !curName.empty()) {
                commands[curName] = {curName, curResp, curRest};
                curName.clear();
            }
        }
    }

    void run() {
        std::string input;
        while (true) {
            std::cout << prompt;
            if (!std::getline(std::cin, input) || input == "exit") break;
            if (input.empty()) continue;
            history.push_back(input);
            if (input == "history") {
                for (size_t i = 0; i < history.size(); ++i)
                    std::cout << i + 1 << ": " << history[i] << "\n";
            } else if (commands.count(input)) {
                std::cout << commands[input].response << "\n";
            } else {
                std::cout << "Unknown command: " << input << "\n";
            }
        }
    }
};

int main() {
    ZeltixConsole console;
    console.loadConfig("zeltix_console.json");
    console.run();
    return 0;
}
