from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import traceback

print("Testing pycaw audio initialization...\n")

try:
    print("Method 1: Using devices.Activate(IAudioEndpointVolume)")
    devices = AudioUtilities.GetSpeakers()
    print(f"  Devices: {devices}")
    print(f"  Device type: {type(devices)}")
    print(f"  Device attributes: {dir(devices)}")
    
    volume = devices.Activate(IAudioEndpointVolume)
    print(f"  Volume: {volume}")
    
    # Get volume range
    volRange = volume.GetVolumeRange()
    minVol = volRange[0]
    maxVol = volRange[1]
    
    print(f"  Volume Range: Min = {minVol} dB, Max = {maxVol} dB")
    print("  ✓ Method 1 SUCCESS!\n")
    
except Exception as e:
    print(f"  ✗ Method 1 FAILED: {e}\n")
    traceback.print_exc()
    print()

