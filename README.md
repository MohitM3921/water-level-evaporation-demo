
# Water-Level Evaporation Demo

## Project Description

Water-Level Evaporation Demo is a Python Tkinter desktop
application that simulates water evaporation in an aquarium.

The application demonstrates how water levels decrease
over time when a fixed amount of water evaporates daily.

## Technologies Used

- Python 3
- Tkinter
- GUI Programming
- Object-Oriented Programming

## Features

1. Interactive aquarium side-view.
2. Water-level visualization.
3. Day-by-day simulation.
4. Adjustable day stepper.
5. Fixed evaporation rate of 1 cm per day.
6. Current day display.
7. Current water-level display.
8. Total evaporated water calculation.
9. Water-level status indicators.
10. Reset simulation.

## Project Structure

water-level-evaporation-demo/

- main.py
- README.md
- IBMBobUsage.md

## Installation

1. Install Python 3.
2. Download or copy the project folder.
3. Open the project folder in a terminal.
4. Run the following command:

   python main.py

Tkinter is included with most standard Python installations.
On some Linux systems, install the python3-tk package.

## How to Use

1. Launch the application.
2. Observe the initial aquarium water level.
3. Enter the number of days to advance.
4. Click Advance Days.
5. Observe the decreasing water level.
6. Check the water-level and evaporation readings.
7. Click Reset Simulation to restart.

## Evaporation Logic

Initial water level = 27 cm

Tank height = 30 cm

Daily evaporation = 1 cm

Water level = Initial water level - elapsed days

The water level cannot fall below zero.

## Example

Day 0: 27 cm

Day 1: 26 cm

Day 2: 25 cm

Day 5: 22 cm

Day 10: 17 cm

Day 27: 0 cm

## Project Purpose

This project demonstrates Python GUI development,
event handling, calculations, and dynamic visualization.

## Future Improvements

- Add customizable evaporation rates.
- Add temperature effects.
- Add water-level history charts.
- Add automatic simulation mode.
- Save simulation results.

## Author

IBM Bob Project - Set 2
