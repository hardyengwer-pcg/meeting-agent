import sounddevice as sd
import numpy as np
import queue
import threading
from config import SAMPLE_RATE, CHANNELS, CHUNK_SIZE

class AudioHandler:
    def __init__(self):
        self.input_queue = queue.Queue()
        self.output_queue = queue.Queue()
        self.output_buffer = bytearray()
        self.stop_event = threading.Event()

    def input_callback(self, indata, frames, time, status):
        if status:
            print(status)
        # Convert to int16 for the API
        self.input_queue.put(indata.copy())

    def output_callback(self, outdata, frames, time, status):
        if status:
            print(status)
        
        # Load any new data into the buffer
        while True:
            try:
                data = self.output_queue.get_nowait()
                # Ensure it's flattened bytes
                if isinstance(data, np.ndarray):
                    data = data.tobytes()
                self.output_buffer.extend(data)
            except queue.Empty:
                break

        requested_bytes = frames * CHANNELS * 2  # 2 bytes for int16
        
        if len(self.output_buffer) >= requested_bytes:
            # We have enough data
            chunk = self.output_buffer[:requested_bytes]
            del self.output_buffer[:requested_bytes]
            outdata[:] = np.frombuffer(chunk, dtype='int16').reshape(-1, CHANNELS)
        else:
            # Not enough data, pad with silence
            if len(self.output_buffer) > 0:
                chunk = self.output_buffer + bytearray(requested_bytes - len(self.output_buffer))
                outdata[:] = np.frombuffer(chunk, dtype='int16').reshape(-1, CHANNELS)
                self.output_buffer.clear()
            else:
                outdata.fill(0)

    def start(self):
        self.input_stream = sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            callback=self.input_callback,
            blocksize=CHUNK_SIZE,
            dtype='int16'
        )
        self.output_stream = sd.OutputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            callback=self.output_callback,
            blocksize=CHUNK_SIZE,
            dtype='int16'
        )
        self.input_stream.start()
        self.output_stream.start()

    def stop(self):
        self.stop_event.set()
        self.input_stream.stop()
        self.output_stream.stop()
        self.input_stream.close()
        self.output_stream.close()

    def get_input(self):
        try:
            return self.input_queue.get(timeout=0.1)
        except queue.Empty:
            return None

    def put_output(self, data):
        # Expects bytes or numpy array
        if isinstance(data, np.ndarray):
            data = data.tobytes()
        self.output_queue.put(data)
