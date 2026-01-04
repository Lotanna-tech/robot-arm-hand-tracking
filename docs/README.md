# Bare-Metal Dual Servo Control with Computer Vision Interface

## Overview
This project implements dual servo motor control on an ATmega328P
using bare-metal AVR register programming (no Arduino libraries).

Servo positions are controlled via UART commands sent from a
computer vision pipeline running on an external system.
The microcontroller is responsible for real-time motor control,
while vision processing runs independently on the host.

## System Architecture
- Computer Vision system processes camera input
- Vision algorithm computes target angles
- Angle commands are sent to the microcontroller via UART
- ATmega328P generates precise servo control signals using Timer1

This separation ensures reliable real-time control and clean system design.

## Hardware
- ATmega328P (16 MHz)
- 2x Hobby servo motors
- Servo outputs:
  - Servo 1 → OC1A (PB1)
  - Servo 2 → OC1B (PB2)
- UART connection to host system (PC / SBC)

## Timer Configuration
- Timer1 configured in Fast PWM mode
- ICR1 used as TOP to generate a 50 Hz signal
- Prescaler = 8
- Timer resolution = 0.5 µs per tick

## Servo Control
- Two servos driven independently using OCR1A and OCR1B
- Servo angle mapped to pulse width:
  - 1 ms  → 0°
  - 1.5 ms → 90°
  - 2 ms  → 180°
- PWM generation handled fully by hardware (non-blocking)

## UART Interface
- UART implemented using bare-metal AVR registers
- Interrupt-driven reception
- Receives servo angle commands from external vision system
- Designed to avoid blocking motor control or timing operations

## Computer Vision Pipeline
- Vision processing runs on an external system (PC)
- Camera input processed using modern CV techniques
- Detected object position mapped to servo angles
- Angle commands transmitted to the microcontroller via UART

The microcontroller remains focused on deterministic control,
while computationally intensive vision tasks run externally.

## Key Learnings
- Servo motors are controlled by pulse width, not duty cycle
- Hardware timers enable precise motion control independent of CPU load
- Arduino Servo library abstracts Timer1 configuration
- Separating perception and control improves system reliability
- UART is a clean interface between high-level intelligence and low-level hardware

## Limitations
- Open-loop servo control (no feedback)
- Limited to two servos due to Timer1 channel availability
- Simple UART command format
