import record.screenRecorder as screenRecorder

def main():
    difficulty = {1: "Einfach", 2: "Mittel", 3: "Schwierig"}
    recorder = screenRecorder.ScreenRecorder()
    img = recorder.recordGame(dispImg = True, difficulty = difficulty.get(1))

if __name__ == '__main__':
    main()