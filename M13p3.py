#M13p3.py   Nick   11/29

def loadBattingAverages(fileName):
    playerAverages = {}
    with open(fileName, "r") as dataFile:
        for lineText in dataFile:
            cleanLine = lineText.strip()
            if cleanLine != "":
                lastName, avgText = cleanLine.split(",")
                playerAverages[lastName.strip()] = float(avgText.strip())
    return playerAverages


def printBattingAverages(playerAverages):
    print(f"{'Player Name':<15} {'Batting Avg':>12}")
    print("-" * 28)
    for lastName, battingAvg in playerAverages.items():
        print(f"{lastName:<15} {battingAvg:>12.3f}")


def main():
    fileName = "ZBattingAverages.txt"
    playerAverages = loadBattingAverages(fileName)
    printBattingAverages(playerAverages)


main()
