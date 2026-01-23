# Maze generator

A python based maze solver and generator, explore the use of multiples algorithms to find a viable path between two different points on a given grid

## Table of contents
* [Requirements](#requirements)
* [Installation](#installation)
* [Usage](#usage)
* [How to Play](#how-to-play)
* [Project Structure](#project-structure)
* [Notes](#notes)

--
## Requirements
This project is built using ``python 3`` and depends mainly on ``pygame`` wich you can install via 
```bash
pip install -r requirements
``` 
--
## Installation
Clone the repository and move into the project directory:

```bash
git clone https://github.com/betoelmanco123/maze.git
cd sudoku_generator
```

---

## Usage

Run the game from the command line:

```bash
python source/runner.py
```

This will launch the Sudoku game in a graphical window.

![Maze demostration](media/maze.gif)

---

## Features
- Search algorthms to find a possible solution to a given maze:
    - BFS
    - DFS
    - A star
    - Dijkstra
- Interactive UI designed wiht pygame

## How to play

- The maze is generated automatically when the application starts
- Choose a pathfinding algorithm from the UI or using the available key bindings
- The selected algorithm will attempt to find a path from the **start node** to the **goal**
- Observe how each algorithm explores the maze in real time
- You can reset the maze or generate a new one to compare different algorithms
- Try multiple algorithms to see differences in speed, explored nodes, and path quality

> Controls and key bindings may change as the UI continues to evolve.

## Controls

- `R` — Regenerate the maze
- `C` — Clear the current solution
- `B` — Run Breadth-First Search (BFS)
- `D` — Run Depth-First Search (DFS)
- `A` — Run A* search
- `J` — Run Dijkstra's algorithm
- `ESC` — Exit the application

## Objective

The objective of this project is to generate mazes and visually compare different pathfinding algorithms by observing how they explore the grid and find a path between a start and a goal node.  
This project is intended as an educational tool to better understand search strategies, algorithm behavior, and their trade-offs in terms of efficiency and path quality.

## Notes

- This project is primarily educational and experimental
- The main focus is on understanding and visualizing pathfinding algorithms
- Performance optimization is not the primary goal
- The UI and visual elements are still a work in progress
- Some features and controls may change as the project evolves




