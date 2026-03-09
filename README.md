# Linux Pandemic Simulation
# Sneha Kopparapu - Mia Trabadela - Mackenzie Gonzales
## Overview

This project simulates the spread of a fictional virus called **Linux** over a 7-day period.  
The virus randomly appears in one continent and immediately infects **10%** of that population.

---

## User Setup

The user selects:

- A continent  
- City or suburban living  
- A job  
- A travel method  

---

## Daily Simulation

Each day, the program:

- Calculates new cases in the user’s continent  
- Allows the user to choose a daily activity  
- Calculates their infection risk  
- Uses random probability to determine whether they become infected  

If the user becomes infected, the simulation ends immediately.

---

## Concepts Used

- Classes  
- Dictionaries  
- Random number generation  
- Conditional statements  
- Loops  
- Probability calculations  

---

## How Risk Is Calculated

The program multiplies:

- A base exposure rate  
- Living density multiplier  
- Job risk multiplier  
- Travel risk multiplier  
- Activity risk multiplier  
- Mask reduction factor  

Then it uses random probability to determine infection.

---

## Outcome

Each run produces different results because:

- The virus spawns randomly  
- Infection is based on probability  
