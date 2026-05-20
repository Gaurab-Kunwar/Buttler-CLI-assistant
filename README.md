# 🎩 Buttler — CLI Assistant

A simple command-line assistant with a clean command structure, built in Python.

## Features
- ⏱ Set a timer
- 🔔 Add a reminder  
- 🌐 Open apps and websites
- 🌤 Fetch weather data
- 😄 Get a random joke
- 💭 Get a motivational quote

## Installation
```bash
git clone https://github.com/Gaurab-Kunwar/Buttler
cd Buttler
./install.sh
```

## Commands
```bash
buttler --help                        # show all commands
buttler open youtube                  # open a site or app
buttler joke                          # get a random joke
buttler quote                         # get a motivational quote
buttler timer 25m                     # timer (s, m, h supported)
buttler remind 10m "push code"        # reminder with message
buttler weather                       # weather in Kathmandu
buttler weather -c Pokhara            # weather in specific city
```

## Tech Used
- Python
- Click
- Requests