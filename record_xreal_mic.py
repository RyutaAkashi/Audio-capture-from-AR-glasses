import sounddevice as sd
import soundfile as sf
import numpy as np
import os
import re

# ===== 設定 =====
# XREALマイクのインデックス番号（例: XREALが [2] だった場合は 2 にする）
DEVICE_INDEX = 1

# 録音設定
DURATION = 5          # 録音する秒数
SAMPLE_RATE = 44100   # サンプリングレート
CHANNELS = 1          # モノラル
# ================

def get_safe_device_name(index):
    """デバイス名を取得し、ファイル名に使える形式にクリーニングする"""
    try:
        device_info = sd.query_devices(index, 'input')
        name = device_info['name']
        # ファイル名に使えない文字をアンダースコアに置換
        clean_name = re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '_')
        return clean_name
    except Exception:
        return "unknown_device"

def get_next_filename(directory, device_name):
    """重複しない連番付きのファイル名を生成する"""
    counter = 1
    while True:
        # 01, 02, 03... という形式の連番を作成
        filename = f"{device_name}_{counter:02d}.wav"
        filepath = os.path.join(directory, filename)
        if not os.path.exists(filepath):
            return filepath
        counter += 1

def record_audio():
    # 1. スクリプトの場所を基準に保存先フォルダを作成
    # カレントディレクトリではなく、このファイルがある場所を取得
    script_dir = os.path.dirname(os.path.abspath(__file__))
    save_dir = os.path.join(script_dir, "recordings")
    
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
        print(f"フォルダを作成しました: {save_dir}")

    # 2. デバイス名の取得とファイル名の決定
    device_name = get_safe_device_name(DEVICE_INDEX)
    output_filepath = get_next_filename(save_dir, device_name)

    print(f"使用デバイス: {device_name} (ID: {DEVICE_INDEX})")
    print(f"録音を開始します... ({DURATION}秒間)")
    
    try:
        # 3. 録音の実行
        recording = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            device=DEVICE_INDEX,
            dtype=np.float32
        )
        
        sd.wait()
        print("録音が完了しました。")
        
        # 4. 保存
        sf.write(output_filepath, recording, SAMPLE_RATE)
        print(f"保存完了: {output_filepath}")
        
    except Exception as e:
        print(f"エラーが発生しました: {e}")

if __name__ == "__main__":
    record_audio()