import pyautogui
import time

def main():
    try:
        while True:
            x_inicial, y_inicial = pyautogui.position()
            print(f"Posición inicial: ({x_inicial}, {y_inicial})")
            time.sleep(60)
            x_actual, y_actual = pyautogui.position()
            if x_inicial == x_actual and y_inicial == y_actual:
                print("La posición inicial y actual es la misma")
                x_final = x_inicial + 100
                y_final = y_inicial + 100
                print(f"Moviendo el mouse a: ({x_final}, {y_final})")
                pyautogui.moveTo(x_final, y_final, duration=1)
                print("Regresando a la posición original.")
                pyautogui.moveTo(x_inicial, y_inicial, duration=1)
                time.sleep(2)
            else:
                print("La posición inicial y actual no es la misma")
                time.sleep(2)
    except KeyboardInterrupt:
        print("\nCerrando")


if __name__ == "__main__":
    main()
