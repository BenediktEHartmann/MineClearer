import record.screenRecorder as screenRecorder

def main():
    recorder = screenRecorder.ScreenRecorder()
    img = recorder.recordGame(dispImg = True)


if __name__ == '__main__':
    main()