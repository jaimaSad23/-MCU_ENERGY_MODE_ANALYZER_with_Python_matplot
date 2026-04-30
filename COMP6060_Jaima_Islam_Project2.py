# Project 2 - MCU ENERGY MODE ANALYZER



import os    #for file path checking and folder handling
import matplotlib.pyplot as plt  #for plotting




# Energy mode values
ENERGY_MODE_0 = "EM0"
ENERGY_MODE_1 = "EM1"
ENERGY_MODE_2 = "EM2"
ENERGY_MODE_3 = "EM3"
ENERGY_MODE_4 = "EM4"

# Column title
COL_MCU = "MCU"
COL_MODE = "Energy Mode"
COL_FREQ = "Clock Frequency (MHz)"
COL_TEMP = "Operating Temperature"
COL_VDD = "VDD Supply (V)"
COL_CURR = "Current Consumption (uA/MHz)"



# A function to read an integer value from the user and continuously perform validation to ensure the value entered by the user is a number, and within the range specified
# i.Parameters: prompt string, minimum range value, maximum range value
# ii.Return: a valid integer value within the min-max range
# iii. Functionality: Uses the prompt string parameter to ask the user for an input. Then performs validation to ensure the input is a numerical value, and within the range of min range and max range. If validation fails, the user is continuously re-prompted for a valid value. The valid value is then returned.
def get_valid_input(prompt, min_val, max_val):
    
    while True:     #taking input until getting valid input
        value = input(prompt)    #takeing input

        if not value.isdigit():  #checking if input is digit or not
            print("Error:", value, "is not a number. Please try again..")
            continue

        value = int(value)   #converting valid input string to integer

        if min_val <= value <= max_val:  #checking the value if it is within the valid range
            return value  #returning the value if it passed both input validity(number and range)

        print("Error: invalid value. Please try again..") #if not within the range



#A function to retrieve the dataset file path from the user, or ‘q’ to quit, and perform continuous validation to ensure the path exists, and points to a csv file
# i.Parameters: Valid path to a csv file
# ii.Return: A valid file path to a csv file
# iii. Functionality: Prompts the user for a csv dataset file path. If the input is ‘q’, quit the program. Otherwise, the path is checked to ensure it exists, and the path extension is checked to ensure it’s a csv file. If the validation fails, the user is continuously re-prompted for a valid path. The path is then returned.
def get_csv_path():
    
    while True:  # taking input until getting valid file path
        path = input("Enter dataset file location, or 'q' to quit: ")

        if path.lower() == 'q':  #quit when encounter 'q'
            raise SystemExit

        if not path.endswith(".csv"):  #checking if the file extension is csv
            print(path, "is not a CSV file.")
            continue

        if not os.path.exists(path):  #checking if path exists
            print(path, "does not exist.")
            continue

        return path #returning the valid csv path if all validation passed



# A function to append a calculated power value into a given dataset, at a given MCU nam
# i.Parameters: dataset dictionary, MCU name, power value
# ii.Return: None
# iii.Functionality: checks if the MCU name exists in the given dataset. If it does not exist, a new entry is created in the dictionary with the MCU name as the key, and an empty array as the value. The power value is then appended to the list in the dictionary at the MCU name as the key.
def add_to_dataset(dataset, mcu_name, power_val):
    
    if mcu_name not in dataset:   
        dataset[mcu_name] = []   #if MCU does not exist in dictionary creating new empty list for that MCU

    dataset[mcu_name].append(power_val)   #appending power value to MCU list



#A function to print a report for a given energy mode and oscillator frequency
# i.Parameters: Energy mode selected, dataset dictionary, selected frequency index, all frequencies list
# ii.Return: None
# iii.Functionality: Iterates through the given dictionary, and prints a formatted report for all the MCUs at the selected energy mode and frequency
def print_report(mode_label, dataset, freq_index, all_frequencies):
    
    selected_frequency = all_frequencies[freq_index]  #getting the frequency selected by user

    #to print report header
    print(f"\n{mode_label} Power Consumption Report at {selected_frequency:.1f} MHz")
    print(f"{'MCU Family':<15} | {'Power Consumption':<18}")
    print("-" * 40)

    min_power = float("inf")  #start with very large value for further comparison
    most_efficient_mcu = ""   #store the MCU with lowest power

    #loop through each MCU in dataset
    for mcu_name, power_list in dataset.items():

        current_power = power_list[freq_index]  #getting power at selected frequency

        
        print(f"{mcu_name:<15} | {current_power:>10.3f} uW") #for print MCU power value

        #checking if this MCU has the lowest power so far
        if current_power < min_power:
            min_power = current_power       #updating the minimum power
            most_efficient_mcu = mcu_name   #updating the best MCU name

    #final result
    print(f"\nMost power-efficient MCU in {mode_label} at {selected_frequency:.1f} MHz: {most_efficient_mcu}")




