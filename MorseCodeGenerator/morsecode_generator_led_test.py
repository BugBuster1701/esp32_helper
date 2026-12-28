from morsecode_generator_led import MorseCodeGenerator

print("Blinke Morsecode für 'SOS' auf Pin 22") # . . . - - - . . . 
morsen = MorseCodeGenerator(22, True) # Pin 22, negative Logik, ist die interne LED bei Lolin32 Lite
morsen.blink_morse("SOS")
