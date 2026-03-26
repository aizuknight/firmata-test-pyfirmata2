from pyfirmata2 import Board

def get_callback(label):
    return lambda value: print(f"{label}: {'released' if value == 1 else 'pressed'}")

def main():
    board = Board('/dev/ttyACM0', layout={'digital': tuple(x for x in range(28)), 'analog': (1,), 'pwm': tuple(), 'use_ports': True, 'disabled': tuple()}, name="picodig")
    print("Instanciated")
    
    pin_configs = [
        ('d:10:u', 'GPIO10'),
        ('d:11:u', 'GPIO11'),
        ('d:12:u', 'GPIO12'),
        ('d:13:u', 'GPIO13'),
        ('d:14:u', 'GPIO14'),
        ('d:15:u', 'GPIO15'),
        ('d:16:u', 'GPIO16'),
        ('d:17:u', 'GPIO17'),
        ('d:18:u', 'SW1'),
        ('d:19:u', 'SW2'),
    ]

    board.samplingOn()

    pins = []
    for pin_def, label in pin_configs:
        pin = board.get_pin(pin_def)
        pin.register_callback(get_callback(label))
        pins.append(pin)

    print("Pins Instanciated")

    for pin in pins:
        pin.enable_reporting()

    print("Press buttons to see status. Press Enter to exit.")
    
    try:
        input()
    except KeyboardInterrupt:
        pass
    finally:
        for pin in pins:
            pin.disable_reporting()
        board.exit()

if __name__ == "__main__":
    main()
