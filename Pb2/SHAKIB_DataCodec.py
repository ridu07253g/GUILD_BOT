import os
import re
import base64
import zlib

# আপনার প্রজেক্টের সব ফাইলের লিস্ট
PROTECTED_FILES = [
    "NAHID_NovaCore.py",
    "NAHID_CipherByte.py",
    "NAHID_AetherLogin.py",
    "main.py",
    "NAHID_RemoveFriendSchema.py",
    "NAHID_ThunderSchema.py",
    "NAHID_CosmicCodec.py",
    "NAHID_HeaderForge.py",
    "NAHID_PulseEngine.py",
    "NAHID_HistoryPacket.py",
    "NAHID_DeviceGenerator.py",
    "NAHID_DeviceCount.py",
    "NAHID_FriendObject.py",
    "NAHID_WhisperPacket.py",
    "NAHID_FriendResult.py",
    "NAHID_JoinFlowManager.py",
    "NAHID_KyroTitle.py",
    "NAHID_LoginRequest.py",
    "NAHID_LoginResponse.py",
    "NAHID_PortSchema.py",
    "NAHID_RoomJoin.py",
    "NAHID_SquadJoinSchema.py",
    "NAHID_RequestSchema.py",
    "NAHID_QueueSchema.py",
    "NAHID_TeamMessage.py",
]

def process_file(filepath):
    if not os.path.exists(filepath):
        print(f"[-] File not found: {filepath}")
        return

    try:
        # ১. ফাইল রিড করা
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # ২. এনক্রিপ্টেড স্ট্রিং খোঁজা
        match = re.search(r"_b64\.b85decode\('([^']+)'\)", content)
        if not match:
            print(f"[-] No encrypted code found in {filepath}")
            return

        enc_str = match.group(1)

        # ৩. ডিক্রিপ্ট করা
        decrypted_bytes = zlib.decompress(base64.b85decode(enc_str))
        decrypted_code = decrypted_bytes.decode("utf-8")

        # ৪. ব্যাকআপ রাখা (নিরাপত্তার জন্য)
        with open(filepath + ".bak", "w", encoding="utf-8") as f:
            f.write(content)

        # ৫. পুরনো এনক্রিপ্টেড কোড ডিলিট করে নতুন ডিক্রিপ্টেড কোড পেস্ট করা
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(decrypted_code)

        print(f"[+] Successfully Decrypted & Replaced: {filepath}")

    except Exception as e:
        print(f"[!] Error processing {filepath}: {e}")

if __name__ == "__main__":
    print("Starting Auto-Decrypt Process...\n")
    for file in PROTECTED_FILES:
        process_file(file)
    
    print("\n✅ All files processed successfully!")
    print("Original files are backed up as '.bak' files if you need to revert.")