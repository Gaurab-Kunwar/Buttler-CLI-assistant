# Buttler CLI assistant
-It is a simple CLI assistant with fix command structure build in python

## Features
**Set a timer**
**Add a reminder**
**Open APPS**
**Fetch Weather data**
**Get a Joke**
**Get a motivational quote**

## How to Setup
```bash
cd Buttler
chmod +x install.sh
./install.sh
```

## Commands 
``` bash
buttler --help # show all the commands
buttler open # eg : buttler open Youtube
buttler joke # Get a random joke
buttler timer duration # eg: buttler timer 10s,20m or 1h 
buttler remind duration message # eg : buttler remind 10m "push code"
buttler weather # get current weather -c for specific city
```
## Tech used
- python
- click
- request
