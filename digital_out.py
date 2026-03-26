from pyfirmata2 import Board
import time

def main():
    board = Board('/dev/ttyACM0', layout={'digital': tuple(x for x in range(28)), 'analog': (1,), 'pwm': tuple(), 'use_ports': True, 'disabled': tuple()}, name="picodig")
    print("Instanciated")
    pins = [
        board.get_pin('d:2:o'), # LED1 Green
        board.get_pin('d:3:o'), # LED2 Yellow
        board.get_pin('d:4:o'), # LED3 Blue
        board.get_pin('d:5:o'), # LED4 White
        board.get_pin('d:10:o'), # GPIO10 Connector
        board.get_pin('d:11:o'), # GPIO11 Connector
        board.get_pin('d:12:o'), # GPIO12 Connector
        board.get_pin('d:13:o'), # GPIO13 Connector
        board.get_pin('d:14:o'), # GPIO14 Connector
        board.get_pin('d:15:o'), # GPIO15 Connector
        board.get_pin('d:16:o'), # GPIO16 Connector
        board.get_pin('d:17:o'), # GPIO17 Connector
        board.get_pin('d:20:o'), # LED5
    ]
    print("Pins Instanciated")
    for i in range(100):
        for pin in pins:
            pin.write(1)
        time.sleep(0.5)
        for pin in pins:
            pin.write(0)
        time.sleep(0.5)
        print(i)
    board.exit()

if __name__ == "__main__":
    main()
