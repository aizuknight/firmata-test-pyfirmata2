from pyfirmata2 import Board
import time

def get_callback(pin_name):
    return lambda value: print(pin_name + ": " + str(value))

def main():
    board = Board('/dev/ttyACM0', layout={'digital': tuple(x for x in range(28)), 'analog': (0, 1, 2), 'pwm': tuple(), 'use_ports': True, 'disabled': tuple()}, name="picodig")
    print("Instanciated")
    pins = [
        board.get_pin('a:0:i'), # ADC0
        board.get_pin('a:1:i'), # ADC1
        board.get_pin('a:2:i'), # ADC2
    ]
    print("Pins Instanciated")
    board.samplingOn()
    for pin in pins:
        pin.register_callback(get_callback(pin.__str__()))
        pin.enable_reporting()
        input()
        pin.disable_reporting()
    board.samplingOff()
    board.exit()

if __name__ == "__main__":
    main()
