import sounddevice as sd
import numpy as np
import threading
import time

class AudioDetector:
    def __init__(self, threshold=0.002, hold_time=2):
        self.threshold = threshold
        self.hold_time = hold_time
        self.talking = False
        self.last_detected = 0
        self.running = True

        self.thread = threading.Thread(target=self.listen)
        self.thread.daemon = True
        self.thread.start()

    def listen(self):
        while self.running:
            try:
                recording = sd.rec(int(0.5 * 44100), samplerate=44100, channels=1)
                sd.wait()

                volume = np.mean(np.abs(recording))

                if volume > self.threshold:
                    self.last_detected = time.time()
                    self.talking = True
                else:
                    if time.time() - self.last_detected < self.hold_time:
                        self.talking = True
                    else:
                        self.talking = False

            except:
                self.talking = False

    def is_talking(self):
        return self.talking

    def stop(self):
        self.running = False