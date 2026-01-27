"""
Main entry point for the Python Scrcpy Client package
"""
from BJT_AUTO import Client


def main():
    print("Python Scrcpy Client - Control your Android device")
    
    # Initialize the client
    client = Client()
    
    try:
        if client.is_device_connected():
            print("✓ Android device is connected")
            
            # Get screen dimensions
            width, height = client.get_screen_size()
            print(f"✓ Screen resolution: {width}x{height}")
            
            # Show example interactions (commented out to prevent actual execution)
            # client.tap(100, 100)  # Tap at coordinates
            # client.swipe(100, 500, 100, 100)  # Swipe from bottom to top
            # client.text("Hello from Python Scrcpy Client!")
            # client.key_event("KEYCODE_POWER")  # Press power button
            
        else:
            print("✗ No device connected. Please connect an Android device via USB and enable ADB.")
    
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()