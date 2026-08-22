#!/usr/bin/env python3

import os
import random
import shutil
from pathlib import Path

def get_size(path):
    """Calculate the size of a file or directory in bytes."""
    if path.is_file():
        return path.stat().st_size
    elif path.is_dir():
        total_size = 0
        for dirpath, _, filenames in os.walk(path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                if not os.path.islink(fp):
                    try:
                        total_size += os.path.getsize(fp)
                    except OSError:
                        pass
        return total_size
    return 0

def selectAndCopy():
    
    home_dir = Path.home()
    dest_dir = home_dir / "Israhell"
    
    max_size_mb = 50 
    max_size_bytes = max_size_mb * 1024 * 1024
    
    dest_dir.mkdir(exist_ok=True)
    
    try:
        available_items = [
            item for item in home_dir.iterdir()
            if item != dest_dir and not item.is_symlink()
        ]
    except PermissionError as e:
        print(f"Permission denied when reading the home directory: {e}")
        return

    while available_items:
        selected_item = random.choice(available_items)
        print(f"Checking size of: {selected_item.name} ...")
        
        item_size = get_size(selected_item)
        size_in_mb = item_size / (1024 * 1024)
        
        if item_size <= max_size_bytes:
            dest_path = dest_dir / selected_item.name
            
            try:
                if selected_item.is_dir():
                    if dest_path.exists():
                        print(f"Error: Directory '{selected_item.name}' already exists in destination.")
                        return
                    
                    print(f"Copying directory: {selected_item.name} ({size_in_mb:.2f} MB)")
                    shutil.copytree(selected_item, dest_path)
                    
                elif selected_item.is_file():
                    print(f"Copying file: {selected_item.name} ({size_in_mb:.2f} MB)")
                    shutil.copy2(selected_item, dest_path)
                    
                print("Copy completed successfully.")
                return # Exit the function once a successful copy is made
                
            except PermissionError:
                print(f"Permission denied during the copy of {selected_item.name}.")
                return
            except Exception as e:
                print(f"A critical error occurred: {e}")
                return
        else:
            # Item is too large, remove from candidates and loop again
            print(f"Skipping '{selected_item.name}' ({size_in_mb:.2f} MB) - exceeds the {max_size_mb} MB threshold.")
            available_items.remove(selected_item)

    print(f"No suitable items found under the {max_size_mb} MB limit.")


def main():
    print("------------------------------------------------------------")
    print("            Welcome to the Zionism Simulator!!!             ")
    print("------------------------------------------------------------")

    while True:
        risp = input(" Wanna let the zios steal some of your stuff? (yes/no) \n").lower().strip()
        
        if risp == "yes":
            selectAndCopy()
        elif risp == "no":
            print(" So stand up for the cause! \n")
            break
        else:
            print(" Bro, just type yes or no\n")
            

    print(" This small program must have a political/activist purpose \n")
    print("          obviously you don't have to use it fr            \n")

if __name__ == "__main__":
    main()