#A function to create the plot, show it, then save it
# i.Parameters: Energy mode selected, dataset dictionary, all frequencies list, folder path
# ii. Return: None
# iii. Functionality: Iterates through the given dictionary, and creates a plot of all the MCUs at all frequencies. The plot is then shown and saved.
def create_and_save_plot(mode_label, dataset, all_frequencies, csv_path):
    
    plt.figure(figsize=(10, 6)) #creating new figure for the graph with defined size

    # loop through each MCU in the dataset
    for mcu_name, power_list in dataset.items():

        plt.plot(all_frequencies, power_list, marker='o', label=mcu_name) #plotting frequency vs power for each MCU

    plt.title(f"{mode_label} Power Consumption Plot") #graph title

    
    plt.xlabel("Clock Frequency (MHz)") #x-axis label 

    plt.ylabel("Power Consumption (uW)") #y-axis label 

    plt.legend() #showing legend for MCU names


    folder_path = os.path.dirname(csv_path) #getting folder location from the input CSV file path

    pdf_name = f"{mode_label}-PowerConsumption.pdf"  #creating output PDF file name

    save_path = os.path.join(folder_path, pdf_name)    #combining folder path and file name

    plt.savefig(save_path) #saving the plot as a PDF file

    print(f"Plot saved to {save_path}. Close plot window to continue...")  #printing confirmation message

    plt.show() #showing the plot on screen



#main

print("Welcome to Jaima's MCU Energy Mode Analyzer!")    #welcome message

while True:   #program runs until user enter 'q'

    #Create energy mode dictionaries
    em0_dataset = {}
    em1_dataset = {}
    em2_dataset = {}
    em3_dataset = {}
    em4_dataset = {}

    #Create list to store all unique frequencies
    all_frequencies = []

    #get CSV file path from user by get_csv_path() function
    csv_file_path = get_csv_path()

    try:
        with open(csv_file_path, "r") as file:  #open csv file safely

            header = file.readline().strip().split(",")  #reading header row and split by comma

            # Find indices of required columns
            idx_mcu = header.index(COL_MCU)
            idx_mode = header.index(COL_MODE)
            idx_freq = header.index(COL_FREQ)
            idx_vdd = header.index(COL_VDD)
            idx_curr = header.index(COL_CURR)

            for line in file:       #iterating through remaining rows

                if not line.strip():   #skipping empty lines
                    continue

                parts = line.strip().split(",")  #spliting row into columns

                if len(parts) < len(header):    #skipping incomplete rows
                    continue

                # Extracting values from row
                mcu_name = parts[idx_mcu]
                mode = parts[idx_mode]
                frequency = float(parts[idx_freq])
                vdd = float(parts[idx_vdd])
                current = float(parts[idx_curr])

                #adding unique frequency to frequency list
                if frequency not in all_frequencies:
                    all_frequencies.append(frequency)

                #calculate power using formula given
                power_value = current * vdd * frequency


                #storing power in correct energy mode dataset
                if mode == ENERGY_MODE_0:
                    add_to_dataset(em0_dataset, mcu_name, power_value)

                elif mode == ENERGY_MODE_1:
                    add_to_dataset(em1_dataset, mcu_name, power_value)

                elif mode == ENERGY_MODE_2:
                    add_to_dataset(em2_dataset, mcu_name, power_value)

                elif mode == ENERGY_MODE_3:
                    add_to_dataset(em3_dataset, mcu_name, power_value)

                elif mode == ENERGY_MODE_4:
                    add_to_dataset(em4_dataset, mcu_name, power_value)

                else:
                    print(f"Warning: energy mode {mode} is not supported")

        #sorting all frequencies in ascending order
        all_frequencies.sort()

        #asking user for energy mode
        mode_choice = get_valid_input(
            "Choose an energy mode (0-4) to analyze: ",
            0,
            4
        )

        #displaying frequency options
        print("\nChoose a clock frequency to analyze:")

        for index, frequency in enumerate(all_frequencies):
            print(f"{index + 1}: {frequency}")

        #asking user for frequency index
        freq_index = get_valid_input(
            "Enter index: ",
            1,
            len(all_frequencies)
        ) - 1

        #selecting correct dataset based on mode choice
        if mode_choice == 0:
            selected_dataset = em0_dataset
            selected_mode = ENERGY_MODE_0

        elif mode_choice == 1:
            selected_dataset = em1_dataset
            selected_mode = ENERGY_MODE_1

        elif mode_choice == 2:
            selected_dataset = em2_dataset
            selected_mode = ENERGY_MODE_2

        elif mode_choice == 3:
            selected_dataset = em3_dataset
            selected_mode = ENERGY_MODE_3

        else:
            selected_dataset = em4_dataset
            selected_mode = ENERGY_MODE_4

        #printing report and plot if dataset has data
        if not selected_dataset:
            print(f"No data available for {selected_mode}")

        else:
            print_report(
                selected_mode,
                selected_dataset,
                freq_index,
                all_frequencies
            )

            create_and_save_plot(
                selected_mode,
                selected_dataset,
                all_frequencies,
                csv_file_path
            )

    except Exception as error:    #handling file/data errors
        print(f"An error occurred while processing the file: {error}")