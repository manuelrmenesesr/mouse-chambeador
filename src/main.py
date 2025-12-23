import pyautogui
import time
import argparse
from datetime import datetime, time as dtime

def parse_end_time(end_time_str: str) -> dtime:
    try:
        hour, minute = map(int, end_time_str.split(":"))
        return dtime(hour=hour, minute=minute)
    except ValueError:
        raise ValueError("Formato inválido de hora. Usa HH:MM")

def main(end_time: dtime):
    try:
        while True:
            now = datetime.now().time()
            if now >= end_time:
                print(f"Hora límite alcanzada ({end_time}). Cerrando...")
                break
            x_inicial, y_inicial = pyautogui.position()
            print(f"Posición inicial: ({x_inicial}, {y_inicial})")
            time.sleep(60)
            x_actual, y_actual = pyautogui.position()
            if x_inicial == x_actual and y_inicial == y_actual:
                print("Mouse inactivo, moviendo...")
                pyautogui.moveTo(x_inicial + 100, y_inicial + 100, duration=1)
                pyautogui.moveTo(x_inicial, y_inicial, duration=1)
            else:
                print("Mouse activo")
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nCerrando por Ctrl+C...")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mouse chambeador")
    parser.add_argument(
        "--end-time",
        required=True,
        help="Hora de finalización en formato HH:MM"
    )

    args = parser.parse_args()
    end_time = parse_end_time(args.end_time)

    print(f"Ejecutando hasta las {end_time}")
    main(end_time)
