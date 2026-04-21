# Homebrewがインストールされている場合
# brew install portaudio

# Pythonライブラリのインストール
# pip install sounddevice soundfile numpy

import sounddevice as sd

def list_devices():
    print("=== オーディオデバイス一覧 ===")
    devices = sd.query_devices()
    for index, device in enumerate(devices):
        # 入力チャンネル（マイク）を持つデバイスのみを表示
        if device['max_input_channels'] > 0:
            print(f"[{index}] {device['name']} (入力チャンネル数: {device['max_input_channels']})")

if __name__ == "__main__":
    list_devices()