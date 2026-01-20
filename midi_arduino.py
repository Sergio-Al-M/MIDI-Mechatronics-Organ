import mido 
import serial
import time
import os

directory_path = r'C:\Users\General\Downloads\canciones_midi'
lista_canciones = [f for f in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, f))]

def get_midi_input_port():
    available_ports = mido.get_input_names()
    for port in available_ports:
        # if 'PC-300:PC-300 MIDI 1 20:0' or "USB Midi Cable" in port:
        if 'PC-300:PC-300 MIDI 1 20:0' in port:
            return port
    return None

def wait_for_arduino_connection(port, baudrate, timeout):
    """Wait for Arduino to be connected."""
    while True:
        try:
            ser = serial.Serial(port, baudrate=baudrate, timeout=timeout)
            print(f"Conectado al Arduino en {port}")
            return ser
        except serial.SerialException:
            print(f"No se pudo conectar al puerto {port}, reintentando...")
            time.sleep(2)  # Wait 2 seconds before retrying

def read_midi_file(midi_file, midi_in, ser):
    mid = mido.MidiFile(midi_file)
    for msg in mid.play():
        for msg in midi_in.iter_pending():
            midi_bytes = msg.bytes()
            if (midi_bytes[0] == 0xCA and midi_bytes[1] == 0x00) or midi_bytes[0] == 0x90 or midi_bytes[0] == 0x80:
                return
        print(msg)
        ser.write(bytearray(midi_bytes))
        midi_bytes = msg.bytes() # transformamos a bytes
        print("Mensaje MIDI recibido: ", msg)
        print("Mensaje en bytes: ", midi_bytes)
        print("Mensaje en bytes: ", [f'0x{byte:02X}' for byte in midi_bytes])  # Print as hex
        print()


def main():
    # Enseña todos los input ports
    print(mido.get_input_names())

    # read_midi_file("/home/pi/silventum_archivos_midi/GoingDownInFlames.mid")

    # Wait for Arduino to connect (using the new wait_for_arduino_connection function)
    port = "/dev/ttyACM0"
    # port = "COM3"
    baudrate = 115200
    ser = wait_for_arduino_connection(port, baudrate, timeout=1)
    time.sleep(2)  # Give Arduino some time to reset after connection

    midi_in = None
    while midi_in is None:
        print("Esperando al dispositivo MIDI...")
        midi_port = get_midi_input_port()
        if midi_port:
            try:
                midi_in = mido.open_input(midi_port)
                print(f"Conectado a {midi_port}")
            except Exception as e:
                print(f"No se pudo abrir el puerto MIDI: {e}")
        time.sleep(1)
    else:
        time.sleep(1)  # Wait before checking again

    # print("Enviando mensajes a Arduino")
    print("Leyendo mensajes midi")

    try:
        while True:
            for msg in midi_in.iter_pending():
                print("Mensaje MIDI recibido: ", msg)
                midi_bytes = msg.bytes() # transformamos a bytes
                print("Mensaje en bytes: ", midi_bytes)
                print("Mensaje en bytes: ", [f'0x{byte:02X}' for byte in midi_bytes])  # Print as hex
                ser.write(bytearray(midi_bytes))
                if midi_bytes[0] == 0xCA:
                    print("Cancion: ", midi_bytes[1])
                    read_midi_file(lista_canciones[midi_bytes[1]], midi_in, ser)

                # while ser.in_waiting > 0:
                #     print(hex(int.from_bytes(ser.read(1), byteorder='big')))

    except KeyboardInterrupt:
        print("Saliendo")
    finally:
        midi_in.close()
        ser.close()

if __name__ == "__main__":
    main()
