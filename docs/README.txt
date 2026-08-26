"My Python Lab Project" 



## How the Import System Works

main.py and utils.py are located in the same folder, so Python can find 
utils.py automatically without needing to install it as a separate package.

At the top of main.py, the greet function (and others) from utils.py is 
imported so main.py can use them. When main.py runs, Python's import 
system searches the current directory for a file named utils.py, loads 
it as a module, and makes its functions available for main.py to call. 
This keeps utils.py as a reusable file of helper functions, while 
main.py is the entry point that uses them.

## Testing Confirmation

I tested the functions with at least three different inputs. Sample 
terminal output is shown below.