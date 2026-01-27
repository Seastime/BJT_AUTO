# Python Scrcpy Client

A Python wrapper for Scrcpy (Screen Copy), which allows you to display and control your Android device via USB or Wi-Fi.

## Overview

This package provides a Python interface to interact with Android devices using ADB (Android Debug Bridge) commands. It allows you to:
- Mirror your Android screen to your computer
- Control your Android device by simulating taps, swipes, and text input
- Execute ADB commands programmatically
- Retrieve device information

## Prerequisites

- Android device with developer options enabled and USB debugging turned on
- ADB (Android Debug Bridge) installed and accessible from command line
- Scrcpy installed on your system
- Python 3.6+

## Installation

First, install the required dependencies:

```bash
pip install scrcpy-client
```

Or clone this repository and install manually:

```bash
git clone <repository-url>
cd <repository-directory>
pip install -e .
```

## Usage

### Basic Usage

```python
from BJT_AUTO import Client

# Create a client instance
client = Client()

# Check if device is connected
if client.is_device_connected():
    print("Device is connected!")
    
    # Get screen size
    width, height = client.get_screen_size()
    print(f"Screen size: {width}x{height}")
    
    # Perform actions on the device
    client.tap(500, 500)  # Tap at coordinates (500, 500)
    client.swipe(100, 500, 500, 100)  # Swipe from bottom to top
    client.text("Hello from Python Scrcpy client!")
    client.key_event("HOME")  # Press home button
else:
    print("No device connected.")
```

### Starting Scrcpy Server

```python
from BJT_AUTO import Client

client = Client()
client.start(max_size=1024, bitrate=8000000)  # Max size 1024px, bitrate 8Mbps
# Your screen is now mirrored
client.stop()  # Stop the server when done
```

## API Reference

### Client Class

#### `Client(device_id=None, host='localhost', port=5037)`

Initializes a new client instance.

Parameters:
- `device_id`: Specific device ID to connect to (useful when multiple devices are connected)
- `host`: ADB server host (default: localhost)
- `port`: ADB server port (default: 5037)

#### `start(max_size=1024, bitrate=8000000, orientation=0)`

Starts the Scrcpy server and begins screen streaming.

#### `stop()`

Stops the Scrcpy server.

#### `tap(x, y)`

Simulates a tap at the given coordinates.

#### `swipe(start_x, start_y, end_x, end_y, duration=1000)`

Simulates a swipe from start coordinates to end coordinates.

#### `text(text)`

Sends text input to the device.

#### `key_event(keycode)`

Sends a key event to the device.

#### `get_screen_size()`

Returns the screen size of the connected device as (width, height).

#### `is_device_connected()`

Checks if the target device is connected and accessible.

## Constants

The package includes various constants defined in `const.py`:
- `DEFAULT_HOST` - Default ADB host
- `DEFAULT_PORT` - Default ADB port
- `DEFAULT_SCRCPY_PORT` - Default Scrcpy port
- `DEFAULT_MAX_SIZE` - Default max screen size
- `DEFAULT_BITRATE` - Default video bitrate
- `TIMEOUT` - Command timeout value

## Contributing

Feel free to submit issues and enhancement requests. Pull requests are welcome!

## License

[Specify your license here]