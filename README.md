# MIDI-Controlled Pneumatic Organ 🎹

Watch the organ!:

[![Watch the Organ in Action](https://img.youtube.com/vi/Evrd9q6cgZw/0.jpg)](https://www.youtube.com/watch?v=Evrd9q6cgZw)

## 🎵 Project Overview
This project is a custom-built, mechatronic pipe organ capable of playing music via live MIDI input or automated pre-loaded tracks. Collaboratively designed and built by a team of four engineers, the system integrates **fluid dynamics**, **mechanical design**, and **embedded systems** to control airflow through PVC pipes using solenoid actuators.

## 🛠 Tech Stack & Hardware
* **Software:** Python (Ubuntu on RPi), C++ (Arduino), Fusion 360 (CAD).
* **Communication:** UART Serial, MIDI Protocol.
* **Electronics:** Raspberry Pi 4, Arduino Mega, 5V Relays, 12V Solenoids.
* **Mechanical:** PVC Piping, 3D Printed PLA Fipples, Centrifugal Blower (Ventilator).

## ⚙️ System Architecture

The system uses a Master-Slave architecture where the Raspberry Pi handles high-level MIDI parsing and the Arduino handles low-level hardware actuation.

**Data Flow:**
1.  **Input:** User plays a generic MIDI Keyboard.
2.  **Processing:** Raspberry Pi (running Python) reads the MIDI signal via USB.
3.  **Communication:** Pi sends serialized commands to the Arduino Mega via UART.
4.  **Actuation:** Arduino triggers a 5V relay bank, which opens the 12V solenoids.
5.  **Output:** Solenoids release pressurized air (from the blower/wind chest) into the PVC pipes to generate sound.

### Key Features
1.  **Live Mode:** Real-time translation of MIDI keyboard inputs to solenoid actuation.
2.  **Jukebox Mode:** Users can trigger pre-loaded songs stored in the Arduino's memory for automated playback.
3.  **Scalable Fabrication:** The use of 3D printed components allows for easy replication of critical acoustic parts.

## 📐 Mechanical Design & Challenges

### 1. Acoustic Optimization (The "Fipples")
The most significant mechanical challenge was designing the **fipples** (mouthpieces), the component responsible for splitting the air stream to generate resonance.
* **Problem:** Standard PVC caps do not produce sound.
* **Solution:** We designed custom fipples (boquillas) in **Fusion 360**.
* **Iteration:** We went through multiple 3D-printed prototypes to optimize the air angle and aperture size for clean, consistent pitch generation across different tube lengths.

### 2. Air Pressure Management
Generating sufficient air pressure to drive multiple pipes simultaneously was critical.
* **Problem:** Standard fans lacked the static pressure required to activate the larger bass pipes.
* **Solution:** We integrated a high-output industrial ventilator connected to a sealed wooden pressure chamber (wind chest), ensuring constant airflow even when playing chords.

## 🔌 Electronics & Control
* **Raspberry Pi:** Runs a Python script on an Ubuntu environment. It listens for MIDI events, parses the data, and sends serialized commands to the Arduino.
* **Arduino:** Receives commands via Serial. It manages the timing and state of the relay bank. It also stores the "Jukebox" song arrays locally to ensure low-latency playback during automated modes.

## 👥 Team
Designed and built by a team of 4 Industrial Engineering students at Universidad Politécnica de Madrid.

* **Sergio Alejandre** - [GitHub Profile](https://github.com/Sergio-Al-M)
* **Agustín Torralba**
* **Adela Zapatero**
* **Lola Alberte**

---
*Note: This repository contains the reference code for the Arduino control logic and the Python MIDI parser.*
